# Coding and error detection

Coding and error detection — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

CRC provides an integrity check, FEC adds redundancy for error correction, and interleaving permutes data before transmission. The selected scheme determines encoded and original block sizes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4636) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L20915) — counts the number of different bits between two symbols
- [`audio\dsp\count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L11052) — counts the number of different bits between two arrays of symbols
- [`audio\dsp\gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L21029) — Decode Gray code into the ordinary binary representation of an unsigned integer.
- [`audio\dsp\gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L21034) — Convert an unsigned integer to Gray code, so that the codes for successive values differ by exactly one bit.
- [`audio\dsp\liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L20952) — Count leading zeros in an integer
- [`audio\dsp\liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L20957) — Count the number of ones in an integer (native length)
- [`audio\dsp\liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L20962) — Count number of ones in an integer (native length), modulo 2
- [`audio\dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L20264) — Count the number of ones in a 16-bit integer, modulo 2
- [`audio\dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L20291) — Count the number of ones in a 32-bit integer, modulo 2
- [`audio\dsp\liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L20269) — Count the number of ones in a 16-bit integer
- [`audio\dsp\liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L20296) — Count the number of ones in a 32-bit integer
- [`audio\dsp\liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L20481)
- [`audio\dsp\liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L11886) — circular shift array to the left _b bits
- [`audio\dsp\liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L11891) — shift array to the left _b bits, filling in zeros
- [`audio\dsp\liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L11896) — circular shift array to the left _b bytes
- [`audio\dsp\liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L11901) — shift array to the left _b bytes, filling in zeros
- [`audio\dsp\liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L20967)
- [`audio\dsp\liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L12326) — pack binary array with symbol(s)
- [`audio\dsp\liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L11733) — pack one-bit symbols into bytes (8-bit symbols)
- [`audio\dsp\liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L11583) — pack soft bits into symbol
- [`audio\dsp\liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L11906) — circular shift array to the right _b bits
- [`audio\dsp\liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L11911) — shift array to the right _b bits, filling in zeros
- [`audio\dsp\liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L11916) — circular shift array to the right _b bytes
- [`audio\dsp\liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L12108) — repack bytes with arbitrary symbol sizes
- [`audio\dsp\liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L20330) — reverse byte, word, etc.
- [`audio\dsp\liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L20977)
- [`audio\dsp\liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L20982)
- [`audio\dsp\liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L20987)
- [`audio\dsp\liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L11921) — shift array to the right _b bytes, filling in zeros
- [`audio\dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L11933) — print bitstring to char array
- [`audio\dsp\liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L12311) — unpack symbols from binary array
- [`audio\dsp\liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L11738) — unpack 8-bit symbols (full bytes) into one-bit symbols
- [`audio\dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L14585) — unpack soft bits into symbol


<a id="family-dsp-crc"></a>
### CRC checks

| Arguments | Meaning and use |
| --- | --- |
| `_scheme` | Selected CRC algorithm. |
| `_msg`, `_n` | Message buffer and payload byte length. For append, the buffer also holds the CRC. |
| `_key` | Computed CRC value for a separate check. |

- [`audio\dsp\crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L8965) — generate error-detection key and append to end of message
- [`audio\dsp\crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L8970) — check message with key appended to end of array
- [`audio\dsp\crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L8975)
- [`audio\dsp\crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L19928) — get length of CRC (bytes)
- [`audio\dsp\crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L19933) — get size of key (bytes)
- [`audio\dsp\crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L8989) — validate message using error-detection key


<a id="family-dsp-fec"></a>
### Error correction

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_scheme`, `_opts` | FEC scheme and options. |
| `_msg_dec`, `_dec_msg_len`, `_msg_enc` | Source/decoded bytes, their length and encoded buffer. Obtain encoded capacity through `fec_get_enc_msg_length`. |
| `_msg_len` | Message length used to calculate the selected scheme’s parameters. |

- [`audio\dsp\fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L16309) — Copy object including all internal objects and state
- [`audio\dsp\fec_create`](../../docs/core_catalog/bindings/audio.lm2#L8203) — Create a fec object of a particular scheme
- [`audio\dsp\fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L10419) — Decode a block of data using a fec scheme
- [`audio\dsp\fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L10424) — Decode a block of data using a fec scheme (soft decision)
- [`audio\dsp\fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16314) — Destroy fec object, freeing all internal memory
- [`audio\dsp\fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L10406) — Encode a block of data using a fec scheme
- [`audio\dsp\fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L10301)
- [`audio\dsp\fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L19938) — Get the theoretical rate of a particular forward error- correction scheme (object-independent method)
- [`audio\dsp\fec_print`](../../docs/core_catalog/bindings/audio.lm2#L16319) — Print fec object internals to stdout
- [`audio\dsp\fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L7620) — Recreate fec object with new scheme, handling internal memory allocation and re-allocation appropriately
- [`audio\dsp\hamming`](../../docs/core_catalog/bindings/audio.lm2#L20456)


<a id="family-dsp-interleaver"></a>
### Interleaving

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_depth` | Message byte length and interleaver depth. |
| `_msg_dec`, `_msg_enc` | Original and interleaved sequences; decode restores the original order. |

- [`audio\dsp\interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L17564) — Copy object including all internal objects and state
- [`audio\dsp\interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L20711) — Create interleaver for a specified number of input bytes
- [`audio\dsp\interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L8528) — Execute reverse interleaver (decoder)
- [`audio\dsp\interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L8533) — Execute reverse interleaver (decoder) on soft bits
- [`audio\dsp\interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17569)
- [`audio\dsp\interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L8499) — Execute forward interleaver (encoder)
- [`audio\dsp\interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L8504) — Execute forward interleaver (encoder) on soft bits
- [`audio\dsp\interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L17574) — Print interleaver object internals
- [`audio\dsp\interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L10139) — Set depth (number of internal iterations)


<a id="family-dsp-scramble"></a>
### Scrambling

**Arguments:** `_x`, `_len` — Array and message byte length; scramble/unscramble modifies it in place. The soft form stores eight soft bits per byte.

- [`audio\dsp\scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L11369) — Data scrambler : whiten data sequence
- [`audio\dsp\unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L11374)
- [`audio\dsp\unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L11379)


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
