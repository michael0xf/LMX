# Coding and error detection

Coding and error detection — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

CRC provides an integrity check, FEC adds redundancy for error correction, and interleaving permutes data before transmission. The selected scheme determines encoded and original block sizes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-coding"></a>
## Coding and error detection

Encode bit sequences and detect or correct errors.


<a id="family-dsp-bitops"></a>
### Bits, packing and Gray code

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_n`, `_src`, `_b` | Bit word or byte array; for shifts, `_n` is array length and `_b` the bit shift count. |
| `_sym_in`, `_sym_out`, `_sym_in_len`, `_sym_out_len` | Input/output symbols and array capacities for repacking. |
| `_sym_in_bps`, `_sym_out_bps`, `_bps`, `_num_written` | Symbol bit widths before/after conversion and destination for the actual symbol count written. |
| `_soft_bits`, `_k` | Soft decisions for individual bits and their count. |

- [`audio.dsp\count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L31218)

  useful functions

  **Call shape [`count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L31218):**

  ```lm2
  audio.dsp\liquid_dsp\count_bit_errors(input__s1 input__s2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  counts the number of different bits between two symbols

  counts the number of different bits between two symbols

  </details>

  **C implementation:** [byte_utilities.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-128)

  Source: [byte_utilities.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-127) · [liquid.h:8814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8814) · [LMX adapter: audio.lm2:31211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_acf312a785bf6c40).

  <a id="reading-method-capi_acf312a785bf6c40"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L21791)

  counts the number of different bits between two arrays of symbols

  **Call shape [`count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L21791):**

  ```lm2
  audio.dsp\liquid_dsp\count_bit_errors_array(input__msg0 input__msg1 input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  counts the number of different bits between two arrays of symbols

  </details>

  **C implementation:** [byte_utilities.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-138)

  Source: [byte_utilities.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-134) · [liquid.h:8819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8819) · [LMX adapter: audio.lm2:21782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c1af902dcf5c113).

  <a id="reading-method-capi_9c1af902dcf5c113"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L31345)

  converts a gray-encoded symbol to binary-coded decimal (BCD)

  **Call shape [`gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L31345):**

  ```lm2
  audio.dsp\liquid_dsp\gray_decode(input_symbol_in)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  gray decoding

  </details>

  **C implementation:** [modem_utilities.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-252)

  Source: [modem_utilities.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-251) · [liquid.h:8831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8831) · [LMX adapter: audio.lm2:31339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_375fed7186eb2e22).

  <a id="reading-method-capi_375fed7186eb2e22"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L31351)

  converts binary-coded decimal (BCD) to gray, ensuring successive values differ by exactly one bit

  **Call shape [`gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L31351):**

  ```lm2
  audio.dsp\liquid_dsp\gray_encode(input_symbol_in)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  gray encoding

  </details>

  **C implementation:** [modem_utilities.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-246)

  Source: [modem_utilities.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-245) · [liquid.h:8827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8827) · [LMX adapter: audio.lm2:31339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e19bfb890fdf4c9).

  <a id="reading-method-capi_0e19bfb890fdf4c9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L31260)

  Count leading zeros in an integer

  **Call shape [`liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L31260):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_leading_zeros(input__x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  count leading zeros in an integer (like leading_zeros[], but
  extending to integer)

  </details>

  **C implementation:** [msb_index.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=en#line-62)

  Source: [msb_index.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=en#line-60) · [liquid.h:10907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10907) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb2c955176b6a233).

  <a id="reading-method-capi_eb2c955176b6a233"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L31266)

  Count the number of ones in an integer (native length)

  **Call shape [`liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L31266):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones(input__x)
  ```

  <a id="worked-capi_cbdf6e17c21cdbbc"></a>
  **LMX example · `liquid_count_ones`**

  Count the flags set in the byte 0x35.

  ```lm2
  uint:
      mask := 0x35, active := audio.dsp\liquid_dsp\liquid_count_ones(mask)
  ```

  The binary spelling 00110101 has four set bits.

  <details>
  <summary>Details from the library documentation</summary>

  count the number of ones in an integer

  </details>

  **C implementation:** [byte_utilities.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-52)

  Source: [byte_utilities.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-51) · [liquid.h:10882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10882) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cbdf6e17c21cdbbc).

  <a id="reading-method-capi_cbdf6e17c21cdbbc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L31272)

  Count number of ones in an integer (native length), modulo 2

  **Call shape [`liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L31272):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_mod2(input__x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  count the number of ones in an integer, modulo 2

  </details>

  **C implementation:** [byte_utilities.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-83)

  Source: [byte_utilities.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-82) · [liquid.h:10891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10891) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5a14f6d5c6ecc18).

  <a id="reading-method-capi_c5a14f6d5c6ecc18"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31373)

  Count the number of ones in a 16-bit integer, modulo 2

  **Call shape [`liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31373):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_mod2_uint16(input__x)
  ```

  **C implementation:** [byte_utilities.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-71)

  Source: [byte_utilities.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-70) · [liquid.h:10885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10885) · [LMX adapter: audio.lm2:31367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_247482bf00fbdcff).

  <a id="reading-method-capi_247482bf00fbdcff"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31401)

  Count the number of ones in a 32-bit integer, modulo 2

  **Call shape [`liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31401):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_mod2_uint32(input__x)
  ```

  **C implementation:** [byte_utilities.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-77)

  Source: [byte_utilities.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-76) · [liquid.h:10888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10888) · [LMX adapter: audio.lm2:31395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc81ece23ac317df).

  <a id="reading-method-capi_cc81ece23ac317df"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31379)

  Count the number of ones in a 16-bit integer

  **Call shape [`liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31379):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_uint16(input__x)
  ```

  **C implementation:** [byte_utilities.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-35)

  Source: [byte_utilities.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-34) · [liquid.h:10876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10876) · [LMX adapter: audio.lm2:31367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9ba466169ba44de).

  <a id="reading-method-capi_a9ba466169ba44de"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31407)

  Count the number of ones in a 32-bit integer

  **Call shape [`liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31407):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_count_ones_uint32(input__x)
  ```

  **C implementation:** [byte_utilities.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-42)

  Source: [liquid.h:10879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10879) · [LMX adapter: audio.lm2:31395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31395) · [liquid.h:10880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10880) · [LMX adapter: audio.lm2:31395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61e1e995d9bb3f61).

  <a id="reading-method-capi_61e1e995d9bb3f61"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L30603)

  Hamming window

  **Call shape [`liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L30603):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_hamming(input__i input__wlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hamming window [Nuttall:1981]

  </details>

  **C implementation:** [windows.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-234)

  Source: [windows.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-233) · [liquid.h:7913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7913) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30545)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_131c1e2a944c29c4).

  <a id="reading-method-capi_131c1e2a944c29c4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21933)

  circular shift array to the left _b bits

  **Call shape [`liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21933):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lbcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  circular shift array to the left _b bits

  </details>

  **C implementation:** [bshift_array.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-78)

  Source: [bshift_array.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-74) · [liquid.h:10828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10828) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd7d8d6babd75657).

  <a id="reading-method-capi_fd7d8d6babd75657"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L21941)

  shift array to the left _b bits, filling in zeros

  **Call shape [`liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L21941):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lbshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift array to the left _b bits, filling in zeros

  </details>

  **C implementation:** [bshift_array.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-40)

  Source: [bshift_array.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-36) · [liquid.h:10812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10812) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3d4eb449e373bba).

  <a id="reading-method-capi_f3d4eb449e373bba"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21949)

  circular shift array to the left _b bytes

  **Call shape [`liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21949):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  circular shift array to the left _n bytes

  </details>

  **C implementation:** [shift_array.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-85)

  Source: [shift_array.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-81) · [liquid.h:10860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10860) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc8c36f37148ee91).

  <a id="reading-method-capi_cc8c36f37148ee91"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L21957)

  shift array to the left _b bytes, filling in zeros

  **Call shape [`liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L21957):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift array to the left _b bytes, filling in zeros

  </details>

  **C implementation:** [shift_array.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-40)

  Source: [shift_array.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-36) · [liquid.h:10844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10844) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b227c64c70905254).

  <a id="reading-method-capi_b227c64c70905254"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L31278)

  Most-significant bit index

  **Call shape [`liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L31278):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_msb_index(input__x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  computes the index of the most-significant bit

  Examples:
  0x00000000  :   0
  0x00000001  :   1
  0x00000002  :   2
  ...
  0x00010000  :   17
  0x00020000  :   17
  0x00040000  :   17
  ...
  0x80000000  :   32

  0   0000 0000   :   0
  1   0000 0001   :   1
  2   0000 0010   :   2
  3   0000 0011   :   2
  4   0000 0100   :   3
  ...
  126 0111 1110   :   7
  127 0111 1111   :   7
  128 1000 0000   :   8
  129 1000 0001   :   8
  ...
  253 1111 1101   :   8
  254 1111 1110   :   8
  255 1111 1111   :   8

  </details>

  **C implementation:** [msb_index.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=en#line-95)

  Source: [msb_index.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=en#line-67) · [liquid.h:10978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10978) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71910f85d1cf960d).

  <a id="reading-method-capi_71910f85d1cf960d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L22097)

  pack binary array with symbol(s)

  **Call shape [`liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L22097):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_pack_array(input__src input__n input__k input__b input__sym_in)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pack binary array with symbol(s)

  </details>

  **C implementation:** [pack_bytes.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-40)

  Source: [pack_bytes.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-34) · [liquid.h:10748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10748) · [LMX adapter: audio.lm2:22085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_598218bda6a3a9e7).

  <a id="reading-method-capi_598218bda6a3a9e7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21877)

  pack one-bit symbols into bytes (8-bit symbols)

  **Call shape [`liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21877):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_pack_bytes(input__sym_in input__sym_in_len input__sym_out input__sym_out_len input__num_written)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pack one-bit symbols into bytes (8-bit symbols)

  </details>

  **C implementation:** [pack_bytes.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-182)

  Source: [pack_bytes.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-176) · [liquid.h:10772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10772) · [LMX adapter: audio.lm2:21863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58c5e278feef5bfe).

  <a id="reading-method-capi_58c5e278feef5bfe"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L21902)

  pack soft bits into symbol

  **Call shape [`liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L21902):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_pack_soft_bits(input__soft_bits input__bps input__sym_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pack soft bits into symbol

  </details>

  **C implementation:** [modem_utilities.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-276)

  Source: [modem_utilities.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-272) · [liquid.h:8834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8834) · [LMX adapter: audio.lm2:21892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21892)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cff90e855e6762b6).

  <a id="reading-method-capi_cff90e855e6762b6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21965)

  circular shift array to the right _b bits

  **Call shape [`liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21965):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rbcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  circular shift array to the right _b bits

  </details>

  **C implementation:** [bshift_array.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-121)

  Source: [bshift_array.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-117) · [liquid.h:10836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10836) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86c851b999a0b9aa).

  <a id="reading-method-capi_86c851b999a0b9aa"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L21973)

  shift array to the right _b bits, filling in zeros

  **Call shape [`liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L21973):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rbshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift array to the right _b bits filling in zeros

  </details>

  **C implementation:** [bshift_array.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-59)

  Source: [bshift_array.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-55) · [liquid.h:10820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10820) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d740c3b9cdc46cc).

  <a id="reading-method-capi_3d740c3b9cdc46cc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21981)

  circular shift array to the right _b bytes

  **Call shape [`liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L21981):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rcircshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  circular shift array to the right _n bytes

  </details>

  **C implementation:** [shift_array.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-122)

  Source: [shift_array.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-118) · [liquid.h:10868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10868) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55f8a2cb478e6ed7).

  <a id="reading-method-capi_55f8a2cb478e6ed7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L22046)

  repack bytes with arbitrary symbol sizes

  **Call shape [`liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L22046):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_repack_bytes(input__sym_in input__sym_in_bps input__sym_in_len input__sym_out input__sym_out_bps input__sym_out_len input__num_written)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  repack bytes with arbitrary symbol sizes

  </details>

  **C implementation:** [pack_bytes.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-264)

  Source: [pack_bytes.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-256) · [liquid.h:10796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10796) · [LMX adapter: audio.lm2:22030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bbc73403fa70fb4).

  <a id="reading-method-capi_2bbc73403fa70fb4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L30351)

  reverse byte, word, etc.

  **Call shape [`liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L30351):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_byte(input__x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  byte reversal

  slow implementation of byte reversal

  </details>

  **C implementation:** [byte_utilities.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-212)

  Source: [byte_utilities.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-207) · [liquid.h:10987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10987) · [LMX adapter: audio.lm2:30345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_468b9110d9552277).

  <a id="reading-method-capi_468b9110d9552277"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31291)

  reverse integer with 16 bits of data

  **Call shape [`liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31291):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_uint16(input__x)
  ```

  **C implementation:** [byte_utilities.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-225)

  Source: [byte_utilities.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-224) · [liquid.h:10989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10989) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ee976d2fe4cd452).

  <a id="reading-method-capi_9ee976d2fe4cd452"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L31297)

  reverse integer with 24 bits of data

  **Call shape [`liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L31297):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_uint24(input__x)
  ```

  **C implementation:** [byte_utilities.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-232)

  Source: [byte_utilities.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-231) · [liquid.h:10990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10990) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b0b323d18c661b7).

  <a id="reading-method-capi_9b0b323d18c661b7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31303)

  reverse integer with 32 bits of data

  **Call shape [`liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31303):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_reverse_uint32(input__x)
  ```

  **C implementation:** [byte_utilities.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-240)

  Source: [byte_utilities.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-239) · [liquid.h:10991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10991) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eae270c3e4ba0e9b).

  <a id="reading-method-capi_eae270c3e4ba0e9b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L21989)

  shift array to the right _b bytes, filling in zeros

  **Call shape [`liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L21989):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_rshift(input__src input__n input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift array to the right _b bytes, filling in zeros

  </details>

  **C implementation:** [shift_array.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-62)

  Source: [shift_array.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-58) · [liquid.h:10852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10852) · [LMX adapter: audio.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edd7604d97b33ef2).

  <a id="reading-method-capi_edd7604d97b33ef2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L18400)

  print bitstring to char array

  **Call shape [`liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L18400):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_sprintf_bitstring(input__str input__x input__n)
  ```

  **C implementation:** [byte_utilities.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-161)

  Source: [byte_utilities.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-160) · [liquid.h:10984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10984) · [LMX adapter: audio.lm2:18391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18391)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7842c2fa5502e3b6).

  <a id="reading-method-capi_7842c2fa5502e3b6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L22080)

  unpack symbols from binary array

  **Call shape [`liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L22080):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unpack_array(input__src input__n input__k input__b input__sym_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  unpack symbols from binary array

  </details>

  **C implementation:** [pack_bytes.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-114)

  Source: [pack_bytes.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-108) · [liquid.h:10760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10760) · [LMX adapter: audio.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22068)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ccd34b72ba2cc0b).

  <a id="reading-method-capi_4ccd34b72ba2cc0b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21887)

  unpack 8-bit symbols (full bytes) into one-bit symbols

  **Call shape [`liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L21887):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unpack_bytes(input__sym_in input__sym_in_len input__sym_out input__sym_out_len input__num_written)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  unpack 8-bit symbols (full bytes) into one-bit symbols

  </details>

  **C implementation:** [pack_bytes.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-224)

  Source: [pack_bytes.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-218) · [liquid.h:10784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10784) · [LMX adapter: audio.lm2:21863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_674d4b76bdc2e2c1).

  <a id="reading-method-capi_674d4b76bdc2e2c1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L26232)

  unpack soft bits into symbol

  **Call shape [`liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L26232):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unpack_soft_bits(input__sym_in input__bps input__soft_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  unpack soft bits into symbol

  </details>

  **C implementation:** [modem_utilities.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-298)

  Source: [modem_utilities.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-294) · [liquid.h:8842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8842) · [LMX adapter: audio.lm2:26223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26223)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b5a3c5c9d144d3).

  <a id="reading-method-capi_76b5a3c5c9d144d3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-crc"></a>
### CRC checks

| Arguments | Meaning and use |
| --- | --- |
| `_scheme` | Selected CRC algorithm. |
| `_msg`, `_n` | Message buffer and payload byte length. For append, the buffer also holds the CRC. |
| `_key` | Computed CRC value for a separate check. |

- [`audio.dsp\crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L10835)

  generate error-detection key and append to end of message

  **Call shape [`crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L10835):**

  ```lm2
  audio.dsp\liquid_dsp\crc_append_key(input__scheme input__msg input__n)
  ```

  **C implementation:** [crc.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-142)

  Source: [crc.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-138) · [liquid.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1728) · [LMX adapter: audio.lm2:10825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0750687548246f94).

  <a id="reading-method-capi_0750687548246f94"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L10843)

  check message with key appended to end of array

  **Call shape [`crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L10843):**

  ```lm2
  audio.dsp\liquid_dsp\crc_check_key(input__scheme input__msg input__n)
  ```

  **C implementation:** [crc.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-183)

  Source: [crc.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-179) · [liquid.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1746) · [LMX adapter: audio.lm2:10825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b85677ddebb36f).

  <a id="reading-method-capi_40b85677ddebb36f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L10857)

  generate error-detection key

  **Call shape [`crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L10857):**

  ```lm2
  audio.dsp\liquid_dsp\crc_generate_key(input__scheme input__msg input__n)
  ```

  **C implementation:** [crc.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-117)

  Source: [crc.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-113) · [liquid.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1720) · [LMX adapter: audio.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10847)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5871078ddc9f9f9).

  <a id="reading-method-capi_e5871078ddc9f9f9"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6065)

  get length of CRC (bytes)

  **Call shape [`crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6065):**

  ```lm2
  audio.dsp\liquid_dsp\crc_get_length(input__scheme)
  ```

  <a id="worked-capi_54d00b8371389dc9"></a>
  **LMX example · `crc_get_length`**

  Compare the result of `crc_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\crc_get_length(_scheme)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [crc.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-97)

  Source: [crc.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-96) · [liquid.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1717) · [LMX adapter: audio.lm2:6059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6059)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54d00b8371389dc9).

  <a id="reading-method-capi_54d00b8371389dc9"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L6071)

  get size of key (bytes)

  **Call shape [`crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L6071):**

  ```lm2
  audio.dsp\liquid_dsp\crc_sizeof_key(input__scheme)
  ```

  **C implementation:** [crc.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-203)

  Source: [crc.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-202) · [liquid.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1754) · [LMX adapter: audio.lm2:6059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6059)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4aa57718af719fc).

  <a id="reading-method-capi_c4aa57718af719fc"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L10873)

  validate message using error-detection key

  **Call shape [`crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L10873):**

  ```lm2
  audio.dsp\liquid_dsp\crc_validate_message(input__scheme input__msg input__n input__key)
  ```

  **C implementation:** [crc.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-164)

  Source: [crc.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-159) · [liquid.h:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1736) · [LMX adapter: audio.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10862)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf1f6c1ee0eb3db).

  <a id="reading-method-capi_2bf1f6c1ee0eb3db"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

<a id="family-dsp-fec"></a>
### Error correction

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_scheme`, `_opts` | FEC scheme and options. |
| `_msg_dec`, `_dec_msg_len`, `_msg_enc` | Source/decoded bytes, their length and encoded buffer. Obtain encoded capacity through `fec_get_enc_msg_length`. |
| `_msg_len` | Message length used to calculate the selected scheme’s parameters. |

- [`audio.dsp\fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L6804)

  Copy object including all internal objects and state

  **Call shape [`fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L6804):**

  ```lm2
  audio.dsp\liquid_dsp\fec_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [fec.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-573)

  Source: [fec.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-572) · [liquid.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1837) · [LMX adapter: audio.lm2:6798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6798)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d1b3701805afb1b).

  <a id="reading-method-capi_5d1b3701805afb1b"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_create`](../../docs/core_catalog/bindings/audio.lm2#L12107)

  Create a fec object of a particular scheme

  **Call shape [`fec_create`](../../docs/core_catalog/bindings/audio.lm2#L12107):**

  ```lm2
  audio.dsp\liquid_dsp\fec_create(input__scheme input__opts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create a fec object of a particular scheme

  </details>

  **C implementation:** [fec.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-473)

  Source: [fec.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-470) · [liquid.h:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1822) · [LMX adapter: audio.lm2:12099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12099)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bdf7c1d348bc25c).

  <a id="reading-method-capi_5bdf7c1d348bc25c"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L12151)

  Decode a block of data using a fec scheme

  **Call shape [`fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L12151):**

  ```lm2
  audio.dsp\liquid_dsp\fec_decode(input__q input__dec_msg_len input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  decode a block of data using a fec scheme

  </details>

  **C implementation:** [fec.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-682)

  Source: [fec.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-677) · [liquid.h:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1856) · [LMX adapter: audio.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12140)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f24e237d3c5ebe4d).

  <a id="reading-method-capi_f24e237d3c5ebe4d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L12160)

  Decode a block of data using a fec scheme (soft decision)

  **Call shape [`fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L12160):**

  ```lm2
  audio.dsp\liquid_dsp\fec_decode_soft(input__q input__dec_msg_len input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  decode a block of data using a fec scheme

  </details>

  **C implementation:** [fec.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-696)

  Source: [fec.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-691) · [liquid.h:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1866) · [LMX adapter: audio.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12140)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84b62893cded642d).

  <a id="reading-method-capi_84b62893cded642d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6814)

  Destroy fec object, freeing all internal memory

  **Call shape [`fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6814):**

  ```lm2
  audio.dsp\liquid_dsp\fec_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy fec object

  </details>

  **C implementation:** [fec.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-584)

  Source: [fec.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-583) · [liquid.h:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1840) · [LMX adapter: audio.lm2:6808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f059c2ab505b6e49).

  <a id="reading-method-capi_f059c2ab505b6e49"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L12136)

  Encode a block of data using a fec scheme

  **Call shape [`fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L12136):**

  ```lm2
  audio.dsp\liquid_dsp\fec_encode(input__q input__dec_msg_len input__msg_dec input__msg_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  encode a block of data using a fec scheme

  </details>

  **C implementation:** [fec.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-668)

  Source: [fec.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-663) · [liquid.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1846) · [LMX adapter: audio.lm2:12125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12125)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d82a9a040d9b68b).

  <a id="reading-method-capi_0d82a9a040d9b68b"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L12120)

  Return the encoded message length using a particular error- correction scheme (object-independent method)

  **Call shape [`fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L12120):**

  ```lm2
  audio.dsp\liquid_dsp\fec_get_enc_msg_length(input__scheme input__msg_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  return the encoded message length using a particular error-
  correction scheme (object-independent method)

  </details>

  **C implementation:** [fec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-208)

  Source: [fec.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-204) · [liquid.h:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1811) · [LMX adapter: audio.lm2:12112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12112)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d38a9f72772277e9).

  <a id="reading-method-capi_d38a9f72772277e9"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L6831)

  Get the theoretical rate of a particular forward error- correction scheme (object-independent method)

  **Call shape [`fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L6831):**

  ```lm2
  audio.dsp\liquid_dsp\fec_get_rate(input__scheme)
  ```

  <a id="worked-capi_2291a0af825c61a3"></a>
  **LMX example · `fec_get_rate`**

  Measure how far the result of `fec_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\fec_get_rate(_scheme)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  get the theoretical rate of a particular forward error-
  correction scheme (object-independent method)

  </details>

  **C implementation:** [fec.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-400)

  Source: [fec.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-398) · [liquid.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1818) · [LMX adapter: audio.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2291a0af825c61a3).

  <a id="reading-method-capi_2291a0af825c61a3"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_print`](../../docs/core_catalog/bindings/audio.lm2#L6820)

  Print fec object internals to stdout

  **Call shape [`fec_print`](../../docs/core_catalog/bindings/audio.lm2#L6820):**

  ```lm2
  audio.dsp\liquid_dsp\fec_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print basic fec object internals

  </details>

  **C implementation:** [fec.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-655)

  Source: [fec.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-654) · [liquid.h:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1843) · [LMX adapter: audio.lm2:6808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41ed420371f001bf).

  <a id="reading-method-capi_41ed420371f001bf"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12094)

  Recreate fec object with new scheme, handling internal memory allocation and re-allocation appropriately

  **Call shape [`fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12094):**

  ```lm2
  audio.dsp\liquid_dsp\fec_recreate(input__q input__scheme input__opts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  recreate a fec object

  </details>

  **C implementation:** [fec.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-558)

  Source: [fec.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-554) · [liquid.h:1828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1828) · [LMX adapter: audio.lm2:12084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12084)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfb25ab10c572b99).

  <a id="reading-method-capi_cfb25ab10c572b99"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\hamming`](../../docs/core_catalog/bindings/audio.lm2#L30569)

  **Call shape [`hamming`](../../docs/core_catalog/bindings/audio.lm2#L30569):**

  ```lm2
  audio.dsp\liquid_dsp\hamming(input__i input__wlen)
  ```

  **C implementation:** [windows.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-377)

  Source: [liquid.h:7977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7977) · [LMX adapter: audio.lm2:30545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30545) · [windows.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3add4e1d7047eb2c).

  <a id="reading-method-capi_3add4e1d7047eb2c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-interleaver"></a>
### Interleaving

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_depth` | Message byte length and interleaver depth. |
| `_msg_dec`, `_msg_enc` | Original and interleaved sequences; decode restores the original order. |

- [`audio.dsp\interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L9486)

  Copy object including all internal objects and state

  **Call shape [`interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L9486):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy interleaver object

  </details>

  **C implementation:** [interleaver.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-96)

  Source: [interleaver.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-95) · [liquid.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1985) · [LMX adapter: audio.lm2:9480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_610b6fed08524617).

  <a id="reading-method-capi_610b6fed08524617"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L30960)

  Create interleaver for a specified number of input bytes

  **Call shape [`interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L30960):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_create(input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create interleaver of length _n input/output bytes

  </details>

  **C implementation:** [interleaver.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-78)

  Source: [interleaver.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-77) · [liquid.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1981) · [LMX adapter: audio.lm2:30954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30954)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04228a491edace77).

  <a id="reading-method-capi_04228a491edace77"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L16287)

  Execute reverse interleaver (decoder)

  **Call shape [`interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L16287):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_decode(input__q input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  execute reverse interleaver (decoder)

  </details>

  **C implementation:** [interleaver.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-173)

  Source: [interleaver.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-169) · [liquid.h:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2016) · [LMX adapter: audio.lm2:16278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16278)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e4ada4eb1c6971b8).

  <a id="reading-method-capi_e4ada4eb1c6971b8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16295)

  Execute reverse interleaver (decoder) on soft bits

  **Call shape [`interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16295):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_decode_soft(input__q input__msg_enc input__msg_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  execute reverse interleaver (decoder) on soft bits

  </details>

  **C implementation:** [interleaver.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-192)

  Source: [interleaver.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-188) · [liquid.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2024) · [LMX adapter: audio.lm2:16278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16278)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6af190fd7c540e34).

  <a id="reading-method-capi_6af190fd7c540e34"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9496)

  Destroy interleaver object

  **Call shape [`interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9496):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy interleaver object

  </details>

  **C implementation:** [interleaver.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-106)

  Source: [interleaver.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-105) · [liquid.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1988) · [LMX adapter: audio.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9490)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7c9881ccac8ed91b).

  <a id="reading-method-capi_7c9881ccac8ed91b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L16266)

  Execute forward interleaver (encoder)

  **Call shape [`interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L16266):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_encode(input__q input__msg_dec input__msg_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  execute forward interleaver (encoder)

  </details>

  **C implementation:** [interleaver.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-135)

  Source: [interleaver.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-131) · [liquid.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2000) · [LMX adapter: audio.lm2:16257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16257)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa1a362b0e349aed).

  <a id="reading-method-capi_fa1a362b0e349aed"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16274)

  Execute forward interleaver (encoder) on soft bits

  **Call shape [`interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L16274):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_encode_soft(input__q input__msg_dec input__msg_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  execute forward interleaver (encoder) on soft bits

  </details>

  **C implementation:** [interleaver.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-154)

  Source: [interleaver.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-150) · [liquid.h:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2008) · [LMX adapter: audio.lm2:16257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16257)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a530d36796692a45).

  <a id="reading-method-capi_a530d36796692a45"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L9502)

  Print interleaver object internals

  **Call shape [`interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L9502):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print interleaver internals

  </details>

  **C implementation:** [interleaver.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-114)

  Source: [interleaver.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-113) · [liquid.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1991) · [LMX adapter: audio.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9490)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b4c86f1513c64ad).

  <a id="reading-method-capi_9b4c86f1513c64ad"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L16308)

  Set depth (number of internal iterations)

  **Call shape [`interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L16308):**

  ```lm2
  audio.dsp\liquid_dsp\interleaver_set_depth(input__q input__depth)
  ```

  <a id="worked-capi_cbd8aa831ae1f199"></a>
  **LMX example · `interleaver_set_depth`**

  Compare the result of `interleaver_set_depth` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\interleaver_set_depth(_q _depth)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  set depth (number of internal iterations)

  </details>

  **C implementation:** [interleaver.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-124)

  Source: [interleaver.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-123) · [liquid.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1994) · [LMX adapter: audio.lm2:16300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cbd8aa831ae1f199).

  <a id="reading-method-capi_cbd8aa831ae1f199"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-scramble"></a>
### Scrambling

**Arguments:** `_x`, `_len` — Array and message byte length; scramble/unscramble modifies it in place. The soft form stores eight soft bits per byte.

- [`audio.dsp\scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21815)

  Data scrambler : whiten data sequence

  **Call shape [`scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21815):**

  ```lm2
  audio.dsp\liquid_dsp\scramble_data(input__x input__len)
  ```

  <a id="worked-capi_f1e6a776d07fe440"></a>
  **LMX example · `scramble_data`**

  Count calls to `scramble_data` while processing the next item.

  ```lm2
  if: hasItem
      audio.dsp\liquid_dsp\scramble_data(_x _len)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  data scrambler

  </details>

  **C implementation:** [scramble.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-31)

  Source: [scramble.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-23) · [liquid.h:10564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10564) · [LMX adapter: audio.lm2:21808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e6a776d07fe440).

  <a id="reading-method-capi_f1e6a776d07fe440"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21821)

  **Call shape [`unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L21821):**

  ```lm2
  audio.dsp\liquid_dsp\unscramble_data(input__x input__len)
  ```

  **C implementation:** [scramble.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-53)

  Source: [liquid.h:10566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10566) · [LMX adapter: audio.lm2:21808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f314a80ae74dd1).

  <a id="reading-method-capi_20f314a80ae74dd1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L21828)

  unscramble soft bits _n : original message length (bytes)

  **Call shape [`unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L21828):**

  ```lm2
  audio.dsp\liquid_dsp\unscramble_data_soft(input__x input__len)
  ```

  **C implementation:** [scramble.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-63)

  Source: [scramble.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-60) · [liquid.h:10567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10567) · [LMX adapter: audio.lm2:21808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a20330cccd200659).

  <a id="reading-method-capi_a20330cccd200659"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
