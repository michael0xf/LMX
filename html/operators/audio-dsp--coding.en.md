# Coding and error detection

Coding and error detection — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-coding"></a>
## Coding and error detection

Encode bit sequences and detect or correct errors.

- [`audio\dsp\count_bit_errors`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L671) — counts the number of different bits between two symbols
- [`audio\dsp\count_bit_errors_array`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L672) — counts the number of different bits between two arrays of symbols
- [`audio\dsp\crc_append_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L702) — generate error-detection key and append to end of message
- [`audio\dsp\crc_check_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L703) — check message with key appended to end of array
- [`audio\dsp\crc_generate_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L704)
- [`audio\dsp\crc_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L705) — get length of CRC (bytes)
- [`audio\dsp\crc_sizeof_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L706) — get size of key (bytes)
- [`audio\dsp\crc_validate_message`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L707) — validate message using error-detection key
- [`audio\dsp\fec_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L920) — Copy object including all internal objects and state
- [`audio\dsp\fec_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L921) — Create a fec object of a particular scheme
- [`audio\dsp\fec_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L922) — Decode a block of data using a fec scheme
- [`audio\dsp\fec_decode_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L923) — Decode a block of data using a fec scheme (soft decision)
- [`audio\dsp\fec_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L924) — Destroy fec object, freeing all internal memory
- [`audio\dsp\fec_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L925) — Encode a block of data using a fec scheme
- [`audio\dsp\fec_get_enc_msg_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L926)
- [`audio\dsp\fec_get_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L927) — Get the theoretical rate of a particular forward error- correction scheme (object-independent method)
- [`audio\dsp\fec_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L928) — Print fec object internals to stdout
- [`audio\dsp\fec_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L929) — Recreate fec object with new scheme, handling internal memory allocation and re-allocation appropriately
- [`audio\dsp\gray_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1413) — Decode Gray code into the ordinary binary representation of an unsigned integer.
- [`audio\dsp\gray_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1414) — Convert an unsigned integer to Gray code, so that the codes for successive values differ by exactly one bit.
- [`audio\dsp\hamming`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1415)
- [`audio\dsp\interleaver_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1590) — Copy object including all internal objects and state
- [`audio\dsp\interleaver_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1591) — Create interleaver for a specified number of input bytes
- [`audio\dsp\interleaver_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1592) — Execute reverse interleaver (decoder)
- [`audio\dsp\interleaver_decode_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1593) — Execute reverse interleaver (decoder) on soft bits
- [`audio\dsp\interleaver_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1594)
- [`audio\dsp\interleaver_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1595) — Execute forward interleaver (encoder)
- [`audio\dsp\interleaver_encode_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1596) — Execute forward interleaver (encoder) on soft bits
- [`audio\dsp\interleaver_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1597) — Print interleaver object internals
- [`audio\dsp\interleaver_set_depth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1598) — Set depth (number of internal iterations)
- [`audio\dsp\liquid_count_leading_zeros`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1621) — Count leading zeros in an integer
- [`audio\dsp\liquid_count_ones`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1622) — Count the number of ones in an integer (native length)
- [`audio\dsp\liquid_count_ones_mod2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1623) — Count number of ones in an integer (native length), modulo 2
- [`audio\dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1624) — Count the number of ones in a 16-bit integer, modulo 2
- [`audio\dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1625) — Count the number of ones in a 32-bit integer, modulo 2
- [`audio\dsp\liquid_count_ones_uint16`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1626) — Count the number of ones in a 16-bit integer
- [`audio\dsp\liquid_count_ones_uint32`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1627) — Count the number of ones in a 32-bit integer
- [`audio\dsp\liquid_hamming`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1672)
- [`audio\dsp\liquid_lbcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1681) — circular shift array to the left _b bits
- [`audio\dsp\liquid_lbshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1682) — shift array to the left _b bits, filling in zeros
- [`audio\dsp\liquid_lcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1683) — circular shift array to the left _b bytes
- [`audio\dsp\liquid_lshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1724) — shift array to the left _b bytes, filling in zeros
- [`audio\dsp\liquid_msb_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1732)
- [`audio\dsp\liquid_pack_array`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1736) — pack binary array with symbol(s)
- [`audio\dsp\liquid_pack_bytes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1737) — pack one-bit symbols into bytes (8-bit symbols)
- [`audio\dsp\liquid_pack_soft_bits`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1738) — pack soft bits into symbol
- [`audio\dsp\liquid_rbcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1746) — circular shift array to the right _b bits
- [`audio\dsp\liquid_rbshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1747) — shift array to the right _b bits, filling in zeros
- [`audio\dsp\liquid_rcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1748) — circular shift array to the right _b bytes
- [`audio\dsp\liquid_repack_bytes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1751) — repack bytes with arbitrary symbol sizes
- [`audio\dsp\liquid_reverse_byte`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1752) — reverse byte, word, etc.
- [`audio\dsp\liquid_reverse_uint16`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1753)
- [`audio\dsp\liquid_reverse_uint24`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1754)
- [`audio\dsp\liquid_reverse_uint32`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1755)
- [`audio\dsp\liquid_rshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1757) — shift array to the right _b bytes, filling in zeros
- [`audio\dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1761) — print bitstring to char array
- [`audio\dsp\liquid_unpack_array`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1773) — unpack symbols from binary array
- [`audio\dsp\liquid_unpack_bytes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1774) — unpack 8-bit symbols (full bytes) into one-bit symbols
- [`audio\dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1775) — unpack soft bits into symbol
- [`audio\dsp\scramble_data`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2528) — Data scrambler : whiten data sequence
- [`audio\dsp\unscramble_data`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2814)
- [`audio\dsp\unscramble_data_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2815)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
