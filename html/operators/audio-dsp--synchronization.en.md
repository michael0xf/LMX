# Synchronization and channel estimation

Synchronization and channel estimation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Synchronization recovers symbol timing, frequency and phase from a received stream. Detectors locate a known sequence, equalizers compensate for a channel, and tracking objects update estimates as samples arrive.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4636) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12810) — Create pre-demod synchronizer from external sequence
- [`audio\dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15639) — Destroy pre-demod synchronizer, freeing all internal memory
- [`audio\dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9540) — Correlate original sequence with internal input buffer
- [`audio\dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15644) — Print pre-demod synchronizer internal state
- [`audio\dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19833) — Push input sample into pre-demod synchronizer
- [`audio\dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15649) — Reset pre-demod synchronizer internal state
- [`audio\dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L7330) — Correlate input signal against internal sequence
- [`audio\dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14137) — Create bsync object given an input correlation sequence
- [`audio\dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L20420) — Create binary synchronizer from m-sequence
- [`audio\dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15654) — Destroy binary synchronizer object, freeing all internal memory
- [`audio\dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15659) — Print object internals to stdout
- [`audio\dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L7335) — Correlate input signal against internal sequence
- [`audio\dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L13970) — Create bsync object given an input correlation sequence
- [`audio\dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L20425) — Create binary synchronizer from m-sequence
- [`audio\dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15664) — Destroy binary synchronizer object, freeing all internal memory
- [`audio\dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L15669) — Print object internals to stdout
- [`audio\dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L6778) — Correlate input signal against internal sequence
- [`audio\dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L13975) — Create bsync object given an input correlation sequence
- [`audio\dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L20430) — Create binary synchronizer from m-sequence
- [`audio\dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15674) — Destroy binary synchronizer object, freeing all internal memory
- [`audio\dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L15679) — Print object internals to stdout
- [`audio\dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L7583) — Run sample through pre-demod detector's correlator.
- [`audio\dsp\detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12782)
- [`audio\dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15944) — destroy pre-demod detector object
- [`audio\dsp\detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15949) — print pre-demod detector internal state
- [`audio\dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15954) — reset pre-demod detector internal state
- [`audio\dsp\presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12815) — Create pre-demod synchronizer from external sequence
- [`audio\dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18139) — Destroy pre-demod synchronizer, freeing all internal memory
- [`audio\dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9545) — Correlate original sequence with internal input buffer
- [`audio\dsp\presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18144) — Print pre-demod synchronizer internal state
- [`audio\dsp\presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19883) — Push input sample into pre-demod synchronizer
- [`audio\dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18149) — Reset pre-demod synchronizer internal state
- [`audio\dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18154) — Copy object including all internal objects and state
- [`audio\dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12676) — Create detector with generic sequence
- [`audio\dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L12849) — Create detector from sequence of symbols using internal linear interpolator
- [`audio\dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18159) — Destroy synchronizer object and free all internal memory
- [`audio\dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19888) — run detector, looking for sequence; return pointer to aligned, buffered samples
- [`audio\dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L18164) — Get length of output buffer once detection occurs
- [`audio\dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L18169) — Get carrier frequency offset estimate of detected frame
- [`audio\dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L18174) — Get channel gain of detected frame
- [`audio\dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L18179) — Get carrier phase offset estimate of detected frame
- [`audio\dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L18184) — Get carrier offset search range
- [`audio\dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L18189) — Get correlator output of detected frame
- [`audio\dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L18194) — Get length of original sequence
- [`audio\dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L18199) — Get pointer to original sequence
- [`audio\dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L18204) — Get fractional timing offset estimate of detected frame
- [`audio\dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L18209)
- [`audio\dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18214) — Print synchronizer object information to stdout
- [`audio\dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18219) — Reset synchronizer object's internal buffer
- [`audio\dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L5888) — Set carrier offset search range; note that the larger this value is, the more clock cycles execute() will require.
- [`audio\dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L7035) — Set carrier offset search range based on the FFT offset index
- [`audio\dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6426) — Set detection threshold (should be between 0 and 1, good starting point is 0.5)
- [`audio\dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18224) — Copy object recursively including all internal objects and state
- [`audio\dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L12833) — create detector with generic sequence
- [`audio\dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18229) — Destroy synchronizer object and free all internal memory
- [`audio\dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9801) — execute block of samples
- [`audio\dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L18234) — Get synchronizer frequency offset estimate after frame was detected
- [`audio\dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L18239) — Get synchronizer channel gain after frame was detected
- [`audio\dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L18244) — Get synchronizer phase offset estimate after frame was detected
- [`audio\dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L18249) — Get carrier offset search range
- [`audio\dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L18254) — Get synchronizer correlator output after frame was detected
- [`audio\dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L18259) — Get length of original sequence
- [`audio\dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L18264) — Get pointer to original sequence
- [`audio\dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L18269) — Get synchronizer fractional timing offset after frame was detected
- [`audio\dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L18274)
- [`audio\dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L18279)
- [`audio\dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L18284)
- [`audio\dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L18289) — Print synchronizer object information to stdout
- [`audio\dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18294) — Reset synchronizer object's internal buffer
- [`audio\dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L10112) — Set callback buffer size (the number of symbol provided to the callback whenever it is invoked).
- [`audio\dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7253) — Set user-defined callback method
- [`audio\dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L7779) — Set user-defined context value
- [`audio\dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L5893) — Set carrier offset search range
- [`audio\dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6431)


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

- [`audio\dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L6582) — Include carrier offset impairment
- [`audio\dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L9840) — Include multi-path channel impairment
- [`audio\dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L6623) — Include slowly-varying shadowing impairment
- [`audio\dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15784) — Copy object including all internal objects and state
- [`audio\dsp\channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14827) — Create channel object with default parameters
- [`audio\dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15789) — Destroy channel object, freeing all internal memory
- [`audio\dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7340) — Apply channel impairments on single input sample
- [`audio\dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9281) — Apply channel impairments on block of samples
- [`audio\dsp\channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15794) — Print channel object internals to standard output
- [`audio\dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19554) — Copy object including all internal objects and state
- [`audio\dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L13577) — Create time-varying multi-path channel emulator object, specifying the number of coefficients, the standard deviation of coefficients, and the coherence time.
- [`audio\dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19559) — Destroy channel object, freeing all internal memory
- [`audio\dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9249)
- [`audio\dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9366) — Apply channel impairments on a block of samples
- [`audio\dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L7455) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L19564) — Print channel object internals to standard output
- [`audio\dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19903) — Push sample into emulator
- [`audio\dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19569) — Reset channel object's state, clearing internal buffers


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

- [`audio\dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16119) — Copy object including all internal objects and state
- [`audio\dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L9126) — Copy internal coefficients to external buffer
- [`audio\dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12655) — Create LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L13472) — Create LMS EQ initialized with low-pass filter
- [`audio\dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5366) — Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients.
- [`audio\dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16124) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9184) — Execute internal dot product and return result
- [`audio\dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10556) — Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.
- [`audio\dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16129) — Get equalizer learning rate
- [`audio\dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16134) — Get pointer to coefficients array
- [`audio\dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16139) — Get length of equalizer object (number of internal coefficients)
- [`audio\dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L9131) — Get equalizer's internal coefficients
- [`audio\dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16144) — Print equalizer internal state
- [`audio\dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19838) — Push sample into equalizer internal buffer
- [`audio\dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L9921) — Push block of samples into internal buffer of equalizer object
- [`audio\dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L9852) — Recreate LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16149) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6105) — Set equalizer learning rate
- [`audio\dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L19671) — Step through one cycle of equalizer training
- [`audio\dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L19687) — Step through one cycle of equalizer training (blind)
- [`audio\dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L9463) — Train equalizer object on group of samples
- [`audio\dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16154) — Copy object including all internal objects and state
- [`audio\dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L8141) — Copy internal coefficients to external buffer
- [`audio\dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11285) — Create LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L13477) — Create LMS EQ initialized with low-pass filter
- [`audio\dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5371) — Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients.
- [`audio\dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16159) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8162) — Execute internal dot product and return result
- [`audio\dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10466) — Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.
- [`audio\dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16164) — Get equalizer learning rate
- [`audio\dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16169) — Get pointer to coefficients array
- [`audio\dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16174) — Get length of equalizer object (number of internal coefficients)
- [`audio\dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L8146) — Get equalizer's internal coefficients
- [`audio\dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16179) — Print equalizer internal state
- [`audio\dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6484) — Push sample into equalizer internal buffer
- [`audio\dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L8923) — Push block of samples into internal buffer of equalizer object
- [`audio\dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8844) — Recreate LMS EQ initialized with external coefficients
- [`audio\dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16184) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6110) — Set equalizer learning rate
- [`audio\dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L6565) — Step through one cycle of equalizer training
- [`audio\dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L5762) — Step through one cycle of equalizer training (blind)
- [`audio\dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L8370) — Train equalizer object on group of samples
- [`audio\dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16189) — Copy object including all internal objects and state
- [`audio\dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12660) — Create RLS EQ initialized with external coefficients
- [`audio\dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16194) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9189) — Execute internal dot product and return result
- [`audio\dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16199) — Get equalizer learning rate
- [`audio\dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L9136) — Get equalizer's internal coefficients
- [`audio\dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16204) — Print equalizer internal state
- [`audio\dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19843) — Push sample into equalizer internal buffer
- [`audio\dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L9857) — Re-create EQ initialized with external coefficients
- [`audio\dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16209) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6121) — Set equalizer learning rate
- [`audio\dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L19676) — Step through one cycle of equalizer training
- [`audio\dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L9468) — Train equalizer object on group of samples
- [`audio\dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16214) — Copy object including all internal objects and state
- [`audio\dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11290) — Create RLS EQ initialized with external coefficients
- [`audio\dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16219) — Destroy equalizer object, freeing all internal memory
- [`audio\dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8167) — Execute internal dot product and return result
- [`audio\dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L16224) — Get equalizer learning rate
- [`audio\dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L8151) — Get equalizer's internal coefficients
- [`audio\dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16229) — Print equalizer internal state
- [`audio\dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6489) — Push sample into equalizer internal buffer
- [`audio\dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8849) — Re-create EQ initialized with external coefficients
- [`audio\dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16234) — Reset equalizer object, clearing internal state
- [`audio\dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L6126) — Set equalizer learning rate
- [`audio\dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L6570) — Step through one cycle of equalizer training
- [`audio\dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L8375) — Train equalizer object on group of samples


<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and pilot spacing. |
| `_payload`, `_frame` | Payload symbols and pilot-bearing frame; the generator inserts pilots, the synchronizer recovers payload symbols. |

- [`audio\dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L20894) — get number of pilots in frame
- [`audio\dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L18359) — Copy object including all internal objects and state
- [`audio\dsp\qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L20899) — Create packet encoder object
- [`audio\dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18364) — Destroy object, freeing all internal memory
- [`audio\dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L9594) — Insert pilot symbols on input sequence
- [`audio\dsp\qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L18374) — Print packet generator to stdout
- [`audio\dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10737) — Re-create packet encoder object
- [`audio\dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L18379) — Reset packet generator to original state
- [`audio\dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L18384) — Copy object including all internal objects and state
- [`audio\dsp\qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L20904)
- [`audio\dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18389) — Destroy object, freeing all internal memory
- [`audio\dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9582) — Recover frame symbols from received frame
- [`audio\dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L18394) — Get estimate of carrier frequency offset [radians/sample]
- [`audio\dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L18399) — get estimate of error vector magnitude [dB]
- [`audio\dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L18409) — get estimate of signal gain (linear)
- [`audio\dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L18414) — Get estimate of carrier phase offset [radians]
- [`audio\dsp\qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L18419) — Print packet generator to stdout
- [`audio\dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10742)
- [`audio\dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L18424) — Reset packet synchronizer to original state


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

- [`audio\dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19289) — Copy object including all internal objects and state
- [`audio\dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14650) — Create synchronizer object from external coefficients
- [`audio\dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14535) — Create symsync using Kaiser filter interpolator.
- [`audio\dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5454) — Create square-root Nyquist symbol synchronizer from prototype
- [`audio\dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19294) — Destroy symsync object, freeing all internal memory
- [`audio\dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9401) — Execute synchronizer on input data array
- [`audio\dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L19299) — Get synchronizer internal delta step size
- [`audio\dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L19304) — Get synchronizer internal resampling rate
- [`audio\dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L19309)
- [`audio\dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L19314) — Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.
- [`audio\dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L19319) — Lock the symbol synchronizer's loop control
- [`audio\dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L19324) — Print symsync object's parameters to stdout
- [`audio\dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19329) — Reset symsync internal state
- [`audio\dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L5773) — Set synchronizer internal delta step size
- [`audio\dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L5704)
- [`audio\dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L10150) — Set synchronizer output rate (samples/symbol)
- [`audio\dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6230) — Set synchronizer internal resampling rate
- [`audio\dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L19334) — Unlock the symbol synchronizer's loop control
- [`audio\dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19339) — Copy object including all internal objects and state
- [`audio\dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14655) — Create synchronizer object from external coefficients
- [`audio\dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14540) — Create symsync using Kaiser filter interpolator.
- [`audio\dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L5459) — Create square-root Nyquist symbol synchronizer from prototype
- [`audio\dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19344) — Destroy symsync object, freeing all internal memory
- [`audio\dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8755) — Execute synchronizer on input data array
- [`audio\dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L19349) — Get synchronizer internal delta step size
- [`audio\dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L19354) — Get synchronizer internal resampling rate
- [`audio\dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L19359)
- [`audio\dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L19364) — Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.
- [`audio\dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L19369) — Lock the symbol synchronizer's loop control
- [`audio\dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L19374) — Print symsync object's parameters to stdout
- [`audio\dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19379) — Reset symsync internal state
- [`audio\dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L5778) — Set synchronizer internal delta step size
- [`audio\dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L5709)
- [`audio\dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L10155) — Set synchronizer output rate (samples/symbol)
- [`audio\dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6235) — Set synchronizer internal resampling rate
- [`audio\dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L19384) — Unlock the symbol synchronizer's loop control


<a id="family-dsp-symtrack"></a>
### Symbol tracking

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_ms` | Modulation scheme used for symbol tracking. |
| `_x`, `_nx`, `_y`, `_ny` | Input signal, length, output symbols and actual output count. |
| `_dphi`, `_phi`, `_bw` | Frequency/phase-error estimates and tracking-loop bandwidth. |

- [`audio\dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L5857) — Adjust internal NCO by requested frequency
- [`audio\dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L6163) — Adjust internal NCO by requested phase
- [`audio\dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L5415) — Create symtrack object, specifying parameters for operation
- [`audio\dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L14962) — Create symtrack object using default parameters.
- [`audio\dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19389) — Destroy symtrack object, freeing all internal memory
- [`audio\dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7312) — Execute synchronizer on single input sample
- [`audio\dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9406) — execute synchronizer on input data array
- [`audio\dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L19394) — Get symtrack internal bandwidth
- [`audio\dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L19399) — Get symtrack filter excess bandwidth factor
- [`audio\dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L19404) — Get symtrack filter type
- [`audio\dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L19409) — Get symtrack samples per symbol
- [`audio\dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L19414) — Get symtrack filter semi-length [symbols]
- [`audio\dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L19419) — Get symtrack modulation scheme
- [`audio\dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L19424) — Print symtrack object's parameters
- [`audio\dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19429) — Reset symtrack internal state
- [`audio\dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5730) — Set symtrack internal bandwidth
- [`audio\dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L19434) — Set symtrack equalization strategy to constant modulus (default)
- [`audio\dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L19439) — Set symtrack equalization strategy to decision directed
- [`audio\dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L19444)
- [`audio\dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L7056) — Set symtrack modulation scheme
- [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L5862) — Adjust internal NCO by requested frequency
- [`audio\dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L6168) — Adjust internal NCO by requested phase
- [`audio\dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L5420) — Create symtrack object, specifying parameters for operation
- [`audio\dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L14967) — Create symtrack object using default parameters.
- [`audio\dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19449) — Destroy symtrack object, freeing all internal memory
- [`audio\dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L6863) — Execute synchronizer on single input sample
- [`audio\dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8760) — execute synchronizer on input data array
- [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L19454) — Get symtrack internal bandwidth
- [`audio\dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L19459) — Get symtrack filter excess bandwidth factor
- [`audio\dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L19464) — Get symtrack filter type
- [`audio\dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L19469) — Get symtrack samples per symbol
- [`audio\dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L19474) — Get symtrack filter semi-length [symbols]
- [`audio\dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L19479) — Get symtrack modulation scheme
- [`audio\dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L19484) — Print symtrack object's parameters
- [`audio\dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19489) — Reset symtrack internal state
- [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5735) — Set symtrack internal bandwidth
- [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L19494) — Set symtrack equalization strategy to constant modulus (default)
- [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L19499) — Set symtrack equalization strategy to decision directed
- [`audio\dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L19504)
- [`audio\dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L7061) — Set symtrack modulation scheme


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
