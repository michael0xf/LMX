# Synchronization and channel estimation

Synchronization and channel estimation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Synchronization recovers symbol timing, frequency and phase from a received stream. Detectors locate a known sequence, equalizers compensate for a channel, and tracking objects update estimates as samples arrive.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-synchronization"></a>
## Synchronization and channel estimation

Recover timing and phase parameters and estimate or equalize the channel.


<a id="family-dsp-detector"></a>
### Sequence detection and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_s`, `_s_len` | Reference sequence to detect and its length. |
| `_x`, `_n`, `_buf_len` | Input signal and input-sample count. |
| `_threshold`, `_dphi_max` | Detection threshold and frequency-offset search bound in radians per sample. |
| `_dphi_hat`, `_tau_hat`, `_rxy`, `_g` | Estimated frequency/timing offset, correlation and amplitude. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_callback`, `_context` | Detection callback and user data. |

- [`audio\dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23190) — Create pre-demod synchronizer from external sequence
- [`audio\dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23205) — Destroy pre-demod synchronizer, freeing all internal memory
- [`audio\dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23217) — Correlate original sequence with internal input buffer
- [`audio\dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23231) — Print pre-demod synchronizer internal state
- [`audio\dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23243) — Push input sample into pre-demod synchronizer
- [`audio\dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23256) — Reset pre-demod synchronizer internal state
- [`audio\dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23458) — Correlate input signal against internal sequence
- [`audio\dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23472) — Create bsync object given an input correlation sequence
- [`audio\dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23485) — Create binary synchronizer from m-sequence
- [`audio\dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23498) — Destroy binary synchronizer object, freeing all internal memory
- [`audio\dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23510) — Print object internals to stdout
- [`audio\dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23522) — Correlate input signal against internal sequence
- [`audio\dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23536) — Create bsync object given an input correlation sequence
- [`audio\dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23549) — Create binary synchronizer from m-sequence
- [`audio\dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23562) — Destroy binary synchronizer object, freeing all internal memory
- [`audio\dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23574) — Print object internals to stdout
- [`audio\dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23586) — Correlate input signal against internal sequence
- [`audio\dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23600) — Create bsync object given an input correlation sequence
- [`audio\dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23613) — Create binary synchronizer from m-sequence
- [`audio\dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23626) — Destroy binary synchronizer object, freeing all internal memory
- [`audio\dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23638) — Print object internals to stdout
- [`audio\dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25216) — Run sample through pre-demod detector's correlator.
- [`audio\dsp\detector_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25232)
- [`audio\dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25247) — destroy pre-demod detector object
- [`audio\dsp\detector_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25259) — print pre-demod detector internal state
- [`audio\dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25271) — reset pre-demod detector internal state
- [`audio\dsp\presync_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44972) — Create pre-demod synchronizer from external sequence
- [`audio\dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44987) — Destroy pre-demod synchronizer, freeing all internal memory
- [`audio\dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44999) — Correlate original sequence with internal input buffer
- [`audio\dsp\presync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45013) — Print pre-demod synchronizer internal state
- [`audio\dsp\presync_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45025) — Push input sample into pre-demod synchronizer
- [`audio\dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45038) — Reset pre-demod synchronizer internal state
- [`audio\dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45050) — Copy object including all internal objects and state
- [`audio\dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45062) — Create detector with generic sequence
- [`audio\dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45110) — Create detector from sequence of symbols using internal linear interpolator
- [`audio\dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45127) — Destroy synchronizer object and free all internal memory
- [`audio\dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45139) — run detector, looking for sequence; return pointer to aligned, buffered samples
- [`audio\dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45152) — Get length of output buffer once detection occurs
- [`audio\dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45164) — Get carrier frequency offset estimate of detected frame
- [`audio\dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45176) — Get channel gain of detected frame
- [`audio\dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45188) — Get carrier phase offset estimate of detected frame
- [`audio\dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45200) — Get carrier offset search range
- [`audio\dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45212) — Get correlator output of detected frame
- [`audio\dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45224) — Get length of original sequence
- [`audio\dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45236) — Get pointer to original sequence
- [`audio\dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45248) — Get fractional timing offset estimate of detected frame
- [`audio\dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45260)
- [`audio\dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45272) — Print synchronizer object information to stdout
- [`audio\dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45284) — Reset synchronizer object's internal buffer
- [`audio\dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45296) — Set carrier offset search range; note that the larger this value is, the more clock cycles execute() will require.
- [`audio\dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45309) — Set carrier offset search range based on the FFT offset index
- [`audio\dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45322) — Set detection threshold (should be between 0 and 1, good starting point is 0.5)
- [`audio\dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45335) — Copy object recursively including all internal objects and state
- [`audio\dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45369) — create detector with generic sequence
- [`audio\dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45388) — Destroy synchronizer object and free all internal memory
- [`audio\dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45400) — execute block of samples
- [`audio\dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45414) — Get synchronizer frequency offset estimate after frame was detected
- [`audio\dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45426) — Get synchronizer channel gain after frame was detected
- [`audio\dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45438) — Get synchronizer phase offset estimate after frame was detected
- [`audio\dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45450) — Get carrier offset search range
- [`audio\dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45462) — Get synchronizer correlator output after frame was detected
- [`audio\dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45474) — Get length of original sequence
- [`audio\dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45486) — Get pointer to original sequence
- [`audio\dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45498) — Get synchronizer fractional timing offset after frame was detected
- [`audio\dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45510)
- [`audio\dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45522)
- [`audio\dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45534)
- [`audio\dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45546) — Print synchronizer object information to stdout
- [`audio\dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45558) — Reset synchronizer object's internal buffer
- [`audio\dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45570) — Set callback buffer size (the number of symbol provided to the callback whenever it is invoked).
- [`audio\dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45583) — Set user-defined callback method
- [`audio\dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45596) — Set user-defined context value
- [`audio\dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45609) — Set carrier offset search range
- [`audio\dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45622)


<a id="family-dsp-channel"></a>
### Channel models

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_frequency`, `_phase` | Carrier offset in radians per sample and initial phase in radians. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_sigma`, `_fd` | Fading parameters: standard deviation and normalized Doppler frequency. |
| `_std`, `_tau` | For a time-varying multipath channel: coefficient standard deviation and normalized coherence time (0 < `_tau` < 1). |

- [`audio\dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24118) — Include carrier offset impairment
- [`audio\dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24132) — Include multi-path channel impairment
- [`audio\dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24146) — Include slowly-varying shadowing impairment
- [`audio\dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24160) — Copy object including all internal objects and state
- [`audio\dsp\channel_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24172) — Create channel object with default parameters
- [`audio\dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24183) — Destroy channel object, freeing all internal memory
- [`audio\dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24195) — Apply channel impairments on single input sample
- [`audio\dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24209) — Apply channel impairments on block of samples
- [`audio\dsp\channel_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24224) — Print channel object internals to standard output
- [`audio\dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52475) — Copy object including all internal objects and state
- [`audio\dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52487) — Create time-varying multi-path channel emulator object, specifying the number of coefficients, the standard deviation of coefficients, and the coherence time.
- [`audio\dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52501) — Destroy channel object, freeing all internal memory
- [`audio\dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52513)
- [`audio\dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52526) — Apply channel impairments on a block of samples
- [`audio\dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52541) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52555) — Print channel object internals to standard output
- [`audio\dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52567) — Push sample into emulator
- [`audio\dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52580) — Reset channel object's state, clearing internal buffers


<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_w`, `_n` | Equalizer coefficients and their count; training updates the state’s coefficients. |
| `_x`, `_y`, `_d`, `_d_hat` | Input, filtered output, desired training symbol and estimated symbol. |
| `_k` | Samples per symbol when processing a training sequence. |
| `_mu`, `_lambda` | LMS learning step and RLS forgetting factor. |
| `_type`, `_k`, `_m`, `_beta`, `_dt`, `_mu` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |

- [`audio\dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26331) — Copy object including all internal objects and state
- [`audio\dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26343) — Copy internal coefficients to external buffer
- [`audio\dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26356) — Create LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26369) — Create LMS EQ initialized with low-pass filter
- [`audio\dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26382) — Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients.
- [`audio\dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26413) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26425) — Execute internal dot product and return result
- [`audio\dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26438) — Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.
- [`audio\dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26454) — Get equalizer learning rate
- [`audio\dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26466) — Get pointer to coefficients array
- [`audio\dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26478) — Get length of equalizer object (number of internal coefficients)
- [`audio\dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26490) — Get equalizer's internal coefficients
- [`audio\dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26503) — Print equalizer internal state
- [`audio\dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26515) — Push sample into equalizer internal buffer
- [`audio\dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26528) — Push block of samples into internal buffer of equalizer object
- [`audio\dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26542) — Recreate LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26556) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26568) — Set equalizer learning rate
- [`audio\dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26581) — Step through one cycle of equalizer training
- [`audio\dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26595) — Step through one cycle of equalizer training (blind)
- [`audio\dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26608) — Train equalizer object on group of samples
- [`audio\dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26624) — Copy object including all internal objects and state
- [`audio\dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26636) — Copy internal coefficients to external buffer
- [`audio\dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26649) — Create LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26662) — Create LMS EQ initialized with low-pass filter
- [`audio\dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26675) — Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients.
- [`audio\dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26706) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26718) — Execute internal dot product and return result
- [`audio\dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26731) — Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.
- [`audio\dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26747) — Get equalizer learning rate
- [`audio\dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26759) — Get pointer to coefficients array
- [`audio\dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26771) — Get length of equalizer object (number of internal coefficients)
- [`audio\dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26783) — Get equalizer's internal coefficients
- [`audio\dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26796) — Print equalizer internal state
- [`audio\dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26808) — Push sample into equalizer internal buffer
- [`audio\dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26821) — Push block of samples into internal buffer of equalizer object
- [`audio\dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26835) — Recreate LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26849) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26861) — Set equalizer learning rate
- [`audio\dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26874) — Step through one cycle of equalizer training
- [`audio\dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26888) — Step through one cycle of equalizer training (blind)
- [`audio\dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26901) — Train equalizer object on group of samples
- [`audio\dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26917) — Copy object including all internal objects and state
- [`audio\dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26929) — Create RLS EQ initialized with external coefficients
- [`audio\dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26942) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26954) — Execute internal dot product and return result
- [`audio\dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26967) — Get equalizer learning rate
- [`audio\dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26979) — Get equalizer's internal coefficients
- [`audio\dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26992) — Print equalizer internal state
- [`audio\dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27004) — Push sample into equalizer internal buffer
- [`audio\dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27017) — Re-create EQ initialized with external coefficients
- [`audio\dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27031) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27043) — Set equalizer learning rate
- [`audio\dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27056) — Step through one cycle of equalizer training
- [`audio\dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27070) — Train equalizer object on group of samples
- [`audio\dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27086) — Copy object including all internal objects and state
- [`audio\dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27098) — Create RLS EQ initialized with external coefficients
- [`audio\dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27111) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27123) — Execute internal dot product and return result
- [`audio\dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27136) — Get equalizer learning rate
- [`audio\dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27148) — Get equalizer's internal coefficients
- [`audio\dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27161) — Print equalizer internal state
- [`audio\dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27173) — Push sample into equalizer internal buffer
- [`audio\dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27186) — Re-create EQ initialized with external coefficients
- [`audio\dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27200) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27212) — Set equalizer learning rate
- [`audio\dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27225) — Step through one cycle of equalizer training
- [`audio\dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27239) — Train equalizer object on group of samples


<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and pilot spacing. |
| `_payload`, `_frame` | Payload symbols and pilot-bearing frame; the generator inserts pilots, the synchronizer recovers payload symbols. |

- [`audio\dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46008) — get number of pilots in frame
- [`audio\dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46021) — Copy object including all internal objects and state
- [`audio\dsp\qpilotgen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46033) — Create packet encoder object
- [`audio\dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46046) — Destroy object, freeing all internal memory
- [`audio\dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46058) — Insert pilot symbols on input sequence
- [`audio\dsp\qpilotgen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46084) — Print packet generator to stdout
- [`audio\dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46096) — Re-create packet encoder object
- [`audio\dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46110) — Reset packet generator to original state
- [`audio\dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46122) — Copy object including all internal objects and state
- [`audio\dsp\qpilotsync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46134)
- [`audio\dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46147) — Destroy object, freeing all internal memory
- [`audio\dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46159) — Recover frame symbols from received frame
- [`audio\dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46173) — Get estimate of carrier frequency offset [radians/sample]
- [`audio\dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46185) — get estimate of error vector magnitude [dB]
- [`audio\dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46209) — get estimate of signal gain (linear)
- [`audio\dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46221) — Get estimate of carrier phase offset [radians]
- [`audio\dsp\qpilotsync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46233) — Print packet generator to stdout
- [`audio\dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46245)
- [`audio\dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46259) — Reset packet synchronizer to original state


<a id="family-dsp-symsync"></a>
### Symbol timing

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_k`, `_k_out`, `_M` | Input/output samples per symbol and synchronization-bank phase count. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_nx`, `_y`, `_ny` | Input block of `_nx` samples, output buffer and destination for actual output count. |
| `_bt`, `_rate`, `_del` | Loop bandwidth, rate ratio and symbol-timing correction. |
| `_type`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |

- [`audio\dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51184) — Copy object including all internal objects and state
- [`audio\dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51196) — Create synchronizer object from external coefficients
- [`audio\dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51211) — Create symsync using Kaiser filter interpolator.
- [`audio\dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51226) — Create square-root Nyquist symbol synchronizer from prototype
- [`audio\dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51242) — Destroy symsync object, freeing all internal memory
- [`audio\dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51254) — Execute synchronizer on input data array
- [`audio\dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51270) — Get synchronizer internal delta step size
- [`audio\dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51282) — Get synchronizer internal resampling rate
- [`audio\dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51294)
- [`audio\dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51306) — Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.
- [`audio\dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51318) — Lock the symbol synchronizer's loop control
- [`audio\dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51330) — Print symsync object's parameters to stdout
- [`audio\dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51342) — Reset symsync internal state
- [`audio\dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51354) — Set synchronizer internal delta step size
- [`audio\dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51367)
- [`audio\dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51380) — Set synchronizer output rate (samples/symbol)
- [`audio\dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51393) — Set synchronizer internal resampling rate
- [`audio\dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51406) — Unlock the symbol synchronizer's loop control
- [`audio\dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51418) — Copy object including all internal objects and state
- [`audio\dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51430) — Create synchronizer object from external coefficients
- [`audio\dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51445) — Create symsync using Kaiser filter interpolator.
- [`audio\dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51460) — Create square-root Nyquist symbol synchronizer from prototype
- [`audio\dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51476) — Destroy symsync object, freeing all internal memory
- [`audio\dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51488) — Execute synchronizer on input data array
- [`audio\dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51504) — Get synchronizer internal delta step size
- [`audio\dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51516) — Get synchronizer internal resampling rate
- [`audio\dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51528)
- [`audio\dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51540) — Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.
- [`audio\dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51552) — Lock the symbol synchronizer's loop control
- [`audio\dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51564) — Print symsync object's parameters to stdout
- [`audio\dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51576) — Reset symsync internal state
- [`audio\dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51588) — Set synchronizer internal delta step size
- [`audio\dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51601)
- [`audio\dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51614) — Set synchronizer output rate (samples/symbol)
- [`audio\dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51627) — Set synchronizer internal resampling rate
- [`audio\dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51640) — Unlock the symbol synchronizer's loop control


<a id="family-dsp-symtrack"></a>
### Symbol tracking

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_ms` | Modulation scheme used for symbol tracking. |
| `_x`, `_nx`, `_y`, `_ny` | Input signal, length, output symbols and actual output count. |
| `_dphi`, `_phi`, `_bw` | Frequency/phase-error estimates and tracking-loop bandwidth. |

- [`audio\dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51652) — Adjust internal NCO by requested frequency
- [`audio\dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51665) — Adjust internal NCO by requested phase
- [`audio\dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51678) — Create symtrack object, specifying parameters for operation
- [`audio\dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51694) — Create symtrack object using default parameters.
- [`audio\dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51705) — Destroy symtrack object, freeing all internal memory
- [`audio\dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51717) — Execute synchronizer on single input sample
- [`audio\dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51732) — execute synchronizer on input data array
- [`audio\dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51748) — Get symtrack internal bandwidth
- [`audio\dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51760) — Get symtrack filter excess bandwidth factor
- [`audio\dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51772) — Get symtrack filter type
- [`audio\dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51784) — Get symtrack samples per symbol
- [`audio\dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51796) — Get symtrack filter semi-length [symbols]
- [`audio\dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51808) — Get symtrack modulation scheme
- [`audio\dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51820) — Print symtrack object's parameters
- [`audio\dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51832) — Reset symtrack internal state
- [`audio\dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51844) — Set symtrack internal bandwidth
- [`audio\dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51857) — Set symtrack equalization strategy to constant modulus (default)
- [`audio\dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51869) — Set symtrack equalization strategy to decision directed
- [`audio\dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51881)
- [`audio\dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51893) — Set symtrack modulation scheme
- [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51906) — Adjust internal NCO by requested frequency
- [`audio\dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51919) — Adjust internal NCO by requested phase
- [`audio\dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51932) — Create symtrack object, specifying parameters for operation
- [`audio\dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51948) — Create symtrack object using default parameters.
- [`audio\dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51959) — Destroy symtrack object, freeing all internal memory
- [`audio\dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51971) — Execute synchronizer on single input sample
- [`audio\dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51986) — execute synchronizer on input data array
- [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52002) — Get symtrack internal bandwidth
- [`audio\dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52014) — Get symtrack filter excess bandwidth factor
- [`audio\dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52026) — Get symtrack filter type
- [`audio\dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52038) — Get symtrack samples per symbol
- [`audio\dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52050) — Get symtrack filter semi-length [symbols]
- [`audio\dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52062) — Get symtrack modulation scheme
- [`audio\dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52074) — Print symtrack object's parameters
- [`audio\dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52086) — Reset symtrack internal state
- [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52098) — Set symtrack internal bandwidth
- [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52111) — Set symtrack equalization strategy to constant modulus (default)
- [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52123) — Set symtrack equalization strategy to decision directed
- [`audio\dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52135)
- [`audio\dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52147) — Set symtrack modulation scheme


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
