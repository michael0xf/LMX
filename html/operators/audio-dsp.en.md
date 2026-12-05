# Signal processing

Signal processing — the liquid-dsp library.

[All operator groups](../operators.en.md)

Group: `audio\dsp`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Oscillators and signal generation](audio-dsp--oscillators.en.md) | 145 |
| [Gain and automatic gain control](audio-dsp--gain.en.md) | 81 |
| [Filters — 1](audio-dsp--filters-01.en.md) | 300 |
| [Filters — 2](audio-dsp--filters-02.en.md) | 220 |
| [Resampling](audio-dsp--resampling.en.md) | 217 |
| [Spectral transforms](audio-dsp--transforms.en.md) | 154 |
| [Vector and matrix calculations](audio-dsp--vector-math.en.md) | 262 |
| [Numeric and special functions](audio-dsp--numeric.en.md) | 51 |
| [Modulation and demodulation](audio-dsp--modulation.en.md) | 178 |
| [Frames and packet transmission](audio-dsp--framing.en.md) | 194 |
| [Coding and error detection](audio-dsp--coding.en.md) | 62 |
| [Synchronization and channel estimation](audio-dsp--synchronization.en.md) | 255 |
| [Buffers and delays](audio-dsp--buffers.en.md) | 82 |
| [Optimization and genetic algorithms](audio-dsp--optimization.en.md) | 52 |

## Contents

- [Sequences and correlation](#purpose-sequences)
- [Window functions](#purpose-windows)
- [Quantization and sample conversion](#purpose-quantization)
- [Options, memory and diagnostics](#purpose-utilities)

<a id="purpose-sequences"></a>
## Sequences and correlation

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L530) — Create auto-correlator object with a particular window length and delay
- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L531) — Destroy auto-correlator object, freeing internal memory
- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L532) — Compute single auto-correlation output
- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L533) — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L534)
- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L535) — Print auto-correlator parameters to stdout
- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L536) — Push sample into auto-correlator object
- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L537) — Reset auto-correlator object's internals
- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L538) — Write block of samples to auto-correlator object
- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L539) — Create auto-correlator object with a particular window length and delay
- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L540) — Destroy auto-correlator object, freeing internal memory
- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L541) — Compute single auto-correlation output
- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L542) — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L543)
- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L544) — Print auto-correlator parameters to stdout
- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L545) — Push sample into auto-correlator object
- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L546) — Reset auto-correlator object's internals
- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L547) — Write block of samples to auto-correlator object
- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L575) — accumulate the 1's in a binary sequence
- [`audio\dsp\bsequence_add`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L576) — compute the binary addition of two bit sequences
- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L577)
- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L578) — Correlate two binary sequences together
- [`audio\dsp\bsequence_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L579) — Create a binary sequence of a specific length (number of bits)
- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L580) — initialize two sequences to complementary codes. sequences must be of length at least 8 and a power of 2 (e.g. 8, 16, 32, 64,...)
- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L581) — Free memory in a binary sequence
- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L582) — Gen length of binary sequence object (number of bits)
- [`audio\dsp\bsequence_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L583) — Gen bit value of binary sequence indexed a particular bit
- [`audio\dsp\bsequence_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L584) — initialize sequence on external array
- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L585) — Initialize a bsequence object on an msequence object
- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L586) — compute the binary multiplication of two bit sequences
- [`audio\dsp\bsequence_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L587) — Print sequence to the screen
- [`audio\dsp\bsequence_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L588) — Push bit into to back of a binary sequence
- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L589) — Clear binary sequence (set to 0's)
- [`audio\dsp\msequence_advance`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1958) — Advance msequence on shift register, returning output bit
- [`audio\dsp\msequence_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1959) — Copy maximal-length sequence (m-sequence) object
- [`audio\dsp\msequence_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1960) — Create a maximal-length sequence (m-sequence) object with an internal shift register length of _m bits.
- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1961) — Creates a default maximal-length sequence
- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1962) — create a maximal-length sequence (m-sequence) object from a generator polynomial
- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1963) — Destroy an msequence object, freeing all internal memory
- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1964) — Generate pseudo-random symbol from shift register by advancing _bps bits and returning compacted symbol
- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1965) — Measure the period of a generator polynomial
- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1966) — Get the generator polynomial, g
- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1967) — Get the length of the generator polynomial, g (m)
- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1968) — Get the length of the sequence (n=2^m-1)
- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1969) — Get the internal state of the sequence
- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1970) — Measure the period the shift register (should be 2^m-1 with a proper generator polynomial)
- [`audio\dsp\msequence_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1971) — Prints the sequence's internal state to the screen
- [`audio\dsp\msequence_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1972) — Reset msequence shift register to original state, typically '1'
- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1973) — Set the internal state of the sequence

<a id="purpose-windows"></a>
## Window functions

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L552)
- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L553)
- [`audio\dsp\flattop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1257)
- [`audio\dsp\hann`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1416)
- [`audio\dsp\kaiser`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1599)
- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1600)
- [`audio\dsp\kbd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1601)
- [`audio\dsp\kbd_window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1602)
- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1616)
- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1617) — 7th order Blackman-harris window
- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1660)
- [`audio\dsp\liquid_hann`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1673)
- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1677)
- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1678) — Kaiser-Bessel derived window (single sample)
- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1679) — Kaiser-Bessel derived window (full window)
- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1749)
- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1750)
- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1805) — generic window function given type
- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2833) — Copy object including all internal objects and state
- [`audio\dsp\windowcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2834) — Create window buffer object of a fixed length.
- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2835) — Print window object to stdout (with extra information)
- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2836) — Destroy window object, freeing all internally memory
- [`audio\dsp\windowcf_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2837) — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- [`audio\dsp\windowcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2838) — Print window object to stdout
- [`audio\dsp\windowcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2839) — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- [`audio\dsp\windowcf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2840) — Read the contents of the window by returning a pointer to the aligned internal memory array.
- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2841) — Recreate window buffer object with new length.
- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2842) — Reset window object (initialize to zeros)
- [`audio\dsp\windowcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2843) — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.
- [`audio\dsp\windowf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2844) — Copy object including all internal objects and state
- [`audio\dsp\windowf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2845) — Create window buffer object of a fixed length.
- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2846) — Print window object to stdout (with extra information)
- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2847) — Destroy window object, freeing all internally memory
- [`audio\dsp\windowf_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2848) — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- [`audio\dsp\windowf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2849) — Print window object to stdout
- [`audio\dsp\windowf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2850) — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- [`audio\dsp\windowf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2851) — Read the contents of the window by returning a pointer to the aligned internal memory array.
- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2852) — Recreate window buffer object with new length.
- [`audio\dsp\windowf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2853) — Reset window object (initialize to zeros)
- [`audio\dsp\windowf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2854) — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

<a id="purpose-quantization"></a>
## Quantization and sample conversion

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L708) — Create cvsd object for encoding/decoding audio signal
- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L709) — Decode a single sample from input bit, returning the output sample value
- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L710) — Decode eight samples at a time
- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L711) — Destroy cvsd object, freeing all internal memory
- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L712) — Encode a single sample, returning a single bit for encoding
- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L713) — Encode eight samples at a time
- [`audio\dsp\cvsd_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L714) — Print cvsd object parameters to stdout
- [`audio\dsp\quantize_adc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2339) — inline quantizer: 'analog' signal in [-1, 1]
- [`audio\dsp\quantize_dac`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2340)
- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2341) — Create quantizer object given compander type, input range, and the number of bits to represent the output
- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2342) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2343) — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2344) — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2345) — Print object properties to stdout, including compander type and number of bits per sample
- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2346) — Create quantizer object given compander type, input range, and the number of bits to represent the output
- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2347) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2348) — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2349) — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2350) — Print object properties to stdout, including compander type and number of bits per sample

<a id="purpose-utilities"></a>
## Options, memory and diagnostics

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1606) — portable aligned memory allocation
- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1607)
- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1618)
- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1630) — report error specifically for invalid object configuration
- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1631)
- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1632)
- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1665) — check which instruction extensions are supported on this system
- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1667)
- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1668)
- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1669)
- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1670)
- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1671)
- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1680) — determine if all requested keywords are present in the existing keywords
- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1685)
- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1686)
- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1725) — allocate memory and copy from original location
- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1741) — Print string of bits to stdout
- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1742) — Print compact list of existing and available CRC schemes
- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1743) — Print compact list of existing and available FEC schemes
- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1744) — Print compact list of existing and available modulation schemes
- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1745) — Print compact list of existing and available windowing functions
- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1758) — detect best runtime hardware acceleration mode
- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1759) — check which instruction extensions are supported on this system
- [`audio\dsp\liquid_tic`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1764)
- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1765) — create and start timer
- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1766)
- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1767)
- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1768) — retrieve runtime in seconds since last tic
- [`audio\dsp\liquid_toc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1769)

<a id="example-capi_39a0f53f6dcd0327"></a>
### Example: `audio\dsp\liquid_libversion_number`

Read the pinned runtime version number encoded as major<<16 | minor<<8 | patch.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_acoustic_liquid_dsp\capi_39a0f53f6dcd0327(request := activeRequest)
```

The example check expects: `67587`.

[Example and result check](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx)

[All operator groups](../operators.en.md)
