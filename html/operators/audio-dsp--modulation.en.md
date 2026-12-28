# Modulation and demodulation

Modulation and demodulation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

A modulator turns symbols into signal samples; a demodulator estimates symbols from received samples. Select a scheme and its parameters when creating the object; separate methods return hard decisions or soft information for a decoder.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-modulation"></a>
## Modulation and demodulation

Convert symbols to signals and recover symbols from received signals.


<a id="family-dsp-amp"></a>
### Amplitude modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_mod_index`, `_type`, `_suppressed_carrier` | AM index/type and suppressed-carrier flag. |
| `_x`, `_y`, `_m`, `_r`, `_s`, `_n` | Real message and complex radio signal; modulate converts message to signal, demodulate reverses this. Block forms process `_n` samples. |

- [`audio.dsp\ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L14082)

  create ampmodem object _m : modulation index

  **Call shape [`ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L14082):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_create(input__mod_index input__type input__suppressed_carrier)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create ampmodem object

  </details>

  **C implementation:** [ampmodem.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-66)

  Source: [ampmodem.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-62) · [liquid.h:9398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9398) · [LMX adapter: audio.lm2:14072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14072)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_139486954512c78d).

  <a id="reading-method-capi_139486954512c78d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9974)

  demodulate a single sample

  **Call shape [`ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9974):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_demodulate(input__q input__y input__x)
  ```

  **C implementation:** [ampmodem.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-233)

  Source: [liquid.h:9430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9430) · [LMX adapter: audio.lm2:9964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9964) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9440) · [LMX adapter: audio.lm2:9964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9964)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c13b5ccedf90001).

  <a id="reading-method-capi_4c13b5ccedf90001"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L10008)

  demodulate a block of samples

  **Call shape [`ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L10008):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_demodulate_block(input__q input__r input__n input__m)
  ```

  **C implementation:** [ampmodem.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-246)

  Source: [liquid.h:9433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9433) · [LMX adapter: audio.lm2:9996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9996) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9440) · [LMX adapter: audio.lm2:9996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9996)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09ca18d94be0d631).

  <a id="reading-method-capi_09ca18d94be0d631"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5177)

  destroy ampmodem object

  **Call shape [`ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5177):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_destroy(input__q)
  ```

  **C implementation:** [ampmodem.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-123)

  Source: [liquid.h:9406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9406) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5171) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9440) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5171)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_281e4a0ccf8fd766).

  <a id="reading-method-capi_281e4a0ccf8fd766"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L5199)

  get delay from demodulation operation

  **Call shape [`ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L5199):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_get_delay_demod(input__q)
  ```

  **C implementation:** [ampmodem.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-178)

  Source: [liquid.h:9418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9418) · [LMX adapter: audio.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5193) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9440) · [LMX adapter: audio.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5193)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b37a6f396596c8e9).

  <a id="reading-method-capi_b37a6f396596c8e9"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L5205)

  get delay from modulation operation

  **Call shape [`ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L5205):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_get_delay_mod(input__q)
  ```

  <a id="worked-capi_abf1ece6d24e7bbf"></a>
  **LMX example · `ampmodem_get_delay_mod`**

  Compare the result of `ampmodem_get_delay_mod` with a reference value `expected` of the same type.

  ```lm2
  observed :uint audio.dsp\liquid_dsp\ampmodem_get_delay_mod(_q)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  accessor methods

  </details>

  **C implementation:** [ampmodem.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-164)

  Source: [ampmodem.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-163) · [liquid.h:9415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9415) · [LMX adapter: audio.lm2:5193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5193)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abf1ece6d24e7bbf).

  <a id="reading-method-capi_abf1ece6d24e7bbf"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L9959)

  modulate a single sample

  **Call shape [`ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L9959):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_modulate(input__q input__x input__y)
  ```

  **C implementation:** [ampmodem.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-192)

  Source: [liquid.h:9421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9421) · [LMX adapter: audio.lm2:9949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9949) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9440) · [LMX adapter: audio.lm2:9949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b6ff0e259a0e182).

  <a id="reading-method-capi_1b6ff0e259a0e182"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9991)

  modulate block of samples

  **Call shape [`ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9991):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_modulate_block(input__q input__m input__n input__s)
  ```

  **C implementation:** [ampmodem.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-220)

  Source: [liquid.h:9424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9424) · [LMX adapter: audio.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9979) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9440) · [LMX adapter: audio.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9979)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80a5fd5507f6e4c2).

  <a id="reading-method-capi_80a5fd5507f6e4c2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L5183)

  print ampmodem object internals

  **Call shape [`ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L5183):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_print(input__q)
  ```

  **C implementation:** [ampmodem.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-137)

  Source: [liquid.h:9409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9409) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5171) · [liquid.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9440) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5171)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe0f4a891fe3bcbd).

  <a id="reading-method-capi_fe0f4a891fe3bcbd"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5189)

  reset ampmodem object state

  **Call shape [`ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5189):**

  ```lm2
  audio.dsp\liquid_dsp\ampmodem_reset(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset all internal objects

  </details>

  **C implementation:** [ampmodem.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-153)

  Source: [ampmodem.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fampmodem.c&lang=en#line-152) · [liquid.h:9412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9412) · [LMX adapter: audio.lm2:5171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5171)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bd391248d4c8e63).

  <a id="reading-method-capi_2bd391248d4c8e63"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

<a id="family-dsp-cpfsk"></a>
### Continuous-phase frequency modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_bps`, `_h`, `_k`, `_m`, `_beta`, `_type`, `_BT` | Bits per symbol, CPFSK index, samples per symbol, filter delay in symbols, pulse roll-off/type; `_BT` is MSK bandwidth–time. |
| `_s`, `_y` | Symbol index and buffer of `_k` samples: the modulator writes the buffer, the demodulator reads it. |

- [`audio.dsp\cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L5911)

  Copy object including all internal objects and state

  **Call shape [`cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L5911):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_copy(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-161)

  Source: [liquid.h:9163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9163) · [LMX adapter: audio.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5905) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5905)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f4902a0d0dc6b41).

  <a id="reading-method-capi_4f4902a0d0dc6b41"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L24778)

  create demodulator object

  **Call shape [`cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L24778):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_create(input__bps input__h input__k input__m input__beta input__type)
  ```

  **C implementation:** [cpfskdem.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-103)

  Source: [liquid.h:9137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9137) · [LMX adapter: audio.lm2:24763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24763) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:24763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27c9c80170c06d99).

  <a id="reading-method-capi_27c9c80170c06d99"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25697)

  create demodulator object for Gauss minimum-shift keying

  **Call shape [`cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25697):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_create_gmsk(input__k input__m input__BT)
  ```

  **C implementation:** [cpfskdem.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-195)

  Source: [liquid.h:9155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9155) · [LMX adapter: audio.lm2:25688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25688) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:25688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25688)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c935f9cfcfe21f53).

  <a id="reading-method-capi_c935f9cfcfe21f53"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30725)

  create demodulator object for minimum-shift keying

  **Call shape [`cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30725):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_create_msk(input__k)
  ```

  **C implementation:** [cpfskdem.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-186)

  Source: [liquid.h:9151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9151) · [LMX adapter: audio.lm2:30719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30719) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:30719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30719)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d33be1a9f9b12491).

  <a id="reading-method-capi_d33be1a9f9b12491"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L10804)

  demodulate array of samples, assuming perfect timing

  **Call shape [`cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L10804):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_demodulate(input__q input__y)
  ```

  **C implementation:** [cpfskdem.proto.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-459)

  Source: [liquid.h:9193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9193) · [LMX adapter: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10796) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:10796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10796)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f3e3a499f10e5b9).

  <a id="reading-method-capi_9f3e3a499f10e5b9"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5937)

  Destroy demodulator object, freeing all internal memory

  **Call shape [`cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5937):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_destroy(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-267)

  Source: [liquid.h:9166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9166) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38e41cd66df0446c).

  <a id="reading-method-capi_38e41cd66df0446c"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5921)

  Get demodulator's bandwidth parameter

  **Call shape [`cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5921):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_beta(input__q)
  ```

  <a id="worked-capi_2d9b4ceed7cbc221"></a>
  **LMX example · `cpfskdem_get_beta`**

  Measure how far the result of `cpfskdem_get_beta` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\cpfskdem_get_beta(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [cpfskdem.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-349)

  Source: [liquid.h:9187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9187) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5915) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5915)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d9b4ceed7cbc221).

  <a id="reading-method-capi_2d9b4ceed7cbc221"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5965)

  Get demodulator's number of bits per symbol

  **Call shape [`cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5965):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_bits_per_symbol(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-325)

  Source: [liquid.h:9175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9175) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5959) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e668fef98039cb73).

  <a id="reading-method-capi_e668fef98039cb73"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5971)

  Get demodulator's transmit delay [symbols]

  **Call shape [`cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5971):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_delay(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-343)

  Source: [liquid.h:9184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9184) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5959) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67782624d714f2ed).

  <a id="reading-method-capi_67782624d714f2ed"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L5927)

  Get demodulator's modulation index

  **Call shape [`cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L5927):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_modulation_index(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-331)

  Source: [liquid.h:9178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9178) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5915) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5915)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_969ae99e8f8c75fd).

  <a id="reading-method-capi_969ae99e8f8c75fd"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5977)

  Get demodulator's number of samples per symbol

  **Call shape [`cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L5977):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_samples_per_symbol(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-337)

  Source: [liquid.h:9181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9181) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5959) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7784b651f64e4b30).

  <a id="reading-method-capi_7784b651f64e4b30"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L5943)

  Get demodulator's filter type

  **Call shape [`cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L5943):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_get_type(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-355)

  Source: [liquid.h:9190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9190) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd2d8ec9df8a8d54).

  <a id="reading-method-capi_fd2d8ec9df8a8d54"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L5949)

  Print demodulator object internals

  **Call shape [`cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L5949):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_print(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-289)

  Source: [liquid.h:9169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9169) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b768c5e332278db0).

  <a id="reading-method-capi_b768c5e332278db0"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5955)

  Reset object's internal state

  **Call shape [`cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L5955):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskdem_reset(input__q)
  ```

  **C implementation:** [cpfskdem.proto.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskdem.proto.c&lang=en#line-305)

  Source: [liquid.h:9172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9172) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931) · [liquid.h:9202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9202) · [LMX adapter: audio.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6958935199a92321).

  <a id="reading-method-capi_6958935199a92321"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L5988)

  Copy object including all internal objects and state

  **Call shape [`cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L5988):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_copy(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-178)

  Source: [liquid.h:9085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9085) · [LMX adapter: audio.lm2:5982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5982) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:5982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5982)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58fd78e19f5716fc).

  <a id="reading-method-capi_58fd78e19f5716fc"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L24797)

  create cpfskmod object (frequency modulator)

  **Call shape [`cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L24797):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_create(input__bps input__h input__k input__m input__beta input__type)
  ```

  **C implementation:** [cpfskmod.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-68)

  Source: [liquid.h:9059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9059) · [LMX adapter: audio.lm2:24782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24782) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:24782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dae47f687923641e).

  <a id="reading-method-capi_dae47f687923641e"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25710)

  create modulator object for Gauss minimum-shift keying

  **Call shape [`cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L25710):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_create_gmsk(input__k input__m input__BT)
  ```

  **C implementation:** [cpfskmod.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-170)

  Source: [liquid.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9077) · [LMX adapter: audio.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25701) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87cb9075ffeac966).

  <a id="reading-method-capi_87cb9075ffeac966"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30735)

  create modulator object for minimum-shift keying

  **Call shape [`cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L30735):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_create_msk(input__k)
  ```

  **C implementation:** [cpfskmod.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-161)

  Source: [liquid.h:9073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9073) · [LMX adapter: audio.lm2:30729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30729) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:30729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30729)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_05f47a21751bba6d).

  <a id="reading-method-capi_05f47a21751bba6d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6014)

  Destroy modulator object, freeing all allocate memory

  **Call shape [`cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6014):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_destroy(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-198)

  Source: [liquid.h:9088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9088) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e76e97f54fafde2).

  <a id="reading-method-capi_8e76e97f54fafde2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5998)

  Get modulator's bandwidth parameter

  **Call shape [`cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L5998):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_beta(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-263)

  Source: [liquid.h:9109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9109) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5992) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5992)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e70dc2693cbdbb81).

  <a id="reading-method-capi_e70dc2693cbdbb81"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6042)

  Get modulator's number of bits per symbol

  **Call shape [`cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6042):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_bits_per_symbol(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-239)

  Source: [liquid.h:9097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9097) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6036) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6036)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4bf516c31305359).

  <a id="reading-method-capi_f4bf516c31305359"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6048)

  Get modulator's filter delay [symbols]

  **Call shape [`cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6048):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_delay(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-257)

  Source: [liquid.h:9106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9106) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6036) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6036)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d178a413be2620e2).

  <a id="reading-method-capi_d178a413be2620e2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6004)

  Get modulator's modulation index

  **Call shape [`cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L6004):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_modulation_index(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-245)

  Source: [liquid.h:9100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9100) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5992) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5992)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9011bd0452021895).

  <a id="reading-method-capi_9011bd0452021895"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6054)

  Get modulator's number of samples per symbol

  **Call shape [`cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L6054):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_samples_per_symbol(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-251)

  Source: [liquid.h:9103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9103) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6036) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6036)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5b4fdbf0442c6af).

  <a id="reading-method-capi_e5b4fdbf0442c6af"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6020)

  Get modulator's filter type

  **Call shape [`cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L6020):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_get_type(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-269)

  Source: [liquid.h:9112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9112) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c2f8d9054ee36e6).

  <a id="reading-method-capi_5c2f8d9054ee36e6"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10820)

  Modulate an input symbol into a series of output samples, taking into account the current state of the modulator's internal filter

  **Call shape [`cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10820):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_modulate(input__q input__s input__y)
  ```

  **C implementation:** [cpfskmod.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-279)

  Source: [liquid.h:9115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9115) · [LMX adapter: audio.lm2:10809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10809) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:10809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10809)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f73ec413fdfb17cc).

  <a id="reading-method-capi_f73ec413fdfb17cc"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L6026)

  Print modulator status to stdout

  **Call shape [`cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L6026):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_print(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-211)

  Source: [liquid.h:9091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9091) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40c82a3188734eea).

  <a id="reading-method-capi_40c82a3188734eea"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L6032)

  Reset internal state of modulator object

  **Call shape [`cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L6032):**

  ```lm2
  audio.dsp\liquid_dsp\cpfskmod_reset(input__q)
  ```

  **C implementation:** [cpfskmod.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fcpfskmod.proto.c&lang=en#line-227)

  Source: [liquid.h:9094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9094) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008) · [liquid.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9125) · [LMX adapter: audio.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d30d828925a7b5e).

  <a id="reading-method-capi_4d30d828925a7b5e"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

<a id="family-dsp-freq"></a>
### Frequency modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_kf` | FM frequency-deviation factor. |
| `_m`, `_s`, `_r`, `_n` | Real message and complex signal; direction follows modulate/demodulate, with `_n` samples per block. |

- [`audio.dsp\freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L8035)

  Create freqdem object (frequency demodulator)

  **Call shape [`freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L8035):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_create(input__kf)
  ```

  **C implementation:** [freqdem.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=en#line-44)

  Source: [liquid.h:9340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9340) · [LMX adapter: audio.lm2:8029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8029) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9372) · [LMX adapter: audio.lm2:8029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8029)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0dffa157386e035c).

  <a id="reading-method-capi_0dffa157386e035c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14382)

  Demodulate complex input sample and resulting real-valued

  **Call shape [`freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14382):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_demodulate(input__q input__r input__m)
  ```

  **C implementation:** [freqdem.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=en#line-93)

  Source: [liquid.h:9353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9353) · [LMX adapter: audio.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14372) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9372) · [LMX adapter: audio.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14372)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5d9f7726bb978e4).

  <a id="reading-method-capi_a5d9f7726bb978e4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14399)

  Demodulate block of samples

  **Call shape [`freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14399):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_demodulate_block(input__q input__r input__n input__m)
  ```

  **C implementation:** [freqdem.proto.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=en#line-110)

  Source: [liquid.h:9361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9361) · [LMX adapter: audio.lm2:14387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14387) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9372) · [LMX adapter: audio.lm2:14387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14387)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bac74f668d6cd215).

  <a id="reading-method-capi_bac74f668d6cd215"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8592)

  Destroy freqdem object

  **Call shape [`freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8592):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_destroy(input__q)
  ```

  **C implementation:** [freqdem.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=en#line-67)

  Source: [liquid.h:9344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9344) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9372) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1eaf7090f3e0cf7a).

  <a id="reading-method-capi_1eaf7090f3e0cf7a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8599)

  Print freqdem object internals

  **Call shape [`freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8599):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_print(input__q)
  ```

  <a id="worked-capi_8e4d6576c3f7fbd8"></a>
  **LMX example · `freqdem_print`**

  Compare the result of `freqdem_print` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\freqdem_print(_q), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [freqdem.proto.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=en#line-75)

  Source: [liquid.h:9347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9347) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9372) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e4d6576c3f7fbd8).

  <a id="reading-method-capi_8e4d6576c3f7fbd8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8606)

  Reset object's internal state

  **Call shape [`freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8606):**

  ```lm2
  audio.dsp\liquid_dsp\freqdem_reset(input__q)
  ```

  **C implementation:** [freqdem.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqdem.proto.c&lang=en#line-82)

  Source: [liquid.h:9350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9350) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585) · [liquid.h:9372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9372) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c74bdcb6b15d7c08).

  <a id="reading-method-capi_c74bdcb6b15d7c08"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L8045)

  Create freqmod object with a particular modulation factor

  **Call shape [`freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L8045):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_create(input__kf)
  ```

  **C implementation:** [freqmod.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=en#line-47)

  Source: [liquid.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9290) · [LMX adapter: audio.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8039) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9323) · [LMX adapter: audio.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00122604a0e08ced).

  <a id="reading-method-capi_00122604a0e08ced"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8618)

  Destroy freqmod object, freeing all internal memory

  **Call shape [`freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8618):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_destroy(input__q)
  ```

  **C implementation:** [freqmod.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=en#line-76)

  Source: [liquid.h:9294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9294) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8611) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9323) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c24d46afce472de).

  <a id="reading-method-capi_0c24d46afce472de"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14414)

  Modulate single sample, producing single output sample at complex baseband.

  **Call shape [`freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14414):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_modulate(input__q input__m input__s)
  ```

  **C implementation:** [freqmod.proto.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=en#line-108)

  Source: [liquid.h:9303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9303) · [LMX adapter: audio.lm2:14404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14404) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9323) · [LMX adapter: audio.lm2:14404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b5a012c76de1576).

  <a id="reading-method-capi_3b5a012c76de1576"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14431)

  Modulate block of samples

  **Call shape [`freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L14431):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_modulate_block(input__q input__m input__n input__s)
  ```

  **C implementation:** [freqmod.proto.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=en#line-132)

  Source: [liquid.h:9312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9312) · [LMX adapter: audio.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14419) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9323) · [LMX adapter: audio.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14419)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf09c1ed929e972e).

  <a id="reading-method-capi_bf09c1ed929e972e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8625)

  Print freqmod object internals to stdout

  **Call shape [`freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8625):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_print(input__q)
  ```

  **C implementation:** [freqmod.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=en#line-87)

  Source: [liquid.h:9297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9297) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8611) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9323) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80620b9cf57ebf31).

  <a id="reading-method-capi_80620b9cf57ebf31"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8632)

  Reset object's internal state

  **Call shape [`freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8632):**

  ```lm2
  audio.dsp\liquid_dsp\freqmod_reset(input__q)
  ```

  **C implementation:** [freqmod.proto.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffreqmod.proto.c&lang=en#line-97)

  Source: [liquid.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9300) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8611) · [liquid.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9323) · [LMX adapter: audio.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce65cfc9cc43ca5c).

  <a id="reading-method-capi_ce65cfc9cc43ca5c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-fsk"></a>
### FSK modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_k`, `_bandwidth` | Bits per FSK symbol, samples per symbol and bandwidth relative to sample rate. |
| `_s`, `_buf`, `_buf_len` | Symbol index, sample buffer and length; modulation writes the signal, demodulation reads it. |
| `_header`, `_payload`, `_payload_len` | Header bytes, payload and payload byte length for a frame. |
| `_callback`, `_userdata` | Frame-reception callback and user data. |

- [`audio.dsp\fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8643)

  Copy object recursively including all internal objects and state

  **Call shape [`fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8643):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [fskdem.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-139)

  Source: [fskdem.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-138) · [liquid.h:9249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9249) · [LMX adapter: audio.lm2:8637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8637)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_622cd088c85a8e05).

  <a id="reading-method-capi_622cd088c85a8e05"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25762)

  create fskdem object (frequency demodulator)

  **Call shape [`fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25762):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_create(input__m input__k input__bandwidth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create fskdem object (frequency demodulator)

  </details>

  **C implementation:** [fskdem.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-56)

  Source: [fskdem.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-52) · [liquid.h:9241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9241) · [LMX adapter: audio.lm2:25753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7925969c9f48e6d5).

  <a id="reading-method-capi_7925969c9f48e6d5"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14444)

  demodulate symbol, assuming perfect symbol timing

  **Call shape [`fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14444):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_demodulate(input__q input__buf)
  ```

  **C implementation:** [fskdem.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-208)

  Source: [liquid.h:9261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9261) · [LMX adapter: audio.lm2:14436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14436) · [liquid.h:9264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9264) · [LMX adapter: audio.lm2:14436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_706f63ffdd3943c5).

  <a id="reading-method-capi_706f63ffdd3943c5"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8663)

  destroy fskdem object

  **Call shape [`fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8663):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_destroy(input__q)
  ```

  **C implementation:** [fskdem.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-166)

  Source: [fskdem.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-165) · [liquid.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9252) · [LMX adapter: audio.lm2:8657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8657)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3dde1a1e7eea2bfd).

  <a id="reading-method-capi_3dde1a1e7eea2bfd"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L8653)

  get demodulator frequency error

  **Call shape [`fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L8653):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_get_frequency_error(input__q)
  ```

  **C implementation:** [fskdem.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-238)

  Source: [fskdem.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-237) · [liquid.h:9267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9267) · [LMX adapter: audio.lm2:8647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8647)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d0d80242dbb1349).

  <a id="reading-method-capi_3d0d80242dbb1349"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L14459)

  get energy for a particular symbol within a certain range

  **Call shape [`fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L14459):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_get_symbol_energy(input__q input__s input__range)
  ```

  **C implementation:** [fskdem.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-259)

  Source: [fskdem.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-258) · [liquid.h:9270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9270) · [LMX adapter: audio.lm2:14449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14449)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a96ed6c912db063).

  <a id="reading-method-capi_7a96ed6c912db063"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8669)

  print fskdem object internals

  **Call shape [`fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8669):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_print(input__q)
  ```

  **C implementation:** [fskdem.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-180)

  Source: [fskdem.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-179) · [liquid.h:9255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9255) · [LMX adapter: audio.lm2:8657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8657)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3591d130bdef4276).

  <a id="reading-method-capi_3591d130bdef4276"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8675)

  Reset object's internal state

  **Call shape [`fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8675):**

  ```lm2
  audio.dsp\liquid_dsp\fskdem_reset(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset state

  </details>

  **C implementation:** [fskdem.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-191)

  Source: [fskdem.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskdem.c&lang=en#line-190) · [liquid.h:9258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9258) · [LMX adapter: audio.lm2:8657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8657)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9df9fc4ae2551df3).

  <a id="reading-method-capi_9df9fc4ae2551df3"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14490)

  Assemble payload for FSK frame

  **Call shape [`fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14490):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  assemble frame
  _check          :   data validity check
  _fec0           :   inner forward error correction
  _fec1           :   outer forward error correction

  </details>

  **C implementation:** [fskframegen.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-221)

  Source: [fskframegen.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-213) · [liquid.h:6426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6426) · [LMX adapter: audio.lm2:14479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14479)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b5f72b2bd2b80fb).

  <a id="reading-method-capi_0b5f72b2bd2b80fb"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59ff1994caa455be)

  Create M-FSK frame generator

  **Call form `fskframegen_create`:** C99 f() does not establish the argument contract

  **C implementation:** [fskframegen.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-87)

  Source: [liquid.h:6414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6414) · [LMX description: acoustic_liquid_dsp.lmx:1339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1339) · [liquid.h:6415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6415) · [LMX description: acoustic_liquid_dsp.lmx:1339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59ff1994caa455be).

  <a id="reading-method-capi_59ff1994caa455be"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8686)

  Destroy FSK frame generator, freeing all internal memory

  **Call shape [`fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8686):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy fskframegen object

  </details>

  **C implementation:** [fskframegen.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-149)

  Source: [fskframegen.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-148) · [liquid.h:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6417) · [LMX adapter: audio.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8680)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_750b09b06ca5fc38).

  <a id="reading-method-capi_750b09b06ca5fc38"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8708)

  Get length of assembled frame (number of samples)

  **Call shape [`fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8708):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_getframelen(input__q)
  ```

  <a id="worked-capi_0401516ed6cbcebc"></a>
  **LMX example · `fskframegen_getframelen`**

  Compare the result of `fskframegen_getframelen` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\fskframegen_getframelen(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  get frame length (number of samples)

  </details>

  **C implementation:** [fskframegen.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-270)

  Source: [fskframegen.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-269) · [liquid.h:6436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6436) · [LMX adapter: audio.lm2:8702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8702)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0401516ed6cbcebc).

  <a id="reading-method-capi_0401516ed6cbcebc"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8692)

  Print FSK frame generator internals to stdout

  **Call shape [`fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8692):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print fskframegen object internals

  </details>

  **C implementation:** [fskframegen.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-190)

  Source: [fskframegen.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-189) · [liquid.h:6420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6420) · [LMX adapter: audio.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8680)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1aacaaf67c9c1ae7).

  <a id="reading-method-capi_1aacaaf67c9c1ae7"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8698)

  Reset FSK frame generator

  **Call shape [`fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8698):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_reset(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame generator object

  </details>

  **C implementation:** [fskframegen.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-174)

  Source: [fskframegen.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-173) · [liquid.h:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6423) · [LMX adapter: audio.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8680)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61940779ed1d3e6e).

  <a id="reading-method-capi_61940779ed1d3e6e"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14474)

  Write a block of samples to an output buffer

  **Call shape [`fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14474):**

  ```lm2
  audio.dsp\liquid_dsp\fskframegen_write_samples(input__q input__buf input__buf_len)
  ```

  **C implementation:** [fskframegen.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframegen.c&lang=en#line-286)

  Source: [liquid.h:6439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6439) · [LMX adapter: audio.lm2:14464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14464) · [liquid.h:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6443) · [LMX adapter: audio.lm2:14464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14464)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38c78fbfe551f158).

  <a id="reading-method-capi_38c78fbfe551f158"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14355)

  Create M-FSK frame synchronizer

  **Call shape [`fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14355):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create GMSK frame synchronizer

  </details>

  **C implementation:** [fskframesync.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-112)

  Source: [fskframesync.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-109) · [liquid.h:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6451) · [LMX adapter: audio.lm2:14347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14347)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1058dee517dd5ef2).

  <a id="reading-method-capi_1058dee517dd5ef2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8719)

  Disable debugging for frame synchronizer object

  **Call shape [`fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8719):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_debug_disable(input__q)
  ```

  **C implementation:** [fskframesync.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-650)

  Source: [liquid.h:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6481) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8713) · [liquid.h:6482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6482) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e3118e2e03fd62b).

  <a id="reading-method-capi_9e3118e2e03fd62b"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8725)

  Enable debugging for frame synchronizer object

  **Call shape [`fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8725):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_debug_enable(input__q)
  ```

  **C implementation:** [fskframesync.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-633)

  Source: [liquid.h:6478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6478) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8713) · [liquid.h:6479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6479) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41ccb125be18de6b).

  <a id="reading-method-capi_41ccb125be18de6b"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L14503)

  Export debugging info for frame synchronizer object to file

  **Call shape [`fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L14503):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_debug_export(input__q input__filename)
  ```

  **C implementation:** [fskframesync.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-660)

  Source: [liquid.h:6484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6484) · [LMX adapter: audio.lm2:14495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14495) · [liquid.h:6485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6485) · [LMX adapter: audio.lm2:14495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14495)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b2cca2f678b4c2).

  <a id="reading-method-capi_76b2cca2f678b4c2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8731)

  Destroy frame synchronizer object, freeing all internal memory

  **Call shape [`fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8731):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy frame synchronizer object, freeing all internal memory

  </details>

  **C implementation:** [fskframesync.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-204)

  Source: [fskframesync.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-203) · [liquid.h:6457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6457) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33e1b24d9239cfd6).

  <a id="reading-method-capi_33e1b24d9239cfd6"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14516)

  Run frame synchronizer on single input sample

  **Call shape [`fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14516):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_execute(input__q input__x)
  ```

  **C implementation:** [fskframesync.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-298)

  Source: [liquid.h:6466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6466) · [LMX adapter: audio.lm2:14508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14508) · [liquid.h:6467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6467) · [LMX adapter: audio.lm2:14508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14508)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7712dd272a683a2f).

  <a id="reading-method-capi_7712dd272a683a2f"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14531)

  Run frame synchronizer on a block of samples

  **Call shape [`fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14531):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_execute_block(input__q input__buf input__buf_len)
  ```

  **C implementation:** [fskframesync.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-320)

  Source: [liquid.h:6470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6470) · [LMX adapter: audio.lm2:14521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14521) · [liquid.h:6474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6474) · [LMX adapter: audio.lm2:14521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bec6104d83ef0b41).

  <a id="reading-method-capi_bec6104d83ef0b41"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8737)

  Print frame synchronizer to stdout

  **Call shape [`fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8737):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print frame synchronizer object internals

  </details>

  **C implementation:** [fskframesync.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-247)

  Source: [fskframesync.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-246) · [liquid.h:6460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6460) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_43f323c882eaf471).

  <a id="reading-method-capi_43f323c882eaf471"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8743)

  Reset FSK frame synchronizer

  **Call shape [`fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8743):**

  ```lm2
  audio.dsp\liquid_dsp\fskframesync_reset(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame synchronizer object

  </details>

  **C implementation:** [fskframesync.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-271)

  Source: [fskframesync.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Ffskframesync.c&lang=en#line-270) · [liquid.h:6463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6463) · [LMX adapter: audio.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_886c5149d9c1038b).

  <a id="reading-method-capi_886c5149d9c1038b"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8754)

  Copy object recursively including all internal objects and state

  **Call shape [`fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8754):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [fskmod.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-82)

  Source: [fskmod.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-81) · [liquid.h:9216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9216) · [LMX adapter: audio.lm2:8748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5eda874121e240a).

  <a id="reading-method-capi_a5eda874121e240a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25775)

  Create fskmod object (frequency modulator)

  **Call shape [`fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25775):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_create(input__m input__k input__bandwidth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create fskmod object (frequency modulator)

  </details>

  **C implementation:** [fskmod.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-48)

  Source: [fskmod.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-44) · [liquid.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9208) · [LMX adapter: audio.lm2:25766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25766)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e58f017237de78).

  <a id="reading-method-capi_f5e58f017237de78"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8764)

  Destroy fskmod object

  **Call shape [`fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8764):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy fskmod object

  </details>

  **C implementation:** [fskmod.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-100)

  Source: [fskmod.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-99) · [liquid.h:9219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9219) · [LMX adapter: audio.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58821b269629ce29).

  <a id="reading-method-capi_58821b269629ce29"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14546)

  Modulate a single input sample to an output buffer

  **Call shape [`fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14546):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_modulate(input__q input__s input__buf)
  ```

  **C implementation:** [fskmod.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-133)

  Source: [liquid.h:9228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9228) · [LMX adapter: audio.lm2:14536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14536) · [liquid.h:9232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9232) · [LMX adapter: audio.lm2:14536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14536)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc3d8b72a9fe1f08).

  <a id="reading-method-capi_fc3d8b72a9fe1f08"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8770)

  Print fskmod object internals to stdout

  **Call shape [`fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8770):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print fskmod object internals

  </details>

  **C implementation:** [fskmod.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-111)

  Source: [fskmod.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-110) · [liquid.h:9222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9222) · [LMX adapter: audio.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff2a5c1cdb0eb7a0).

  <a id="reading-method-capi_ff2a5c1cdb0eb7a0"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8776)

  Reset object's internal state

  **Call shape [`fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8776):**

  ```lm2
  audio.dsp\liquid_dsp\fskmod_reset(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset state

  </details>

  **C implementation:** [fskmod.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-122)

  Source: [fskmod.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Ffskmod.c&lang=en#line-121) · [liquid.h:9225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9225) · [LMX adapter: audio.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1253dfe7552cafbb).

  <a id="reading-method-capi_1253dfe7552cafbb"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

<a id="family-dsp-gmsk"></a>
### GMSK modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_k`, `_m`, `_BT` | Samples per symbol, filter delay in symbols and Gaussian-filter bandwidth–time. |
| `_sym`, `_y`, `_buf`, `_len`, `_buf_len`, `_x` | Symbol/samples and processed block length; the transmitter writes the signal and the receiver reads it. |
| `_header`, `_payload`, `_payload_len`, `_check`, `_fec0`, `_fec1` | Header, payload bytes, length, integrity check and two FEC stages. |
| `_callback`, `_userdata` | Received-frame callback and user data. |

- [`audio.dsp\gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8810)

  Copy object recursively including all internal objects and state

  **Call shape [`gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L8810):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [gmskdem.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-121)

  Source: [gmskdem.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-120) · [liquid.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9015) · [LMX adapter: audio.lm2:8804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8804)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eea7e3f1e55aa7c3).

  <a id="reading-method-capi_eea7e3f1e55aa7c3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25723)

  create gmskdem object

  **Call shape [`gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L25723):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_create(input__k input__m input__BT)
  ```

  **C implementation:** [gmskdem.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-69)

  Source: [gmskdem.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-65) · [liquid.h:9008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9008) · [LMX adapter: audio.lm2:25714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25714)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d846fb764d2ed775).

  <a id="reading-method-capi_d846fb764d2ed775"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14670)

  demodulate symbol, assuming perfect symbol timing _buf : input sample buffer, [size: _k x 1]

  **Call shape [`gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L14670):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_demodulate(input__q input__y input__sym)
  ```

  **C implementation:** [gmskdem.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-220)

  Source: [liquid.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9030) · [LMX adapter: audio.lm2:14660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14660) · [liquid.h:9034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9034) · [LMX adapter: audio.lm2:14660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_012e177dcf62245e).

  <a id="reading-method-capi_012e177dcf62245e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8820)

  Destroy demodulator, freeing all internal memory

  **Call shape [`gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8820):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_destroy(input__q)
  ```

  **C implementation:** [gmskdem.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-148)

  Source: [liquid.h:9018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9018) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8814) · [liquid.h:9019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9019) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_065cde7b6308709d).

  <a id="reading-method-capi_065cde7b6308709d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8826)

  Print demodulator object to stdout

  **Call shape [`gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L8826):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_print(input__q)
  ```

  **C implementation:** [gmskdem.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-173)

  Source: [liquid.h:9021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9021) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8814) · [liquid.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9022) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1c836cf972355ed).

  <a id="reading-method-capi_e1c836cf972355ed"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8832)

  Reset demodulator object's internal state

  **Call shape [`gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L8832):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_reset(input__q)
  ```

  **C implementation:** [gmskdem.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-186)

  Source: [liquid.h:9024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9024) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8814) · [liquid.h:9025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9025) · [LMX adapter: audio.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_526a8f895980b13b).

  <a id="reading-method-capi_526a8f895980b13b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L14655)

  Set demodulator equalization bandwidth

  **Call shape [`gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L14655):**

  ```lm2
  audio.dsp\liquid_dsp\gmskdem_set_eq_bw(input__q input__bw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set equalizer bandwidth

  </details>

  **C implementation:** [gmskdem.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-204)

  Source: [gmskdem.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskdem.c&lang=en#line-203) · [liquid.h:9027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9027) · [LMX adapter: audio.lm2:14647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14647)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db4ae6cb40212a90).

  <a id="reading-method-capi_db4ae6cb40212a90"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14691)

  assemble frame

  **Call shape [`gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L14691):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_assemble(input__q input__header input__payload input__payload_len input__check input__fec0 input__fec1)
  ```

  **C implementation:** [gmskframegen.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-262)

  Source: [gmskframegen.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-254) · [liquid.h:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6508) · [LMX adapter: audio.lm2:14675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0799bb3715d2fca).

  <a id="reading-method-capi_f0799bb3715d2fca"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L14743)

  assemble default frame with a particular size payload

  **Call shape [`gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L14743):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_assemble_default(input__q input__payload_len)
  ```

  **C implementation:** [gmskframegen.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-313)

  Source: [gmskframegen.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-312) · [liquid.h:6515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6515) · [LMX adapter: audio.lm2:14735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14735)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76ceaa09311055a4).

  <a id="reading-method-capi_76ceaa09311055a4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f3abeb49679e027)

  create default GMSK frame generator (k=2, m=3, BT=0.5)

  **Call form `gmskframegen_create`:** C99 f() does not establish the argument contract

  **C implementation:** [gmskframegen.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-151)

  Source: [liquid.h:6501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6501) · [LMX description: acoustic_liquid_dsp.lmx:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1379) · [liquid.h:6502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6502) · [LMX description: acoustic_liquid_dsp.lmx:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1379)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f3abeb49679e027).

  <a id="reading-method-capi_0f3abeb49679e027"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L25736)

  create GMSK frame generator with specific parameters

  **Call shape [`gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L25736):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_create_set(input__k input__m input__BT)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create gmskframegen object

  </details>

  **C implementation:** [gmskframegen.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-96)

  Source: [gmskframegen.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-92) · [liquid.h:6494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6494) · [LMX adapter: audio.lm2:25727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac0aaa6ba580a1d7).

  <a id="reading-method-capi_ac0aaa6ba580a1d7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8843)

  destroy gmskframegen object

  **Call shape [`gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8843):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_destroy(input__q)
  ```

  **C implementation:** [gmskframegen.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-157)

  Source: [gmskframegen.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-156) · [liquid.h:6503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6503) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70fb6f93e7dc9835).

  <a id="reading-method-capi_70fb6f93e7dc9835"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8871)

  get frame length (number of samples)

  **Call shape [`gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8871):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_getframelen(input__q)
  ```

  <a id="worked-capi_f204da8518f14a33"></a>
  **LMX example · `gmskframegen_getframelen`**

  Compare the result of `gmskframegen_getframelen` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\gmskframegen_getframelen(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [gmskframegen.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-321)

  Source: [gmskframegen.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-320) · [liquid.h:6518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6518) · [LMX adapter: audio.lm2:8865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8865)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f204da8518f14a33).

  <a id="reading-method-capi_f204da8518f14a33"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L8849)

  is frame assembled?

  **Call shape [`gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L8849):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_is_assembled(input__q)
  ```

  **C implementation:** [gmskframegen.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-199)

  Source: [gmskframegen.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-198) · [liquid.h:6504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6504) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c2562a74acaf294).

  <a id="reading-method-capi_0c2562a74acaf294"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8855)

  print gmskframegen object internals

  **Call shape [`gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8855):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_print(input__q)
  ```

  **C implementation:** [gmskframegen.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-205)

  Source: [gmskframegen.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-204) · [liquid.h:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6505) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33f7985eda517d61).

  <a id="reading-method-capi_33f7985eda517d61"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8861)

  reset frame generator object

  **Call shape [`gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8861):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_reset(input__q)
  ```

  **C implementation:** [gmskframegen.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-183)

  Source: [gmskframegen.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-182) · [liquid.h:6507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6507) · [LMX adapter: audio.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1b2148ec1f6818c).

  <a id="reading-method-capi_e1b2148ec1f6818c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14731)

  **Call shape [`gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14731):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_set_header_len(input__q input__len)
  ```

  **C implementation:** [gmskframegen.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-229)

  Source: [liquid.h:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6506) · [LMX adapter: audio.lm2:14724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14724)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81512ca5844a9ef6).

  <a id="reading-method-capi_81512ca5844a9ef6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L14719)

  write samples of assembled frame

  **Call shape [`gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L14719):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_write(input__q input__buf input__buf_len)
  ```

  **C implementation:** [gmskframegen.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-365)

  Source: [liquid.h:6520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6520) · [LMX adapter: audio.lm2:14709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14709) · [liquid.h:6524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6524) · [LMX adapter: audio.lm2:14709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14709)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3399d03ad817588e).

  <a id="reading-method-capi_3399d03ad817588e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14704)

  write samples of assembled frame

  **Call shape [`gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L14704):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframegen_write_samples(input__q input__buf)
  ```

  **C implementation:** [gmskframegen.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframegen.c&lang=en#line-384)

  Source: [liquid.h:6528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6528) · [LMX adapter: audio.lm2:14696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14696) · [liquid.h:6531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6531) · [LMX adapter: audio.lm2:14696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5106bbbb897c457c).

  <a id="reading-method-capi_5106bbbb897c457c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14367)

  create GMSK frame synchronizer with default parameters (k=2, m=3, BT=0.5)

  **Call shape [`gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14367):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create GMSK frame synchronizer with default parameters (k=2, m=3, bt=0.5)

  </details>

  **C implementation:** [gmskframesync.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-242)

  Source: [gmskframesync.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-239) · [liquid.h:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6554) · [LMX adapter: audio.lm2:14359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14359)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7aedd216866501e8).

  <a id="reading-method-capi_7aedd216866501e8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L26016)

  create GMSK frame synchronizer

  **Call shape [`gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L26016):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_create_set(input__k input__m input__BT input__callback input__userdata)
  ```

  **C implementation:** [gmskframesync.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-147)

  Source: [gmskframesync.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-141) · [liquid.h:6543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6543) · [LMX adapter: audio.lm2:26003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26003)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21cb6a1f4e79938e).

  <a id="reading-method-capi_21cb6a1f4e79938e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8892)

  DEPRECATED

  **Call shape [`gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8892):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_debug_disable(input__q)
  ```

  **C implementation:** [gmskframesync.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-404)

  Source: [gmskframesync.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-403) · [liquid.h:6574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6574) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da135845217696d8).

  <a id="reading-method-capi_da135845217696d8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8898)

  debug methods

  **Call shape [`gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8898):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DEPRECATED

  </details>

  **C implementation:** [gmskframesync.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-398)

  Source: [gmskframesync.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-397) · [liquid.h:6571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6571) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b6729ad14dc86ca).

  <a id="reading-method-capi_6b6729ad14dc86ca"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L14756)

  DEPRECATED

  **Call shape [`gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L14756):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_debug_print(input__q input__filename)
  ```

  **C implementation:** [gmskframesync.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-410)

  Source: [gmskframesync.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-409) · [liquid.h:6576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6576) · [LMX adapter: audio.lm2:14748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f6a51d5e1e13d27).

  <a id="reading-method-capi_0f6a51d5e1e13d27"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8904)

  destroy frame synchronizer object, freeing all internal memory

  **Call shape [`gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8904):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_destroy(input__q)
  ```

  **C implementation:** [gmskframesync.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-249)

  Source: [gmskframesync.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-248) · [liquid.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6559) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c0f1489aba3a570).

  <a id="reading-method-capi_6c0f1489aba3a570"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14770)

  **Call shape [`gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L14770):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_execute(input__q input__x input__n)
  ```

  **C implementation:** [gmskframesync.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-365)

  Source: [liquid.h:6564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6564) · [LMX adapter: audio.lm2:14761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c956ac51f023f89).

  <a id="reading-method-capi_0c956ac51f023f89"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8882)

  retrieve frame data statistics

  **Call shape [`gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8882):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_get_framedatastats(input__q)
  ```

  **C implementation:** [gmskframesync.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-392)

  Source: [gmskframesync.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-391) · [liquid.h:6569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6569) · [LMX adapter: audio.lm2:8876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5eca6a9372a7e2c1).

  <a id="reading-method-capi_5eca6a9372a7e2c1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L8909)

  **Call shape [`gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L8909):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_is_frame_open(input__q)
  ```

  **C implementation:** [gmskframesync.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-342)

  Source: [liquid.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6563) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97647a3b7ebbd1fa).

  <a id="reading-method-capi_97647a3b7ebbd1fa"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8915)

  print frame synchronizer object internals

  **Call shape [`gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8915):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_print(input__q)
  ```

  **C implementation:** [gmskframesync.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-282)

  Source: [gmskframesync.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-281) · [liquid.h:6560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6560) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6716143921496b60).

  <a id="reading-method-capi_6716143921496b60"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8921)

  reset frame synchronizer object

  **Call shape [`gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8921):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_reset(input__q)
  ```

  **C implementation:** [gmskframesync.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-314)

  Source: [gmskframesync.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-313) · [liquid.h:6562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6562) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_68b1f952f3d55744).

  <a id="reading-method-capi_68b1f952f3d55744"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8927)

  frame data statistics

  **Call shape [`gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8927):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame data statistics

  </details>

  **C implementation:** [gmskframesync.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-386)

  Source: [gmskframesync.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-385) · [liquid.h:6567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6567) · [LMX adapter: audio.lm2:8886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_588880cf1ee096f6).

  <a id="reading-method-capi_588880cf1ee096f6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14782)

  **Call shape [`gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L14782):**

  ```lm2
  audio.dsp\liquid_dsp\gmskframesync_set_header_len(input__q input__len)
  ```

  **C implementation:** [gmskframesync.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fgmskframesync.c&lang=en#line-288)

  Source: [liquid.h:6561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6561) · [LMX adapter: audio.lm2:14775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14775)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01bcb10392cc6ea9).

  <a id="reading-method-capi_01bcb10392cc6ea9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8938)

  Copy object recursively including all internal objects and state

  **Call shape [`gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L8938):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [gmskmod.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-89)

  Source: [gmskmod.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-88) · [liquid.h:8984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8984) · [LMX adapter: audio.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e431f1d2414b08ed).

  <a id="reading-method-capi_e431f1d2414b08ed"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25749)

  Create gmskmod object

  **Call shape [`gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L25749):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_create(input__k input__m input__BT)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create gmskmod object

  </details>

  **C implementation:** [gmskmod.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-50)

  Source: [gmskmod.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-46) · [liquid.h:8976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8976) · [LMX adapter: audio.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60a9a9951fd2476c).

  <a id="reading-method-capi_60a9a9951fd2476c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8948)

  Destroy modulator, freeing all internal memory

  **Call shape [`gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8948):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_destroy(input__q)
  ```

  **C implementation:** [gmskmod.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-109)

  Source: [liquid.h:8987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8987) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8942) · [liquid.h:8988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8988) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8942)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8fc51da3a7ce5616).

  <a id="reading-method-capi_8fc51da3a7ce5616"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14797)

  Modulate a single sample to an output buffer

  **Call shape [`gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L14797):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_modulate(input__q input__sym input__buf)
  ```

  **C implementation:** [gmskmod.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-143)

  Source: [liquid.h:8996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8996) · [LMX adapter: audio.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14787) · [liquid.h:9000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9000) · [LMX adapter: audio.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14787)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63f0a797e52cf8a2).

  <a id="reading-method-capi_63f0a797e52cf8a2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8954)

  Print modulator object to stdout

  **Call shape [`gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L8954):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_print(input__q)
  ```

  **C implementation:** [gmskmod.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-122)

  Source: [liquid.h:8990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8990) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8942) · [liquid.h:8991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8991) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8942)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e7897ee0e70e9e0).

  <a id="reading-method-capi_0e7897ee0e70e9e0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8960)

  Reset modulator object's internal state

  **Call shape [`gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L8960):**

  ```lm2
  audio.dsp\liquid_dsp\gmskmod_reset(input__q)
  ```

  **C implementation:** [gmskmod.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fgmskmod.c&lang=en#line-133)

  Source: [liquid.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8993) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8942) · [liquid.h:8994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8994) · [LMX adapter: audio.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8942)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_beaa10a5497d5322).

  <a id="reading-method-capi_beaa10a5497d5322"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-modem"></a>
### Symbol modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ms`, `_scheme`, `_table`, `_M` | Modulation scheme or a table of `_M` complex constellation points. |
| `_s`, `_x`, `_y` | Integer symbol index and complex sample: modulate produces the sample, demodulate recovers the index. |
| `_soft_bits`, `_x_hat` | Soft bit decisions and the estimated nearest constellation point. |

- [`audio.dsp\liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L26824)

  **Call shape [`liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L26824):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_apsk(input__ms)
  ```

  **C implementation:** [modem_utilities.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-225)

  Source: [liquid.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8812) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d24aafb8d3c6848d).

  <a id="reading-method-capi_d24aafb8d3c6848d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L26829)

  **Call shape [`liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L26829):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_ask(input__ms)
  ```

  **C implementation:** [modem_utilities.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-186)

  Source: [liquid.h:8810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8810) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_342a8e661d3c74ff).

  <a id="reading-method-capi_342a8e661d3c74ff"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L26834)

  **Call shape [`liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L26834):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_dpsk(input__ms)
  ```

  **C implementation:** [modem_utilities.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-166)

  Source: [liquid.h:8809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8809) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7cf18222d4440b7e).

  <a id="reading-method-capi_7cf18222d4440b7e"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L26840)

  query basic modulation types

  **Call shape [`liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L26840):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_psk(input__ms)
  ```

  <a id="worked-capi_d52bd1f818c3b6eb"></a>
  **LMX example · `liquid_modem_is_psk`**

  Record the answer from `liquid_modem_is_psk` and count true results.

  ```lm2
  int:
      matches := 0, flag := audio.dsp\liquid_dsp\liquid_modem_is_psk(_ms)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [modem_utilities.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-146)

  Source: [modem_utilities.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-145) · [liquid.h:8807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8807) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d52bd1f818c3b6eb).

  <a id="reading-method-capi_d52bd1f818c3b6eb"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L26845)

  **Call shape [`liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L26845):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modem_is_qam(input__ms)
  ```

  **C implementation:** [modem_utilities.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-206)

  Source: [liquid.h:8811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8811) · [LMX adapter: audio.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce1f15d7a7e72d1a).

  <a id="reading-method-capi_ce1f15d7a7e72d1a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_copy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77bf02802b8b9abe)

  Copy object including all internal objects and state

  **Call form `modem_copy`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8891) · [LMX description: acoustic_liquid_dsp.lmx:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1926) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX description: acoustic_liquid_dsp.lmx:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1926)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77bf02802b8b9abe).

  <a id="reading-method-capi_77bf02802b8b9abe"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_create`](../../docs/core_catalog/bindings/audio.lm2#L26856)

  Linear modulator/demodulator (modem) object FIXME: need to point both modem and modemcf pointers to same struct typedef struct MODEM(_s) * MODEM(); Create digital modem object with a particular scheme

  **Call shape [`modem_create`](../../docs/core_catalog/bindings/audio.lm2#L26856):**

  ```lm2
  audio.dsp\liquid_dsp\modem_create(input__scheme)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  temporary shim to support backwards compatibility between "modemcf" and "modem"

  </details>

  **C implementation:** [modem.shim.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-30)

  Source: [modem.shim.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-23) · [liquid.h:8869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8869) · [LMX adapter: audio.lm2:26849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_501f80ed3116228c).

  <a id="reading-method-capi_501f80ed3116228c"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21037)

  Create linear digital modem object with arbitrary constellation points defined by an external table of symbols. Sample points are provided as complex float pairs and converted internally if needed.

  **Call shape [`modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21037):**

  ```lm2
  audio.dsp\liquid_dsp\modem_create_arbitrary(input__table input__M)
  ```

  **C implementation:** [modem.shim.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-33)

  Source: [liquid.h:8877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8877) · [LMX adapter: audio.lm2:21028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21028) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:21028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90869a3fbfbde8db).

  <a id="reading-method-capi_90869a3fbfbde8db"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16691)

  Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.

  **Call shape [`modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16691):**

  ```lm2
  audio.dsp\liquid_dsp\modem_demodulate(input__q input__x input__s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it. The output is a hard decision value on the input sample. This is performed efficiently by taking advantage of symmetry on most modulation types. For example, square and rectangular quadrature amplitude modulation with gray coding can use a bisection search independently on its in-phase and quadrature channels. Arbitrary modulation schemes are relatively slow, however, for large modulation types as the demodulator must compute the distance between the received sample and all possible symbols to derive the optimal symbol.

  </details>

  **C implementation:** [modem.shim.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-60)

  Source: [liquid.h:8922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8922) · [LMX adapter: audio.lm2:16678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16678) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:16678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16678)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_467b1f29062f8975).

  <a id="reading-method-capi_467b1f29062f8975"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16709)

  Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output. Similarly to the hard-decision demodulation method, this is computed efficiently for most modulation types.

  **Call shape [`modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16709):**

  ```lm2
  audio.dsp\liquid_dsp\modem_demodulate_soft(input__q input__x input__s input__soft_bits)
  ```

  **C implementation:** [modem.shim.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-63)

  Source: [liquid.h:8941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8941) · [LMX adapter: audio.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16696) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21b7cd0b374f6266).

  <a id="reading-method-capi_21b7cd0b374f6266"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26699)

  Destroy modem object, freeing all allocated memory

  **Call shape [`modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26699):**

  ```lm2
  audio.dsp\liquid_dsp\modem_destroy(input__q)
  ```

  **C implementation:** [modem.shim.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-39)

  Source: [liquid.h:8894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8894) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26693) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26693)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_465f79a034fa581a).

  <a id="reading-method-capi_465f79a034fa581a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26738)

  Get number of bits per symbol (bps) of modem object

  **Call shape [`modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26738):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_bps(input__q)
  ```

  **C implementation:** [modem.shim.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-51)

  Source: [liquid.h:8908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8908) · [LMX adapter: audio.lm2:26726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26726) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a821eb9b41dec5bd).

  <a id="reading-method-capi_a821eb9b41dec5bd"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26683)

  Get demodulator error vector magnitude

  **Call shape [`modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26683):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_demodulator_evm(input__q)
  ```

  **C implementation:** [modem.shim.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-73)

  Source: [liquid.h:8961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8961) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26677) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26677)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5090fc03d6a72edd).

  <a id="reading-method-capi_5090fc03d6a72edd"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26689)

  Get demodulator phase error

  **Call shape [`modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26689):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_demodulator_phase_error(input__q)
  ```

  **C implementation:** [modem.shim.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-70)

  Source: [liquid.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8958) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26677) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26677)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7aa78a2832133a0d).

  <a id="reading-method-capi_7aa78a2832133a0d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16736)

  Get demodulator's estimated transmit sample

  **Call shape [`modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16736):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_demodulator_sample(input__q input__x_hat)
  ```

  **C implementation:** [modem.shim.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-67)

  Source: [liquid.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8954) · [LMX adapter: audio.lm2:16727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16727) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:16727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4688b16d6707063).

  <a id="reading-method-capi_f4688b16d6707063"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26722)

  Get modulation scheme of modem object

  **Call shape [`modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26722):**

  ```lm2
  audio.dsp\liquid_dsp\modem_get_scheme(input__q)
  ```

  **C implementation:** [modem.shim.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-54)

  Source: [liquid.h:8911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8911) · [LMX adapter: audio.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26716) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26716)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49f5783098ffafa6).

  <a id="reading-method-capi_49f5783098ffafa6"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16751)

  Modulate input symbol (bits) and generate output complex sample

  **Call shape [`modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16751):**

  ```lm2
  audio.dsp\liquid_dsp\modem_modulate(input__q input__s input__y)
  ```

  **C implementation:** [modem.shim.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-57)

  Source: [liquid.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8914) · [LMX adapter: audio.lm2:16741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16741) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:16741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16741)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aff1eeada5c50392).

  <a id="reading-method-capi_aff1eeada5c50392"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_print`](../../docs/core_catalog/bindings/audio.lm2#L26705)

  Print modem status to stdout

  **Call shape [`modem_print`](../../docs/core_catalog/bindings/audio.lm2#L26705):**

  ```lm2
  audio.dsp\liquid_dsp\modem_print(input__q)
  ```

  **C implementation:** [modem.shim.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-42)

  Source: [liquid.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8897) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26693) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26693)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c82f05011a439d2).

  <a id="reading-method-capi_4c82f05011a439d2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16722)

  Recreate modulation scheme, re-allocating memory as necessary

  **Call shape [`modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16722):**

  ```lm2
  audio.dsp\liquid_dsp\modem_recreate(input__q input__scheme)
  ```

  **C implementation:** [modem.shim.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-36)

  Source: [liquid.h:8885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8885) · [LMX adapter: audio.lm2:16714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16714) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:16714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16714)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_641a4190453d0cf3).

  <a id="reading-method-capi_641a4190453d0cf3"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L26712)

  Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless

  **Call shape [`modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L26712):**

  ```lm2
  audio.dsp\liquid_dsp\modem_reset(input__q)
  ```

  **C implementation:** [modem.shim.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-45)

  Source: [liquid.h:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8900) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26693) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26693)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d01ab6582b620db).

  <a id="reading-method-capi_9d01ab6582b620db"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26749)

  Copy object including all internal objects and state

  **Call shape [`modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26749):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_copy(input__q)
  ```

  **C implementation:** [modem_common.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-234)

  Source: [liquid.h:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8891) · [LMX adapter: audio.lm2:26743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26743) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26743)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_092d0f6edb0b93b9).

  <a id="reading-method-capi_092d0f6edb0b93b9"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26867)

  Linear modulator/demodulator (modem) object FIXME: need to point both modem and modemcf pointers to same struct typedef struct MODEM(_s) * MODEM(); Create digital modem object with a particular scheme

  **Call shape [`modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26867):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_create(input__scheme)
  ```

  **C implementation:** [modem_common.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-139)

  Source: [liquid.h:8869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8869) · [LMX adapter: audio.lm2:26860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26860) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26860)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8081a0747d7f5a56).

  <a id="reading-method-capi_8081a0747d7f5a56"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21050)

  Create linear digital modem object with arbitrary constellation points defined by an external table of symbols. Sample points are provided as complex float pairs and converted internally if needed.

  **Call shape [`modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L21050):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_create_arbitrary(input__table input__M)
  ```

  **C implementation:** [modem_arb.proto.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_arb.proto.c&lang=en#line-28)

  Source: [liquid.h:8877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8877) · [LMX adapter: audio.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21041) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:21041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21041)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11f98708d6cac3e8).

  <a id="reading-method-capi_11f98708d6cac3e8"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16769)

  Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.

  **Call shape [`modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L16769):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_demodulate(input__q input__x input__s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it. The output is a hard decision value on the input sample. This is performed efficiently by taking advantage of symmetry on most modulation types. For example, square and rectangular quadrature amplitude modulation with gray coding can use a bisection search independently on its in-phase and quadrature channels. Arbitrary modulation schemes are relatively slow, however, for large modulation types as the demodulator must compute the distance between the received sample and all possible symbols to derive the optimal symbol.

  </details>

  **C implementation:** [modem_common.proto.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-422)

  Source: [liquid.h:8922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8922) · [LMX adapter: audio.lm2:16756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16756) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:16756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16756)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97703d564adb2b09).

  <a id="reading-method-capi_97703d564adb2b09"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16787)

  Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output. Similarly to the hard-decision demodulation method, this is computed efficiently for most modulation types.

  **Call shape [`modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L16787):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_demodulate_soft(input__q input__x input__s input__soft_bits)
  ```

  **C implementation:** [modem_common.proto.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-431)

  Source: [liquid.h:8941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8941) · [LMX adapter: audio.lm2:16774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16774) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:16774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_233bfe7316b08a7f).

  <a id="reading-method-capi_233bfe7316b08a7f"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26775)

  Destroy modem object, freeing all allocated memory

  **Call shape [`modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26775):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_destroy(input__q)
  ```

  **C implementation:** [modem_common.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-276)

  Source: [liquid.h:8894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8894) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26769) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26769)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_960e8ad2d18e71e3).

  <a id="reading-method-capi_960e8ad2d18e71e3"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26814)

  Get number of bits per symbol (bps) of modem object

  **Call shape [`modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L26814):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_bps(input__q)
  ```

  **C implementation:** [modem_common.proto.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-373)

  Source: [liquid.h:8908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8908) · [LMX adapter: audio.lm2:26802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26802) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e19bca473a17a08a).

  <a id="reading-method-capi_e19bca473a17a08a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26759)

  Get demodulator error vector magnitude

  **Call shape [`modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L26759):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_demodulator_evm(input__q)
  ```

  **C implementation:** [modem_common.proto.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-573)

  Source: [liquid.h:8961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8961) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26753) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_871b86e05993e54a).

  <a id="reading-method-capi_871b86e05993e54a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26765)

  Get demodulator phase error

  **Call shape [`modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L26765):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_demodulator_phase_error(input__q)
  ```

  **C implementation:** [modem_common.proto.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-567)

  Source: [liquid.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8958) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26753) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8690fc66cd27d71e).

  <a id="reading-method-capi_8690fc66cd27d71e"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16814)

  Get demodulator's estimated transmit sample

  **Call shape [`modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L16814):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_demodulator_sample(input__q input__x_hat)
  ```

  **C implementation:** [modem_common.proto.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-559)

  Source: [liquid.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8954) · [LMX adapter: audio.lm2:16805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16805) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:16805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eab5b8ad7cecb171).

  <a id="reading-method-capi_eab5b8ad7cecb171"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26798)

  Get modulation scheme of modem object

  **Call shape [`modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L26798):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_get_scheme(input__q)
  ```

  **C implementation:** [modem_common.proto.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-379)

  Source: [liquid.h:8911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8911) · [LMX adapter: audio.lm2:26792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26792) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d88c436978ad40d3).

  <a id="reading-method-capi_d88c436978ad40d3"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16829)

  Modulate input symbol (bits) and generate output complex sample

  **Call shape [`modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L16829):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_modulate(input__q input__s input__y)
  ```

  **C implementation:** [modem_common.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-388)

  Source: [liquid.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8914) · [LMX adapter: audio.lm2:16819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16819) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:16819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b422854f6e04eff).

  <a id="reading-method-capi_3b422854f6e04eff"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L26781)

  Print modem status to stdout

  **Call shape [`modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L26781):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_print(input__q)
  ```

  **C implementation:** [modem_common.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-301)

  Source: [liquid.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8897) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26769) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26769)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f714d38b2542c17).

  <a id="reading-method-capi_1f714d38b2542c17"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16800)

  Recreate modulation scheme, re-allocating memory as necessary

  **Call shape [`modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L16800):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_recreate(input__q input__scheme)
  ```

  **C implementation:** [modem_common.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-219)

  Source: [liquid.h:8885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8885) · [LMX adapter: audio.lm2:16792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16792) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:16792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3aa22456b1302e5).

  <a id="reading-method-capi_f3aa22456b1302e5"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26788)

  Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless

  **Call shape [`modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26788):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_reset(input__q)
  ```

  **C implementation:** [modem_common.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-309)

  Source: [liquid.h:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8900) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26769) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26769)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1be1760d240694ce).

  <a id="reading-method-capi_1be1760d240694ce"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

<a id="family-dsp-detector"></a>
### Sequence detection and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `_sequence`, `_sequence_len`, `_seq`, `_seq_len` | Known symbol/sample sequence and its length. |
| `_k`, `_m`, `_beta`, `_bps`, `_h`, `_type`, `_ftype`, `_cpfsk_type` | Reference-shaping parameters: samples per symbol, delay, roll-off, bit width and modulation type. |
| `_callback`, `_context` | Detection callback and user data. |

- [`audio.dsp\qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L22025)

  create detector from sequence of CP-FSK symbols (assuming one bit/symbol)

  **Call shape [`qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L22025):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create_cpfsk(input__sequence input__sequence_len input__bps input__h input__k input__m input__beta input__type)
  ```

  **C implementation:** [qdetector.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-228)

  Source: [liquid.h:7046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7046) · [LMX adapter: audio.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22007) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22007)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4883924e8ef4a03).

  <a id="reading-method-capi_f4883924e8ef4a03"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L22063)

  create detector from sequence of GMSK symbols

  **Call shape [`qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L22063):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create_gmsk(input__sequence input__sequence_len input__k input__m input__beta)
  ```

  <a id="worked-capi_dca768f913b14233"></a>
  **LMX example · `qdetector_cccf_create_gmsk`**

  Collect the inputs of `qdetector_cccf_create_gmsk` in one method description.

  ```lm2
  ReadQdetectorCccfCreateGmsk:
      _sequence :@uchar
      uint: _sequence_len _k _m
      _beta :float
      return: audio.dsp\liquid_dsp\qdetector_cccf
      run:
          return: audio.dsp\liquid_dsp\qdetector_cccf_create_gmsk(_sequence _sequence_len _k _m _beta)
  ```

  Calling `run` yields a `qdetector_cccf` value that another method of the same input type can receive.

  **C implementation:** [qdetector.proto.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-184)

  Source: [liquid.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7034) · [LMX adapter: audio.lm2:22051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22051) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:22051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22051)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dca768f913b14233).

  <a id="reading-method-capi_dca768f913b14233"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L21858)

  create detector with sequence of CP-FSK symbols

  **Call shape [`qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L21858):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_create_cpfsk(input__seq input__seq_len input__ftype input__bps input__h input__k input__m input__beta input__cpfsk_type input__callback input__context)
  ```

  **C implementation:** [qdsync.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-135)

  Source: [liquid.h:7177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7177) · [LMX adapter: audio.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21833) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40167cdf59b63cd4).

  <a id="reading-method-capi_40167cdf59b63cd4"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

<a id="family-dsp-packet"></a>
### Packets and payload coding

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload`, `_payload_len` | Payload and byte length; encode reads it, decode reconstructs it. |
| `_frame`, `_syms`, `_bits`, `_symbol` | Encoded frame, symbol array or bits for the selected processing stage. |
| `_check`, `_fec0`, `_fec1`, `_ms` | Integrity check, inner/outer FEC and modulation scheme. |

- [`audio.dsp\qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L18135)

  Configure object with particular parameters LIQUID_FEC_GOLAY2412

  **Call shape [`qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L18135):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_configure(input__q input__payload_len input__check input__fec0 input__fec1 input__ms)
  ```

  **C implementation:** [qpacketmodem.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-149)

  Source: [liquid.h:5844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5844) · [LMX adapter: audio.lm2:18120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18120) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18120)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59a99334ae7e0444).

  <a id="reading-method-capi_59a99334ae7e0444"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L28148)

  Copy object including all internal objects and state

  **Call shape [`qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L28148):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_copy(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-89)

  Source: [liquid.h:5832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5832) · [LMX adapter: audio.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28142) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28142)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2421f8edd7f1d401).

  <a id="reading-method-capi_2421f8edd7f1d401"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e419a2780e328a3)

  **Call form `qpacketmodem_create`:** C99 f() does not establish the argument contract

  **C implementation:** [qpacketmodem.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-49)

  Source: [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX description: acoustic_liquid_dsp.lmx:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e419a2780e328a3).

  <a id="reading-method-capi_2e419a2780e328a3"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L18064)

  decode packet from modulated frame samples, returning flag if CRC passed using hard-decision decoding _return : flag indicating if data integrity check passed

  **Call shape [`qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L18064):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode(input__q input__frame input__payload)
  ```

  **C implementation:** [qpacketmodem.proto.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-308)

  Source: [liquid.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5918) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18053) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18053)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_064824e0a5f84d5b).

  <a id="reading-method-capi_064824e0a5f84d5b"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L18101)

  decode packet from demodulated frame bits (soft-decision decoding)

  **Call shape [`qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L18101):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_bits(input__q input__bits input__payload)
  ```

  **C implementation:** [qpacketmodem.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-278)

  Source: [liquid.h:5902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5902) · [LMX adapter: audio.lm2:18092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18092) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_185ca446fc739c06).

  <a id="reading-method-capi_185ca446fc739c06"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L18073)

  decode packet from modulated frame samples, returning flag if CRC passed using soft-decision decoding _return : flag indicating if data integrity check passed

  **Call shape [`qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L18073):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_soft(input__q input__frame input__payload)
  ```

  **C implementation:** [qpacketmodem.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-345)

  Source: [liquid.h:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5928) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18053) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18053)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93729b02c5543e32).

  <a id="reading-method-capi_93729b02c5543e32"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L18087)

  Decode entire packet, assuming that entire frame has been received. _return : flag indicating if data integrity check passed

  **Call shape [`qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L18087):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_soft_payload(input__q input__payload)
  ```

  **C implementation:** [qpacketmodem.proto.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-386)

  Source: [liquid.h:5946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5946) · [LMX adapter: audio.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18078) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18078)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_149980805048cc4a).

  <a id="reading-method-capi_149980805048cc4a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L18048)

  decode symbol from modulated frame samples, returning flag if all symbols received _return : flag indicating if all symbols were received

  **Call shape [`qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L18048):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_soft_sym(input__q input__symbol)
  ```

  **C implementation:** [qpacketmodem.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-377)

  Source: [liquid.h:5938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5938) · [LMX adapter: audio.lm2:18039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18039) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_330d51cd3e94a8ef).

  <a id="reading-method-capi_330d51cd3e94a8ef"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18115)

  decode packet from demodulated frame symbol indices (hard-decision decoding) [size: frame_len x 1] _return : flag indicating if data integrity check passed

  **Call shape [`qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18115):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_decode_syms(input__q input__syms input__payload)
  ```

  **C implementation:** [qpacketmodem.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-259)

  Source: [liquid.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5891) · [LMX adapter: audio.lm2:18105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18105) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18105)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1913b8cd7841c474).

  <a id="reading-method-capi_1913b8cd7841c474"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28174)

  Destroy object, freeing all allocated memory

  **Call shape [`qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28174):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_destroy(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-112)

  Source: [liquid.h:5835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5835) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28168) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b9f2d008344dac5).

  <a id="reading-method-capi_3b9f2d008344dac5"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L18019)

  encode and modulate packet into modulated frame samples

  **Call shape [`qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L18019):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_encode(input__q input__payload input__frame)
  ```

  **C implementation:** [qpacketmodem.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-290)

  Source: [liquid.h:5910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5910) · [LMX adapter: audio.lm2:18009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18009) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e44fc4a4e79a2198).

  <a id="reading-method-capi_e44fc4a4e79a2198"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18034)

  encode packet into un-modulated frame symbol indices

  **Call shape [`qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L18034):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_encode_syms(input__q input__payload input__syms)
  ```

  **C implementation:** [qpacketmodem.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-234)

  Source: [liquid.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5883) · [LMX adapter: audio.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18024) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18024)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7110eca7463e597d).

  <a id="reading-method-capi_7110eca7463e597d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L28196)

  Get data integrity check, e.g. LIQUID_CRC_32

  **Call shape [`qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L28196):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_crc(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-200)

  Source: [liquid.h:5865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5865) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_936f57fd3d850f42).

  <a id="reading-method-capi_936f57fd3d850f42"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28158)

  Get demodulator error-vector magnitude after frame was received

  **Call shape [`qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L28158):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_demodulator_evm(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-225)

  Source: [liquid.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5880) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28152) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28152)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29dd4a71316ef4bd).

  <a id="reading-method-capi_29dd4a71316ef4bd"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28164)

  Get demodulator phase error (instantaneous) [radians]

  **Call shape [`qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L28164):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_demodulator_phase_error(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-220)

  Source: [liquid.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5877) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28152) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28152)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a3fe1ce398d90f0).

  <a id="reading-method-capi_0a3fe1ce398d90f0"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L28202)

  Get inner forward error-correction scheme, e.g. LIQUID_GOLAY_2412

  **Call shape [`qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L28202):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_fec0(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-205)

  Source: [liquid.h:5868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5868) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ddd3148624240e2).

  <a id="reading-method-capi_9ddd3148624240e2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L28208)

  Get outer forward error-correction scheme, e.g. LIQUID_GOLAY_2412

  **Call shape [`qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L28208):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_fec1(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-210)

  Source: [liquid.h:5871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5871) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc04259f49d73ab8).

  <a id="reading-method-capi_cc04259f49d73ab8"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28214)

  Get length of encoded frame in symbols

  **Call shape [`qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L28214):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_frame_len(input__q)
  ```

  <a id="worked-capi_3c8337971b91aafc"></a>
  **LMX example · `qpacketmodem_get_frame_len`**

  Compare the result of `qpacketmodem_get_frame_len` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\qpacketmodem_get_frame_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [qpacketmodem.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-188)

  Source: [liquid.h:5859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5859) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3c8337971b91aafc).

  <a id="reading-method-capi_3c8337971b91aafc"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L28220)

  Get modulation scheme, e.g. LIQUID_MODEM_QPSK

  **Call shape [`qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L28220):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_modscheme(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-215)

  Source: [liquid.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5874) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f6d27ca2f226ec2).

  <a id="reading-method-capi_3f6d27ca2f226ec2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L28226)

  Get unencoded/decoded payload length (bytes)

  **Call shape [`qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L28226):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_get_payload_len(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-194)

  Source: [liquid.h:5862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5862) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28190)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ba17ea0dd795b89).

  <a id="reading-method-capi_4ba17ea0dd795b89"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L28180)

  Print modem status to stdout

  **Call shape [`qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L28180):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_print(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-133)

  Source: [liquid.h:5838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5838) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28168) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a4e00fe735d5f5c2).

  <a id="reading-method-capi_a4e00fe735d5f5c2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L28186)

  Reset internal state of modem object

  **Call shape [`qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L28186):**

  ```lm2
  audio.dsp\liquid_dsp\qpacketmodem_reset(input__q)
  ```

  **C implementation:** [qpacketmodem.proto.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpacketmodem.proto.c&lang=en#line-127)

  Source: [liquid.h:5841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5841) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28168) · [liquid.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5953) · [LMX adapter: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8097f497f3583324).

  <a id="reading-method-capi_8097f497f3583324"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
