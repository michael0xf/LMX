# Signal processing

Signal processing — the liquid-dsp library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Streaming processing operates on a sequence of samples. A filter, synchronizer or generator retains state between calls; preparation, block processing, reset and release form its usual lifecycle.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_bs`, `_bs1`, `_bs2`, `_bs3`, `_ms` | Bit sequences and m-sequence generator; comparison operations read both sequences. |
| `_m`, `_g`, `_a` | Register bit width, generator polynomial and initial state. |
| `_x`, `_n`, `_window_size`, `_delay` | Input samples/count, correlation-window size and sample delay. |
| `_rxx` | Destination for the computed autocorrelation value. |
| `_i`, `_v`, `_bit`, `num_bits` | Bit index, value to write or number of bits generated per step. |

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46143) — Create auto-correlator object with a particular window length and delay
- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46144) — Destroy auto-correlator object, freeing internal memory
- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46145) — Compute single auto-correlation output
- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46146) — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L46147)
- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46148) — Print auto-correlator parameters to stdout
- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46149) — Push sample into auto-correlator object
- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46150) — Reset auto-correlator object's internals
- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L46151) — Write block of samples to auto-correlator object
- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46152) — Create auto-correlator object with a particular window length and delay
- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46153) — Destroy auto-correlator object, freeing internal memory
- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46154) — Compute single auto-correlation output
- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46155) — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L46156)
- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46157) — Print auto-correlator parameters to stdout
- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46158) — Push sample into auto-correlator object
- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46159) — Reset auto-correlator object's internals
- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L46160) — Write block of samples to auto-correlator object
- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L46187) — accumulate the 1's in a binary sequence
- [`audio\dsp\bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L46188) — compute the binary addition of two bit sequences
- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L46189)
- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L46190) — Correlate two binary sequences together
- [`audio\dsp\bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L46191) — Create a binary sequence of a specific length (number of bits)
- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L46192) — initialize two sequences to complementary codes. sequences must be of length at least 8 and a power of 2 (e.g. 8, 16, 32, 64,...)
- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46193) — Free memory in a binary sequence
- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46194) — Gen length of binary sequence object (number of bits)
- [`audio\dsp\bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L46195) — Gen bit value of binary sequence indexed a particular bit
- [`audio\dsp\bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L46196) — initialize sequence on external array
- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L46197) — Initialize a bsequence object on an msequence object
- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L46198) — compute the binary multiplication of two bit sequences
- [`audio\dsp\bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L46199) — Print sequence to the screen
- [`audio\dsp\bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L46200) — Push bit into to back of a binary sequence
- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L46201) — Clear binary sequence (set to 0's)
- [`audio\dsp\msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L47550) — Advance msequence on shift register, returning output bit
- [`audio\dsp\msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L47551) — Copy maximal-length sequence (m-sequence) object
- [`audio\dsp\msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L47552) — Create a maximal-length sequence (m-sequence) object with an internal shift register length of _m bits.
- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47553) — Creates a default maximal-length sequence
- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L47554) — create a maximal-length sequence (m-sequence) object from a generator polynomial
- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47555) — Destroy an msequence object, freeing all internal memory
- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L47556) — Generate pseudo-random symbol from shift register by advancing _bps bits and returning compacted symbol
- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L47557) — Measure the period of a generator polynomial
- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L47558) — Get the generator polynomial, g
- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L47559) — Get the length of the generator polynomial, g (m)
- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L47560) — Get the length of the sequence (n=2^m-1)
- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L47561) — Get the internal state of the sequence
- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L47562) — Measure the period the shift register (should be 2^m-1 with a proper generator polynomial)
- [`audio\dsp\msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L47563) — Prints the sequence's internal state to the screen
- [`audio\dsp\msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L47564) — Reset msequence shift register to original state, typically '1'
- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L47565) — Set the internal state of the sequence

<a id="purpose-windows"></a>
## Window functions

A window function gives a sample's weight within a finite block. Spectral analysis applies those weights to the samples of the selected window.

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_i`, `_wlen` | Window sample index and full window length in samples. |
| `_beta`, `_as`, `_t`, `_dt`, `_arg`, `_type` | Selected window parameters: shape, attenuation in dB or fractional offset; `_type` selects the window family. |
| `_v`, `_n` | For a `window` object, samples being appended and their count; reading returns the current contiguous window region. |

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L46165)
- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L46166)
- [`audio\dsp\flattop`](../../docs/core_catalog/bindings/audio.lm2#L46868)
- [`audio\dsp\hann`](../../docs/core_catalog/bindings/audio.lm2#L47023)
- [`audio\dsp\kaiser`](../../docs/core_catalog/bindings/audio.lm2#L47206)
- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L47207)
- [`audio\dsp\kbd`](../../docs/core_catalog/bindings/audio.lm2#L47208)
- [`audio\dsp\kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L47209)
- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L47223)
- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L47224) — 7th order Blackman-harris window
- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L47265)
- [`audio\dsp\liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L47278)
- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L47282)
- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L47283) — Kaiser-Bessel derived window (single sample)
- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L47284) — Kaiser-Bessel derived window (full window)
- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L47346)
- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L47347)
- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L47401) — generic window function given type
- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48419) — Copy object including all internal objects and state
- [`audio\dsp\windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L48420) — Create window buffer object of a fixed length.
- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L48421) — Print window object to stdout (with extra information)
- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48422) — Destroy window object, freeing all internally memory
- [`audio\dsp\windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L48423) — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- [`audio\dsp\windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L48424) — Print window object to stdout
- [`audio\dsp\windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L48425) — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- [`audio\dsp\windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L48426) — Read the contents of the window by returning a pointer to the aligned internal memory array.
- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L48427) — Recreate window buffer object with new length.
- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48428) — Reset window object (initialize to zeros)
- [`audio\dsp\windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L48429) — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.
- [`audio\dsp\windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48430) — Copy object including all internal objects and state
- [`audio\dsp\windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L48431) — Create window buffer object of a fixed length.
- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L48432) — Print window object to stdout (with extra information)
- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48433) — Destroy window object, freeing all internally memory
- [`audio\dsp\windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L48434) — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- [`audio\dsp\windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L48435) — Print window object to stdout
- [`audio\dsp\windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L48436) — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- [`audio\dsp\windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L48437) — Read the contents of the window by returning a pointer to the aligned internal memory array.
- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L48438) — Recreate window buffer object with new length.
- [`audio\dsp\windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48439) — Reset window object (initialize to zeros)
- [`audio\dsp\windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L48440) — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

<a id="purpose-quantization"></a>
## Quantization and sample conversion

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ctype`, `_num_bits` | Compander type and bits per quantized sample. |
| `_x`, `_s` | In `execute_adc`, `_x` is the input sample and `_s` the output code; `execute_dac` reverses their roles. |
| `_data`, `_audio`, `_audio_sample`, `_bit` | Data/audio sample or bit for the selected quantized-signal conversion. |

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L46320) — Create cvsd object for encoding/decoding audio signal
- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L46321) — Decode a single sample from input bit, returning the output sample value
- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L46322) — Decode eight samples at a time
- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46323) — Destroy cvsd object, freeing all internal memory
- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L46324) — Encode a single sample, returning a single bit for encoding
- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L46325) — Encode eight samples at a time
- [`audio\dsp\cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L46326) — Print cvsd object parameters to stdout
- [`audio\dsp\quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L47926) — inline quantizer: 'analog' signal in [-1, 1]
- [`audio\dsp\quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L47927)
- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L47928) — Create quantizer object given compander type, input range, and the number of bits to represent the output
- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47929) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L47930) — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L47931) — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L47932) — Print object properties to stdout, including compander type and number of bits per sample
- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L47933) — Create quantizer object given compander type, input range, and the number of bits to represent the output
- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47934) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L47935) — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L47936) — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L47937) — Print object properties to stdout, including compander type and number of bits per sample

<a id="purpose-utilities"></a>
## Options, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_str`, `_type`, `_impl` | Text name used to select an operation type or implementation. |
| `_size`, `_alignment`, `_p` | Allocation byte size, alignment and pointer being freed. |
| `_code`, `_file`, `_line`, `_format`, `varargs` | Diagnostic code, source location and message format/arguments. |

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L47213) — portable aligned memory allocation
- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L47214)
- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L47225)
- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/bindings/audio.lm2#L47235) — report error specifically for invalid object configuration
- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/bindings/audio.lm2#L47236)
- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L47237)
- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L47270) — check which instruction extensions are supported on this system
- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L47272)
- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L47273)
- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L47274)
- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L47275)
- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L47276)
- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L47285) — determine if all requested keywords are present in the existing keywords
- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L47290)
- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L47291)
- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L47322) — allocate memory and copy from original location
- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L47338) — Print string of bits to stdout
- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/bindings/audio.lm2#L47339) — Print compact list of existing and available CRC schemes
- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/bindings/audio.lm2#L47340) — Print compact list of existing and available FEC schemes
- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/bindings/audio.lm2#L47341) — Print compact list of existing and available modulation schemes
- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/bindings/audio.lm2#L47342) — Print compact list of existing and available windowing functions
- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L47355) — detect best runtime hardware acceleration mode
- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L47356) — check which instruction extensions are supported on this system
- [`audio\dsp\liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L47361)
- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L47362) — create and start timer
- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47363)
- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L47364)
- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L47365) — retrieve runtime in seconds since last tic
- [`audio\dsp\liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L47366)

<a id="example-capi_39a0f53f6dcd0327"></a>
### Example: `audio\dsp\liquid_libversion_number`

Read the pinned runtime version number encoded as major<<16 | minor<<8 | patch.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\dsp\liquid_dsp\prepared\liquid_libversion_number(request := activeRequest)
```

The example check expects: `67587`.

[LMX example](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L59)


[All operator groups](../operators.en.md)
