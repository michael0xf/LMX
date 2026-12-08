# Coding and error detection

Coding and error detection — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

CRC provides an integrity check, FEC adds redundancy for error correction, and interleaving permutes data before transmission. The selected scheme determines encoded and original block sizes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4616) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L33355)

  useful functions

  **Call shape [`count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L33355):**

  ```lm2
  audio\dsp\liquid_dsp\count_bit_errors(input__s1 input__s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-128)

  Source: [byte_utilities.c:127](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L127) · [liquid.h:8814](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_acf312a785bf6c40).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: count_bit_errors](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8817)

- [`audio\dsp\count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L23117)

  counts the number of different bits between two arrays of symbols

  **Call shape [`count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L23117):**

  ```lm2
  audio\dsp\liquid_dsp\count_bit_errors_array(input__msg0 input__msg1 input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-138)

  Source: [byte_utilities.c:134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L134) · [liquid.h:8819](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c1af902dcf5c113).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: count_bit_errors_array](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8823)

- [`audio\dsp\gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L33486)

  converts a gray-encoded symbol to binary-coded decimal (BCD)

  **Call shape [`gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L33486):**

  ```lm2
  audio\dsp\liquid_dsp\gray_decode(input_symbol_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [modem_utilities.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-252)

  Source: [modem_utilities.c:251](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L251) · [liquid.h:8831](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8831)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_375fed7186eb2e22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gray_decode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8832)

- [`audio\dsp\gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L33492)

  converts binary-coded decimal (BCD) to gray, ensuring successive values differ by exactly one bit

  **Call shape [`gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L33492):**

  ```lm2
  audio\dsp\liquid_dsp\gray_encode(input_symbol_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [modem_utilities.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-246)

  Source: [modem_utilities.c:245](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L245) · [liquid.h:8827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8827)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e19bfb890fdf4c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: gray_encode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8829)

- [`audio\dsp\liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L33400)

  Count leading zeros in an integer

  **Call shape [`liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L33400):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_leading_zeros(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msb_index.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=en#line-62)

  Source: [msb_index.c:60](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/msb_index.c#L60) · [liquid.h:10907](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10907)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb2c955176b6a233).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_count_leading_zeros](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10908)

- [`audio\dsp\liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L33406)

  Count the number of ones in an integer (native length)

  **Call shape [`liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L33406):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-52)

  Source: [byte_utilities.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L51) · [liquid.h:10882](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10882)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cbdf6e17c21cdbbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_count_ones](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10883)

- [`audio\dsp\liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L33412)

  Count number of ones in an integer (native length), modulo 2

  **Call shape [`liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L33412):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_mod2(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-83)

  Source: [byte_utilities.c:82](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L82) · [liquid.h:10891](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10891)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5a14f6d5c6ecc18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_count_ones_mod2](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10892)

- [`audio\dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33515)

  Count the number of ones in a 16-bit integer, modulo 2

  **Call shape [`liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33515):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_mod2_uint16(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-71)

  Source: [byte_utilities.c:70](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L70) · [liquid.h:10885](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_247482bf00fbdcff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_count_ones_mod2_uint16](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10886)

- [`audio\dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33544)

  Count the number of ones in a 32-bit integer, modulo 2

  **Call shape [`liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33544):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_mod2_uint32(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-77)

  Source: [byte_utilities.c:76](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L76) · [liquid.h:10888](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10888)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc81ece23ac317df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_count_ones_mod2_uint32](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10889)

- [`audio\dsp\liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33521)

  Count the number of ones in a 16-bit integer

  **Call shape [`liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33521):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_uint16(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-35)

  Source: [byte_utilities.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L34) · [liquid.h:10876](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9ba466169ba44de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_count_ones_uint16](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10877)

- [`audio\dsp\liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33550)

  Count the number of ones in a 32-bit integer

  **Call shape [`liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33550):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_count_ones_uint32(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-42)

  Source: [liquid.h:10879](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10879) · [liquid.h:10880](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10880)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61e1e995d9bb3f61).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_count_ones_uint32](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10880)

- [`audio\dsp\liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L32715)

  Hamming window

  **Call shape [`liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L32715):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_hamming(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-234)

  Source: [windows.c:233](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L233) · [liquid.h:7913](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7913)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_131c1e2a944c29c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_hamming](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7916)

- [`audio\dsp\liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23263)

  circular shift array to the left _b bits

  **Call shape [`liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23263):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lbcircshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bshift_array.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-78)

  Source: [bshift_array.c:74](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L74) · [liquid.h:10828](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd7d8d6babd75657).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_lbcircshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10832)

- [`audio\dsp\liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L23271)

  shift array to the left _b bits, filling in zeros

  **Call shape [`liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L23271):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lbshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bshift_array.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-40)

  Source: [bshift_array.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L36) · [liquid.h:10812](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10812)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3d4eb449e373bba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_lbshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10816)

- [`audio\dsp\liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23279)

  circular shift array to the left _b bytes

  **Call shape [`liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23279):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lcircshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shift_array.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-85)

  Source: [shift_array.c:81](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L81) · [liquid.h:10860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10860)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc8c36f37148ee91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_lcircshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10864)

- [`audio\dsp\liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L23287)

  shift array to the left _b bytes, filling in zeros

  **Call shape [`liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L23287):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shift_array.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-40)

  Source: [shift_array.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L36) · [liquid.h:10844](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10844)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b227c64c70905254).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_lshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10848)

- [`audio\dsp\liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L33418)

  Most-significant bit index

  **Call shape [`liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L33418):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_msb_index(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msb_index.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmsb_index.c&lang=en#line-95)

  Source: [msb_index.c:67](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/msb_index.c#L67) · [liquid.h:10978](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10978)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71910f85d1cf960d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_msb_index](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10979)

- [`audio\dsp\liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L23438)

  pack binary array with symbol(s)

  **Call shape [`liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L23438):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_pack_array(input__src input__n input__k input__b input__sym_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pack_bytes.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-40)

  Source: [pack_bytes.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L34) · [liquid.h:10748](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_598218bda6a3a9e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_pack_array](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10754)

- [`audio\dsp\liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L23204)

  pack one-bit symbols into bytes (8-bit symbols)

  **Call shape [`liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L23204):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_pack_bytes(input__sym_in input__sym_in_len input__sym_out input__sym_out_len input__num_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pack_bytes.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-182)

  Source: [pack_bytes.c:176](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L176) · [liquid.h:10772](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58c5e278feef5bfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_pack_bytes](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10778)

- [`audio\dsp\liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L23229)

  pack soft bits into symbol

  **Call shape [`liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L23229):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_pack_soft_bits(input__soft_bits input__bps input__sym_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [modem_utilities.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-276)

  Source: [modem_utilities.c:272](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L272) · [liquid.h:8834](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8834)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cff90e855e6762b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_pack_soft_bits](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8838)

- [`audio\dsp\liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23295)

  circular shift array to the right _b bits

  **Call shape [`liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23295):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rbcircshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bshift_array.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-121)

  Source: [bshift_array.c:117](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L117) · [liquid.h:10836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10836)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86c851b999a0b9aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_rbcircshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10840)

- [`audio\dsp\liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L23303)

  shift array to the right _b bits, filling in zeros

  **Call shape [`liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L23303):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rbshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bshift_array.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbshift_array.c&lang=en#line-59)

  Source: [bshift_array.c:55](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/bshift_array.c#L55) · [liquid.h:10820](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10820)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d740c3b9cdc46cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_rbshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10824)

- [`audio\dsp\liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23311)

  circular shift array to the right _b bytes

  **Call shape [`liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L23311):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcircshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shift_array.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-122)

  Source: [shift_array.c:118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L118) · [liquid.h:10868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55f8a2cb478e6ed7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_rcircshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10872)

- [`audio\dsp\liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L23381)

  repack bytes with arbitrary symbol sizes

  **Call shape [`liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L23381):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_repack_bytes(input__sym_in input__sym_in_bps input__sym_in_len input__sym_out input__sym_out_bps input__sym_out_len input__num_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pack_bytes.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-264)

  Source: [pack_bytes.c:256](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L256) · [liquid.h:10796](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10796)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bbc73403fa70fb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_repack_bytes](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10804)

- [`audio\dsp\liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L32447)

  reverse byte, word, etc.

  **Call shape [`liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L32447):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_byte(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-212)

  Source: [byte_utilities.c:207](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L207) · [liquid.h:10987](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_468b9110d9552277).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_reverse_byte](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10988)

- [`audio\dsp\liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33430)

  reverse integer with 16 bits of data

  **Call shape [`liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33430):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_uint16(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-225)

  Source: [byte_utilities.c:224](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L224) · [liquid.h:10989](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10989)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ee976d2fe4cd452).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_reverse_uint16](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10989)

- [`audio\dsp\liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L33436)

  reverse integer with 24 bits of data

  **Call shape [`liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L33436):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_uint24(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-232)

  Source: [byte_utilities.c:231](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L231) · [liquid.h:10990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10990)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b0b323d18c661b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_reverse_uint24](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10990)

- [`audio\dsp\liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33442)

  reverse integer with 32 bits of data

  **Call shape [`liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33442):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_reverse_uint32(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-240)

  Source: [byte_utilities.c:239](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L239) · [liquid.h:10991](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10991)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eae270c3e4ba0e9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_reverse_uint32](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10991)

- [`audio\dsp\liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L23319)

  shift array to the right _b bytes, filling in zeros

  **Call shape [`liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L23319):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rshift(input__src input__n input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shift_array.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fshift_array.c&lang=en#line-62)

  Source: [shift_array.c:58](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/shift_array.c#L58) · [liquid.h:10852](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10852)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edd7604d97b33ef2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_rshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10856)

- [`audio\dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L19571)

  print bitstring to char array

  **Call shape [`liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L19571):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sprintf_bitstring(input__str input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-161)

  Source: [byte_utilities.c:160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L160) · [liquid.h:10984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7842c2fa5502e3b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_sprintf_bitstring](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10985)

- [`audio\dsp\liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L23419)

  unpack symbols from binary array

  **Call shape [`liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L23419):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unpack_array(input__src input__n input__k input__b input__sym_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pack_bytes.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-114)

  Source: [pack_bytes.c:108](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L108) · [liquid.h:10760](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10760)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ccd34b72ba2cc0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_unpack_array](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10766)

- [`audio\dsp\liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L23214)

  unpack 8-bit symbols (full bytes) into one-bit symbols

  **Call shape [`liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L23214):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unpack_bytes(input__sym_in input__sym_in_len input__sym_out input__sym_out_len input__num_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pack_bytes.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fpack_bytes.c&lang=en#line-224)

  Source: [pack_bytes.c:218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/pack_bytes.c#L218) · [liquid.h:10784](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10784)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_674d4b76bdc2e2c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_unpack_bytes](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10790)

- [`audio\dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L27724)

  unpack soft bits into symbol

  **Call shape [`liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L27724):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unpack_soft_bits(input__sym_in input__bps input__soft_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [modem_utilities.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-298)

  Source: [modem_utilities.c:294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/modem/src/modem_utilities.c#L294) · [liquid.h:8842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8842)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76b5a3c5c9d144d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_unpack_soft_bits](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8846)

<a id="family-dsp-crc"></a>
### CRC checks

| Arguments | Meaning and use |
| --- | --- |
| `_scheme` | Selected CRC algorithm. |
| `_msg`, `_n` | Message buffer and payload byte length. For append, the buffer also holds the CRC. |
| `_key` | Computed CRC value for a separate check. |

- [`audio\dsp\crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L11858)

  generate error-detection key and append to end of message

  **Call shape [`crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L11858):**

  ```lm2
  audio\dsp\liquid_dsp\crc_append_key(input__scheme input__msg input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-142)

  Source: [crc.c:138](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L138) · [liquid.h:1728](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0750687548246f94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: crc_append_key](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1732)

- [`audio\dsp\crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L11866)

  check message with key appended to end of array

  **Call shape [`crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L11866):**

  ```lm2
  audio\dsp\liquid_dsp\crc_check_key(input__scheme input__msg input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-183)

  Source: [crc.c:179](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L179) · [liquid.h:1746](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1746)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b85677ddebb36f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: crc_check_key](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1750)

- [`audio\dsp\crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L11880)

  generate error-detection key

  **Call shape [`crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L11880):**

  ```lm2
  audio\dsp\liquid_dsp\crc_generate_key(input__scheme input__msg input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-117)

  Source: [crc.c:113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L113) · [liquid.h:1720](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1720)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5871078ddc9f9f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: crc_generate_key](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1724)

- [`audio\dsp\crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6048)

  get length of CRC (bytes)

  **Call shape [`crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6048):**

  ```lm2
  audio\dsp\liquid_dsp\crc_get_length(input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-97)

  Source: [crc.c:96](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L96) · [liquid.h:1717](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54d00b8371389dc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: crc_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1718)

- [`audio\dsp\crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L6054)

  get size of key (bytes)

  **Call shape [`crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L6054):**

  ```lm2
  audio\dsp\liquid_dsp\crc_sizeof_key(input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-203)

  Source: [crc.c:202](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L202) · [liquid.h:1754](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1754)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4aa57718af719fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: crc_sizeof_key](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1755)

- [`audio\dsp\crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L11897)

  validate message using error-detection key

  **Call shape [`crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L11897):**

  ```lm2
  audio\dsp\liquid_dsp\crc_validate_message(input__scheme input__msg input__n input__key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-164)

  Source: [crc.c:159](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/crc.c#L159) · [liquid.h:1736](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1736)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf1f6c1ee0eb3db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: crc_validate_message](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1741)

<a id="family-dsp-fec"></a>
### Error correction

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_scheme`, `_opts` | FEC scheme and options. |
| `_msg_dec`, `_dec_msg_len`, `_msg_enc` | Source/decoded bytes, their length and encoded buffer. Obtain encoded capacity through `fec_get_enc_msg_length`. |
| `_msg_len` | Message length used to calculate the selected scheme’s parameters. |

- [`audio\dsp\fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L6967)

  Copy object including all internal objects and state

  **Call shape [`fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L6967):**

  ```lm2
  audio\dsp\liquid_dsp\fec_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-573)

  Source: [fec.c:572](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L572) · [liquid.h:1837](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d1b3701805afb1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1838)

- [`audio\dsp\fec_create`](../../docs/core_catalog/bindings/audio.lm2#L13152)

  Create a fec object of a particular scheme

  **Call shape [`fec_create`](../../docs/core_catalog/bindings/audio.lm2#L13152):**

  ```lm2
  audio\dsp\liquid_dsp\fec_create(input__scheme input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-473)

  Source: [fec.c:470](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L470) · [liquid.h:1822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1822)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bdf7c1d348bc25c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1825)

- [`audio\dsp\fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L13198)

  Decode a block of data using a fec scheme

  **Call shape [`fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L13198):**

  ```lm2
  audio\dsp\liquid_dsp\fec_decode(input__q input__dec_msg_len input__msg_enc input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-682)

  Source: [fec.c:677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L677) · [liquid.h:1856](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1856)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f24e237d3c5ebe4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_decode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1861)

- [`audio\dsp\fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L13207)

  Decode a block of data using a fec scheme (soft decision)

  **Call shape [`fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L13207):**

  ```lm2
  audio\dsp\liquid_dsp\fec_decode_soft(input__q input__dec_msg_len input__msg_enc input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-696)

  Source: [fec.c:691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L691) · [liquid.h:1866](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84b62893cded642d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_decode_soft](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1871)

- [`audio\dsp\fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6977)

  Destroy fec object, freeing all internal memory

  **Call shape [`fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6977):**

  ```lm2
  audio\dsp\liquid_dsp\fec_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-584)

  Source: [fec.c:583](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L583) · [liquid.h:1840](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1840)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f059c2ab505b6e49).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1841)

- [`audio\dsp\fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L13182)

  Encode a block of data using a fec scheme

  **Call shape [`fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L13182):**

  ```lm2
  audio\dsp\liquid_dsp\fec_encode(input__q input__dec_msg_len input__msg_dec input__msg_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-668)

  Source: [fec.c:663](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L663) · [liquid.h:1846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d82a9a040d9b68b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_encode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1851)

- [`audio\dsp\fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L13165)

  Return the encoded message length using a particular error- correction scheme (object-independent method)

  **Call shape [`fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L13165):**

  ```lm2
  audio\dsp\liquid_dsp\fec_get_enc_msg_length(input__scheme input__msg_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-208)

  Source: [fec.c:204](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L204) · [liquid.h:1811](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d38a9f72772277e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_get_enc_msg_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1815)

- [`audio\dsp\fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L7004)

  Get the theoretical rate of a particular forward error- correction scheme (object-independent method)

  **Call shape [`fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L7004):**

  ```lm2
  audio\dsp\liquid_dsp\fec_get_rate(input__scheme)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-400)

  Source: [fec.c:398](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L398) · [liquid.h:1818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1818)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2291a0af825c61a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_get_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1820)

- [`audio\dsp\fec_print`](../../docs/core_catalog/bindings/audio.lm2#L6983)

  Print fec object internals to stdout

  **Call shape [`fec_print`](../../docs/core_catalog/bindings/audio.lm2#L6983):**

  ```lm2
  audio\dsp\liquid_dsp\fec_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-655)

  Source: [fec.c:654](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L654) · [liquid.h:1843](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1843)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41ed420371f001bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1844)

- [`audio\dsp\fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13139)

  Recreate fec object with new scheme, handling internal memory allocation and re-allocation appropriately

  **Call shape [`fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13139):**

  ```lm2
  audio\dsp\liquid_dsp\fec_recreate(input__q input__scheme input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-558)

  Source: [fec.c:554](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/fec.c#L554) · [liquid.h:1828](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfb25ab10c572b99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fec_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1833)

- [`audio\dsp\hamming`](../../docs/core_catalog/bindings/audio.lm2#L32681)

  **Call shape [`hamming`](../../docs/core_catalog/bindings/audio.lm2#L32681):**

  ```lm2
  audio\dsp\liquid_dsp\hamming(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-377)

  Source: [liquid.h:7977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7977) · [windows.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3add4e1d7047eb2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: hamming](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7977)

<a id="family-dsp-interleaver"></a>
### Interleaving

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_depth` | Message byte length and interleaver depth. |
| `_msg_dec`, `_msg_enc` | Original and interleaved sequences; decode restores the original order. |

- [`audio\dsp\interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L10287)

  Copy object including all internal objects and state

  **Call shape [`interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L10287):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-96)

  Source: [interleaver.c:95](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L95) · [liquid.h:1985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1985)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_610b6fed08524617).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1986)

- [`audio\dsp\interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L33086)

  Create interleaver for a specified number of input bytes

  **Call shape [`interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L33086):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_create(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-78)

  Source: [interleaver.c:77](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L77) · [liquid.h:1981](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1981)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04228a491edace77).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1983)

- [`audio\dsp\interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L17419)

  Execute reverse interleaver (decoder)

  **Call shape [`interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L17419):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_decode(input__q input__msg_enc input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-173)

  Source: [interleaver.c:169](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L169) · [liquid.h:2016](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2016)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e4ada4eb1c6971b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_decode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2020)

- [`audio\dsp\interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17427)

  Execute reverse interleaver (decoder) on soft bits

  **Call shape [`interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17427):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_decode_soft(input__q input__msg_enc input__msg_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-192)

  Source: [interleaver.c:188](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L188) · [liquid.h:2024](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2024)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6af190fd7c540e34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_decode_soft](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2028)

- [`audio\dsp\interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10297)

  Destroy interleaver object

  **Call shape [`interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10297):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-106)

  Source: [interleaver.c:105](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L105) · [liquid.h:1988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7c9881ccac8ed91b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1989)

- [`audio\dsp\interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L17397)

  Execute forward interleaver (encoder)

  **Call shape [`interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L17397):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_encode(input__q input__msg_dec input__msg_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-135)

  Source: [interleaver.c:131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L131) · [liquid.h:2000](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa1a362b0e349aed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_encode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2004)

- [`audio\dsp\interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17405)

  Execute forward interleaver (encoder) on soft bits

  **Call shape [`interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L17405):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_encode_soft(input__q input__msg_dec input__msg_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-154)

  Source: [interleaver.c:150](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L150) · [liquid.h:2008](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a530d36796692a45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_encode_soft](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2012)

- [`audio\dsp\interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L10303)

  Print interleaver object internals

  **Call shape [`interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L10303):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-114)

  Source: [interleaver.c:113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L113) · [liquid.h:1991](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1991)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b4c86f1513c64ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1992)

- [`audio\dsp\interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L17440)

  Set depth (number of internal iterations)

  **Call shape [`interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L17440):**

  ```lm2
  audio\dsp\liquid_dsp\interleaver_set_depth(input__q input__depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [interleaver.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Finterleaver.c&lang=en#line-124)

  Source: [interleaver.c:123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fec/src/interleaver.c#L123) · [liquid.h:1994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cbd8aa831ae1f199).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: interleaver_set_depth](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1997)

<a id="family-dsp-scramble"></a>
### Scrambling

**Arguments:** `_x`, `_len` — Array and message byte length; scramble/unscramble modifies it in place. The soft form stores eight soft bits per byte.

- [`audio\dsp\scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L23141)

  Data scrambler : whiten data sequence

  **Call shape [`scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L23141):**

  ```lm2
  audio\dsp\liquid_dsp\scramble_data(input__x input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scramble.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-31)

  Source: [scramble.c:23](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/random/src/scramble.c#L23) · [liquid.h:10564](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10564)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e6a776d07fe440).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: scramble_data](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10565)

- [`audio\dsp\unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L23147)

  **Call shape [`unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L23147):**

  ```lm2
  audio\dsp\liquid_dsp\unscramble_data(input__x input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scramble.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-53)

  Source: [liquid.h:10566](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10566)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f314a80ae74dd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: unscramble_data](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10566)

- [`audio\dsp\unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L23154)

  unscramble soft bits _n : original message length (bytes)

  **Call shape [`unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L23154):**

  ```lm2
  audio\dsp\liquid_dsp\unscramble_data_soft(input__x input__len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scramble.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Fscramble.c&lang=en#line-63)

  Source: [scramble.c:60](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/random/src/scramble.c#L60) · [liquid.h:10567](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a20330cccd200659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: unscramble_data_soft](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10567)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
