# Coding and error detection

Coding and error detection — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

CRC provides an integrity check, FEC adds redundancy for error correction, and interleaving permutes data before transmission. The selected scheme determines encoded and original block sizes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-coding"></a>
## Coding and error detection

Encode bit sequences and detect or correct errors.


<a id="family-dsp-bitops"></a>
### Bits, packing and Gray code

- `audio\dsp\count_bit_errors` — counts the number of different bits between two symbols
- `audio\dsp\count_bit_errors_array` — counts the number of different bits between two arrays of symbols
- `audio\dsp\gray_decode` — Decode Gray code into the ordinary binary representation of an unsigned integer.
- `audio\dsp\gray_encode` — Convert an unsigned integer to Gray code, so that the codes for successive values differ by exactly one bit.
- `audio\dsp\liquid_count_leading_zeros` — Count leading zeros in an integer
- `audio\dsp\liquid_count_ones` — Count the number of ones in an integer (native length)
- `audio\dsp\liquid_count_ones_mod2` — Count number of ones in an integer (native length), modulo 2
- `audio\dsp\liquid_count_ones_mod2_uint16` — Count the number of ones in a 16-bit integer, modulo 2
- `audio\dsp\liquid_count_ones_mod2_uint32` — Count the number of ones in a 32-bit integer, modulo 2
- `audio\dsp\liquid_count_ones_uint16` — Count the number of ones in a 16-bit integer
- `audio\dsp\liquid_count_ones_uint32` — Count the number of ones in a 32-bit integer
- `audio\dsp\liquid_hamming`
- `audio\dsp\liquid_lbcircshift` — circular shift array to the left _b bits
- `audio\dsp\liquid_lbshift` — shift array to the left _b bits, filling in zeros
- `audio\dsp\liquid_lcircshift` — circular shift array to the left _b bytes
- `audio\dsp\liquid_lshift` — shift array to the left _b bytes, filling in zeros
- `audio\dsp\liquid_msb_index`
- `audio\dsp\liquid_pack_array` — pack binary array with symbol(s)
- `audio\dsp\liquid_pack_bytes` — pack one-bit symbols into bytes (8-bit symbols)
- `audio\dsp\liquid_pack_soft_bits` — pack soft bits into symbol
- `audio\dsp\liquid_rbcircshift` — circular shift array to the right _b bits
- `audio\dsp\liquid_rbshift` — shift array to the right _b bits, filling in zeros
- `audio\dsp\liquid_rcircshift` — circular shift array to the right _b bytes
- `audio\dsp\liquid_repack_bytes` — repack bytes with arbitrary symbol sizes
- `audio\dsp\liquid_reverse_byte` — reverse byte, word, etc.
- `audio\dsp\liquid_reverse_uint16`
- `audio\dsp\liquid_reverse_uint24`
- `audio\dsp\liquid_reverse_uint32`
- `audio\dsp\liquid_rshift` — shift array to the right _b bytes, filling in zeros
- `audio\dsp\liquid_sprintf_bitstring` — print bitstring to char array
- `audio\dsp\liquid_unpack_array` — unpack symbols from binary array
- `audio\dsp\liquid_unpack_bytes` — unpack 8-bit symbols (full bytes) into one-bit symbols
- `audio\dsp\liquid_unpack_soft_bits` — unpack soft bits into symbol


<a id="family-dsp-crc"></a>
### CRC checks

- `audio\dsp\crc_append_key` — generate error-detection key and append to end of message
- `audio\dsp\crc_check_key` — check message with key appended to end of array
- `audio\dsp\crc_generate_key`
- `audio\dsp\crc_get_length` — get length of CRC (bytes)
- `audio\dsp\crc_sizeof_key` — get size of key (bytes)
- `audio\dsp\crc_validate_message` — validate message using error-detection key


<a id="family-dsp-fec"></a>
### Error correction

- `audio\dsp\fec_copy` — Copy object including all internal objects and state
- `audio\dsp\fec_create` — Create a fec object of a particular scheme
- `audio\dsp\fec_decode` — Decode a block of data using a fec scheme
- `audio\dsp\fec_decode_soft` — Decode a block of data using a fec scheme (soft decision)
- `audio\dsp\fec_destroy` — Destroy fec object, freeing all internal memory
- `audio\dsp\fec_encode` — Encode a block of data using a fec scheme
- `audio\dsp\fec_get_enc_msg_length`
- `audio\dsp\fec_get_rate` — Get the theoretical rate of a particular forward error- correction scheme (object-independent method)
- `audio\dsp\fec_print` — Print fec object internals to stdout
- `audio\dsp\fec_recreate` — Recreate fec object with new scheme, handling internal memory allocation and re-allocation appropriately
- `audio\dsp\hamming`


<a id="family-dsp-interleaver"></a>
### Interleaving

- `audio\dsp\interleaver_copy` — Copy object including all internal objects and state
- `audio\dsp\interleaver_create` — Create interleaver for a specified number of input bytes
- `audio\dsp\interleaver_decode` — Execute reverse interleaver (decoder)
- `audio\dsp\interleaver_decode_soft` — Execute reverse interleaver (decoder) on soft bits
- `audio\dsp\interleaver_destroy`
- `audio\dsp\interleaver_encode` — Execute forward interleaver (encoder)
- `audio\dsp\interleaver_encode_soft` — Execute forward interleaver (encoder) on soft bits
- `audio\dsp\interleaver_print` — Print interleaver object internals
- `audio\dsp\interleaver_set_depth` — Set depth (number of internal iterations)


<a id="family-dsp-scramble"></a>
### Scrambling

- `audio\dsp\scramble_data` — Data scrambler : whiten data sequence
- `audio\dsp\unscramble_data`
- `audio\dsp\unscramble_data_soft`


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
