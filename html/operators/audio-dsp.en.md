# Signal processing

Signal processing — the liquid-dsp library.

[All operator groups](../operators.en.md)

Group: `audio\dsp`.

Streaming processing operates on a sequence of samples. A filter, synchronizer or generator retains state between calls; preparation, block processing, reset and release form its usual lifecycle.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Oscillators and signal generation](audio-dsp--oscillators.en.md) | 145 |
| [Gain and automatic gain control](audio-dsp--gain.en.md) | 81 |
| [Filters — 1](audio-dsp--filters-01.en.md) | 300 |
| [Filters — 2](audio-dsp--filters-02.en.md) | 215 |
| [Resampling](audio-dsp--resampling.en.md) | 217 |
| [Spectral transforms](audio-dsp--transforms.en.md) | 154 |
| [Vector and matrix calculations](audio-dsp--vector-math.en.md) | 260 |
| [Numeric and special functions](audio-dsp--numeric.en.md) | 56 |
| [Modulation and demodulation](audio-dsp--modulation.en.md) | 178 |
| [Frames and packet transmission](audio-dsp--framing.en.md) | 194 |
| [Coding and error detection](audio-dsp--coding.en.md) | 62 |
| [Synchronization and channel estimation](audio-dsp--synchronization.en.md) | 255 |
| [Buffers and delays](audio-dsp--buffers.en.md) | 82 |
| [Optimization and genetic algorithms](audio-dsp--optimization.en.md) | 54 |

## Contents

- [Sequences and correlation](#purpose-sequences)
- [Window functions](#purpose-windows)
- [Quantization and sample conversion](#purpose-quantization)
- [Options, memory and diagnostics](#purpose-utilities)

<a id="purpose-sequences"></a>
## Sequences and correlation

Known sequences serve as test signals or reference patterns. Correlation measures similarity and relative displacement between sequences.

- `audio\dsp\autocorr_cccf_create` — Create auto-correlator object with a particular window length and delay
- `audio\dsp\autocorr_cccf_destroy` — Destroy auto-correlator object, freeing internal memory
- `audio\dsp\autocorr_cccf_execute` — Compute single auto-correlation output
- `audio\dsp\autocorr_cccf_execute_block` — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- `audio\dsp\autocorr_cccf_get_energy`
- `audio\dsp\autocorr_cccf_print` — Print auto-correlator parameters to stdout
- `audio\dsp\autocorr_cccf_push` — Push sample into auto-correlator object
- `audio\dsp\autocorr_cccf_reset` — Reset auto-correlator object's internals
- `audio\dsp\autocorr_cccf_write` — Write block of samples to auto-correlator object
- `audio\dsp\autocorr_rrrf_create` — Create auto-correlator object with a particular window length and delay
- `audio\dsp\autocorr_rrrf_destroy` — Destroy auto-correlator object, freeing internal memory
- `audio\dsp\autocorr_rrrf_execute` — Compute single auto-correlation output
- `audio\dsp\autocorr_rrrf_execute_block` — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- `audio\dsp\autocorr_rrrf_get_energy`
- `audio\dsp\autocorr_rrrf_print` — Print auto-correlator parameters to stdout
- `audio\dsp\autocorr_rrrf_push` — Push sample into auto-correlator object
- `audio\dsp\autocorr_rrrf_reset` — Reset auto-correlator object's internals
- `audio\dsp\autocorr_rrrf_write` — Write block of samples to auto-correlator object
- `audio\dsp\bsequence_accumulate` — accumulate the 1's in a binary sequence
- `audio\dsp\bsequence_add` — compute the binary addition of two bit sequences
- `audio\dsp\bsequence_circshift`
- `audio\dsp\bsequence_correlate` — Correlate two binary sequences together
- `audio\dsp\bsequence_create` — Create a binary sequence of a specific length (number of bits)
- `audio\dsp\bsequence_create_ccodes` — initialize two sequences to complementary codes. sequences must be of length at least 8 and a power of 2 (e.g. 8, 16, 32, 64,...)
- `audio\dsp\bsequence_destroy` — Free memory in a binary sequence
- `audio\dsp\bsequence_get_length` — Gen length of binary sequence object (number of bits)
- `audio\dsp\bsequence_index` — Gen bit value of binary sequence indexed a particular bit
- `audio\dsp\bsequence_init` — initialize sequence on external array
- `audio\dsp\bsequence_init_msequence` — Initialize a bsequence object on an msequence object
- `audio\dsp\bsequence_mul` — compute the binary multiplication of two bit sequences
- `audio\dsp\bsequence_print` — Print sequence to the screen
- `audio\dsp\bsequence_push` — Push bit into to back of a binary sequence
- `audio\dsp\bsequence_reset` — Clear binary sequence (set to 0's)
- `audio\dsp\msequence_advance` — Advance msequence on shift register, returning output bit
- `audio\dsp\msequence_copy` — Copy maximal-length sequence (m-sequence) object
- `audio\dsp\msequence_create` — Create a maximal-length sequence (m-sequence) object with an internal shift register length of _m bits.
- `audio\dsp\msequence_create_default` — Creates a default maximal-length sequence
- `audio\dsp\msequence_create_genpoly` — create a maximal-length sequence (m-sequence) object from a generator polynomial
- `audio\dsp\msequence_destroy` — Destroy an msequence object, freeing all internal memory
- `audio\dsp\msequence_generate_symbol` — Generate pseudo-random symbol from shift register by advancing _bps bits and returning compacted symbol
- `audio\dsp\msequence_genpoly_period` — Measure the period of a generator polynomial
- `audio\dsp\msequence_get_genpoly` — Get the generator polynomial, g
- `audio\dsp\msequence_get_genpoly_length` — Get the length of the generator polynomial, g (m)
- `audio\dsp\msequence_get_length` — Get the length of the sequence (n=2^m-1)
- `audio\dsp\msequence_get_state` — Get the internal state of the sequence
- `audio\dsp\msequence_measure_period` — Measure the period the shift register (should be 2^m-1 with a proper generator polynomial)
- `audio\dsp\msequence_print` — Prints the sequence's internal state to the screen
- `audio\dsp\msequence_reset` — Reset msequence shift register to original state, typically '1'
- `audio\dsp\msequence_set_state` — Set the internal state of the sequence

<a id="purpose-windows"></a>
## Window functions

A window function gives a sample's weight within a finite block. Spectral analysis applies those weights to the samples of the selected window.

- `audio\dsp\blackmanharris`
- `audio\dsp\blackmanharris7`
- `audio\dsp\flattop`
- `audio\dsp\hann`
- `audio\dsp\kaiser`
- `audio\dsp\kaiser_beta_As`
- `audio\dsp\kbd`
- `audio\dsp\kbd_window`
- `audio\dsp\liquid_blackmanharris`
- `audio\dsp\liquid_blackmanharris7` — 7th order Blackman-harris window
- `audio\dsp\liquid_flattop`
- `audio\dsp\liquid_hann`
- `audio\dsp\liquid_kaiser`
- `audio\dsp\liquid_kbd` — Kaiser-Bessel derived window (single sample)
- `audio\dsp\liquid_kbd_window` — Kaiser-Bessel derived window (full window)
- `audio\dsp\liquid_rcostaper_window`
- `audio\dsp\liquid_rcostaper_windowf`
- `audio\dsp\liquid_windowf` — generic window function given type
- `audio\dsp\windowcf_copy` — Copy object including all internal objects and state
- `audio\dsp\windowcf_create` — Create window buffer object of a fixed length.
- `audio\dsp\windowcf_debug_print` — Print window object to stdout (with extra information)
- `audio\dsp\windowcf_destroy` — Destroy window object, freeing all internally memory
- `audio\dsp\windowcf_index` — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- `audio\dsp\windowcf_print` — Print window object to stdout
- `audio\dsp\windowcf_push` — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- `audio\dsp\windowcf_read` — Read the contents of the window by returning a pointer to the aligned internal memory array.
- `audio\dsp\windowcf_recreate` — Recreate window buffer object with new length.
- `audio\dsp\windowcf_reset` — Reset window object (initialize to zeros)
- `audio\dsp\windowcf_write` — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.
- `audio\dsp\windowf_copy` — Copy object including all internal objects and state
- `audio\dsp\windowf_create` — Create window buffer object of a fixed length.
- `audio\dsp\windowf_debug_print` — Print window object to stdout (with extra information)
- `audio\dsp\windowf_destroy` — Destroy window object, freeing all internally memory
- `audio\dsp\windowf_index` — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- `audio\dsp\windowf_print` — Print window object to stdout
- `audio\dsp\windowf_push` — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- `audio\dsp\windowf_read` — Read the contents of the window by returning a pointer to the aligned internal memory array.
- `audio\dsp\windowf_recreate` — Recreate window buffer object with new length.
- `audio\dsp\windowf_reset` — Reset window object (initialize to zeros)
- `audio\dsp\windowf_write` — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

<a id="purpose-quantization"></a>
## Quantization and sample conversion

- `audio\dsp\cvsd_create` — Create cvsd object for encoding/decoding audio signal
- `audio\dsp\cvsd_decode` — Decode a single sample from input bit, returning the output sample value
- `audio\dsp\cvsd_decode8` — Decode eight samples at a time
- `audio\dsp\cvsd_destroy` — Destroy cvsd object, freeing all internal memory
- `audio\dsp\cvsd_encode` — Encode a single sample, returning a single bit for encoding
- `audio\dsp\cvsd_encode8` — Encode eight samples at a time
- `audio\dsp\cvsd_print` — Print cvsd object parameters to stdout
- `audio\dsp\quantize_adc` — inline quantizer: 'analog' signal in [-1, 1]
- `audio\dsp\quantize_dac`
- `audio\dsp\quantizercf_create` — Create quantizer object given compander type, input range, and the number of bits to represent the output
- `audio\dsp\quantizercf_destroy` — Destroy object, freeing all internally-allocated memory.
- `audio\dsp\quantizercf_execute_adc` — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- `audio\dsp\quantizercf_execute_dac` — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- `audio\dsp\quantizercf_print` — Print object properties to stdout, including compander type and number of bits per sample
- `audio\dsp\quantizerf_create` — Create quantizer object given compander type, input range, and the number of bits to represent the output
- `audio\dsp\quantizerf_destroy` — Destroy object, freeing all internally-allocated memory.
- `audio\dsp\quantizerf_execute_adc` — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- `audio\dsp\quantizerf_execute_dac` — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- `audio\dsp\quantizerf_print` — Print object properties to stdout, including compander type and number of bits per sample

<a id="purpose-utilities"></a>
## Options, memory and diagnostics

- `audio\dsp\liquid_aligned_alloc` — portable aligned memory allocation
- `audio\dsp\liquid_aligned_free`
- `audio\dsp\liquid_build_info_print`
- `audio\dsp\liquid_error_config_fl` — report error specifically for invalid object configuration
- `audio\dsp\liquid_error_fl`
- `audio\dsp\liquid_error_info`
- `audio\dsp\liquid_get_cpuinfo` — check which instruction extensions are supported on this system
- `audio\dsp\liquid_getopt_str2crc`
- `audio\dsp\liquid_getopt_str2fec`
- `audio\dsp\liquid_getopt_str2firfilt`
- `audio\dsp\liquid_getopt_str2mod`
- `audio\dsp\liquid_getopt_str2window`
- `audio\dsp\liquid_keywords_subset` — determine if all requested keywords are present in the existing keywords
- `audio\dsp\liquid_libversion`
- `audio\dsp\liquid_libversion_number`
- `audio\dsp\liquid_malloc_copy` — allocate memory and copy from original location
- `audio\dsp\liquid_print_bitstring` — Print string of bits to stdout
- `audio\dsp\liquid_print_crc_schemes` — Print compact list of existing and available CRC schemes
- `audio\dsp\liquid_print_fec_schemes` — Print compact list of existing and available FEC schemes
- `audio\dsp\liquid_print_modulation_schemes` — Print compact list of existing and available modulation schemes
- `audio\dsp\liquid_print_windows` — Print compact list of existing and available windowing functions
- `audio\dsp\liquid_runtime_detect` — detect best runtime hardware acceleration mode
- `audio\dsp\liquid_runtime_supported` — check which instruction extensions are supported on this system
- `audio\dsp\liquid_tic`
- `audio\dsp\liquid_timer_create` — create and start timer
- `audio\dsp\liquid_timer_destroy`
- `audio\dsp\liquid_timer_tic`
- `audio\dsp\liquid_timer_toc` — retrieve runtime in seconds since last tic
- `audio\dsp\liquid_toc`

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

[LMX example](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L58)


[All operator groups](../operators.en.md)
