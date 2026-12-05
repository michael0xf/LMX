# Signal processing

Signal processing — the liquid-dsp library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_bs`, `_bs1`, `_bs2`, `_bs3`, `_ms` | Bit sequences and m-sequence generator; comparison operations read both sequences. |
| `_m`, `_g`, `_a` | Register bit width, generator polynomial and initial state. |
| `_x`, `_n`, `_window_size`, `_delay` | Input samples/count, correlation-window size and sample delay. |
| `_rxx` | Destination for the computed autocorrelation value. |
| `_i`, `_v`, `_bit`, `num_bits` | Bit index, value to write or number of bits generated per step. |

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22679) — Create auto-correlator object with a particular window length and delay
- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22692) — Destroy auto-correlator object, freeing internal memory
- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22704) — Compute single auto-correlation output
- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22717) — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22732)
- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22744) — Print auto-correlator parameters to stdout
- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22756) — Push sample into auto-correlator object
- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22769) — Reset auto-correlator object's internals
- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22781) — Write block of samples to auto-correlator object
- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22795) — Create auto-correlator object with a particular window length and delay
- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22808) — Destroy auto-correlator object, freeing internal memory
- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22820) — Compute single auto-correlation output
- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22833) — Compute auto-correlation on block of samples; the input and output arrays may have the same pointer
- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22848)
- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22860) — Print auto-correlator parameters to stdout
- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22872) — Push sample into auto-correlator object
- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22885) — Reset auto-correlator object's internals
- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22897) — Write block of samples to auto-correlator object
- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23268) — accumulate the 1's in a binary sequence
- [`audio\dsp\bsequence_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23280) — compute the binary addition of two bit sequences
- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23294)
- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23306) — Correlate two binary sequences together
- [`audio\dsp\bsequence_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23319) — Create a binary sequence of a specific length (number of bits)
- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23331) — initialize two sequences to complementary codes. sequences must be of length at least 8 and a power of 2 (e.g. 8, 16, 32, 64,...)
- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23344) — Free memory in a binary sequence
- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23356) — Gen length of binary sequence object (number of bits)
- [`audio\dsp\bsequence_index`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23368) — Gen bit value of binary sequence indexed a particular bit
- [`audio\dsp\bsequence_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23381) — initialize sequence on external array
- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23394) — Initialize a bsequence object on an msequence object
- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23407) — compute the binary multiplication of two bit sequences
- [`audio\dsp\bsequence_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23421) — Print sequence to the screen
- [`audio\dsp\bsequence_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23433) — Push bit into to back of a binary sequence
- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23446) — Clear binary sequence (set to 0's)
- [`audio\dsp\msequence_advance`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41483) — Advance msequence on shift register, returning output bit
- [`audio\dsp\msequence_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41495) — Copy maximal-length sequence (m-sequence) object
- [`audio\dsp\msequence_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41507) — Create a maximal-length sequence (m-sequence) object with an internal shift register length of _m bits.
- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41521) — Creates a default maximal-length sequence
- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41533) — create a maximal-length sequence (m-sequence) object from a generator polynomial
- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41545) — Destroy an msequence object, freeing all internal memory
- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41557) — Generate pseudo-random symbol from shift register by advancing _bps bits and returning compacted symbol
- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41570) — Measure the period of a generator polynomial
- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41582) — Get the generator polynomial, g
- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41594) — Get the length of the generator polynomial, g (m)
- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41606) — Get the length of the sequence (n=2^m-1)
- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41618) — Get the internal state of the sequence
- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41630) — Measure the period the shift register (should be 2^m-1 with a proper generator polynomial)
- [`audio\dsp\msequence_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41642) — Prints the sequence's internal state to the screen
- [`audio\dsp\msequence_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41654) — Reset msequence shift register to original state, typically '1'
- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41666) — Set the internal state of the sequence

<a id="purpose-windows"></a>
## Window functions

A window function gives a sample's weight within a finite block. Spectral analysis applies those weights to the samples of the selected window.

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_i`, `_wlen` | Window sample index and full window length in samples. |
| `_beta`, `_as`, `_t`, `_dt`, `_arg`, `_type` | Selected window parameters: shape, attenuation in dB or fractional offset; `_type` selects the window family. |
| `_v`, `_n` | For a `window` object, samples being appended and their count; reading returns the current contiguous window region. |

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22977)
- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22990)
- [`audio\dsp\flattop`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32194)
- [`audio\dsp\hann`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34163)
- [`audio\dsp\kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36643)
- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36658)
- [`audio\dsp\kbd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36670)
- [`audio\dsp\kbd_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36684)
- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36864)
- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36877) — 7th order Blackman-harris window
- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37467)
- [`audio\dsp\liquid_hann`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37634)
- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37694)
- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37708) — Kaiser-Bessel derived window (single sample)
- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37722) — Kaiser-Bessel derived window (full window)
- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38523)
- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38537)
- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39276) — generic window function given type
- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52816) — Copy object including all internal objects and state
- [`audio\dsp\windowcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52828) — Create window buffer object of a fixed length.
- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52840) — Print window object to stdout (with extra information)
- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52852) — Destroy window object, freeing all internally memory
- [`audio\dsp\windowcf_index`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52864) — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- [`audio\dsp\windowcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52878) — Print window object to stdout
- [`audio\dsp\windowcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52890) — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- [`audio\dsp\windowcf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52903) — Read the contents of the window by returning a pointer to the aligned internal memory array.
- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52916) — Recreate window buffer object with new length.
- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52929) — Reset window object (initialize to zeros)
- [`audio\dsp\windowcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52941) — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.
- [`audio\dsp\windowf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52955) — Copy object including all internal objects and state
- [`audio\dsp\windowf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52967) — Create window buffer object of a fixed length.
- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52979) — Print window object to stdout (with extra information)
- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52991) — Destroy window object, freeing all internally memory
- [`audio\dsp\windowf_index`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L53003) — Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v.
- [`audio\dsp\windowf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L53017) — Print window object to stdout
- [`audio\dsp\windowf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L53029) — Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end.
- [`audio\dsp\windowf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L53042) — Read the contents of the window by returning a pointer to the aligned internal memory array.
- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L53055) — Recreate window buffer object with new length.
- [`audio\dsp\windowf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L53068) — Reset window object (initialize to zeros)
- [`audio\dsp\windowf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L53080) — Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

<a id="purpose-quantization"></a>
## Quantization and sample conversion

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ctype`, `_num_bits` | Compander type and bits per quantized sample. |
| `_x`, `_s` | In `execute_adc`, `_x` is the input sample and `_s` the output code; `execute_dac` reverses their roles. |
| `_data`, `_audio`, `_audio_sample`, `_bit` | Data/audio sample or bit for the selected quantized-signal conversion. |

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24971) — Create cvsd object for encoding/decoding audio signal
- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24985) — Decode a single sample from input bit, returning the output sample value
- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24998) — Decode eight samples at a time
- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25012) — Destroy cvsd object, freeing all internal memory
- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25024) — Encode a single sample, returning a single bit for encoding
- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25037) — Encode eight samples at a time
- [`audio\dsp\cvsd_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25051) — Print cvsd object parameters to stdout
- [`audio\dsp\quantize_adc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46434) — inline quantizer: 'analog' signal in [-1, 1]
- [`audio\dsp\quantize_dac`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46447)
- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46460) — Create quantizer object given compander type, input range, and the number of bits to represent the output
- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46474) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46486) — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46500) — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46514) — Print object properties to stdout, including compander type and number of bits per sample
- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46526) — Create quantizer object given compander type, input range, and the number of bits to represent the output
- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46540) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46552) — Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits
- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46566) — Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample
- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46580) — Print object properties to stdout, including compander type and number of bits per sample

<a id="purpose-utilities"></a>
## Options, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_str`, `_type`, `_impl` | Text name used to select an operation type or implementation. |
| `_size`, `_alignment`, `_p` | Allocation byte size, alignment and pointer being freed. |
| `_code`, `_file`, `_line`, `_format`, `varargs` | Diagnostic code, source location and message format/arguments. |

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36737) — portable aligned memory allocation
- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36750)
- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36890)
- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37010) — report error specifically for invalid object configuration
- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37025)
- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37041)
- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37535) — check which instruction extensions are supported on this system
- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37561)
- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37573)
- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37585)
- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37597)
- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37609)
- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37736) — determine if all requested keywords are present in the existing keywords
- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37806)
- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37817)
- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38215) — allocate memory and copy from original location
- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38424) — Print string of bits to stdout
- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38437) — Print compact list of existing and available CRC schemes
- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38448) — Print compact list of existing and available FEC schemes
- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38459) — Print compact list of existing and available modulation schemes
- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38470) — Print compact list of existing and available windowing functions
- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38645) — detect best runtime hardware acceleration mode
- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38657) — check which instruction extensions are supported on this system
- [`audio\dsp\liquid_tic`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38723)
- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38734) — create and start timer
- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38746)
- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38758)
- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38770) — retrieve runtime in seconds since last tic
- [`audio\dsp\liquid_toc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38782)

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
