# Synchronization and channel estimation

Synchronization and channel estimation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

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

- `audio\dsp\bpresync_cccf_create` — Create pre-demod synchronizer from external sequence
- `audio\dsp\bpresync_cccf_destroy` — Destroy pre-demod synchronizer, freeing all internal memory
- `audio\dsp\bpresync_cccf_execute` — Correlate original sequence with internal input buffer
- `audio\dsp\bpresync_cccf_print` — Print pre-demod synchronizer internal state
- `audio\dsp\bpresync_cccf_push` — Push input sample into pre-demod synchronizer
- `audio\dsp\bpresync_cccf_reset` — Reset pre-demod synchronizer internal state
- `audio\dsp\bsync_cccf_correlate` — Correlate input signal against internal sequence
- `audio\dsp\bsync_cccf_create` — Create bsync object given an input correlation sequence
- `audio\dsp\bsync_cccf_create_msequence` — Create binary synchronizer from m-sequence
- `audio\dsp\bsync_cccf_destroy` — Destroy binary synchronizer object, freeing all internal memory
- `audio\dsp\bsync_cccf_print` — Print object internals to stdout
- `audio\dsp\bsync_crcf_correlate` — Correlate input signal against internal sequence
- `audio\dsp\bsync_crcf_create` — Create bsync object given an input correlation sequence
- `audio\dsp\bsync_crcf_create_msequence` — Create binary synchronizer from m-sequence
- `audio\dsp\bsync_crcf_destroy` — Destroy binary synchronizer object, freeing all internal memory
- `audio\dsp\bsync_crcf_print` — Print object internals to stdout
- `audio\dsp\bsync_rrrf_correlate` — Correlate input signal against internal sequence
- `audio\dsp\bsync_rrrf_create` — Create bsync object given an input correlation sequence
- `audio\dsp\bsync_rrrf_create_msequence` — Create binary synchronizer from m-sequence
- `audio\dsp\bsync_rrrf_destroy` — Destroy binary synchronizer object, freeing all internal memory
- `audio\dsp\bsync_rrrf_print` — Print object internals to stdout
- `audio\dsp\detector_cccf_correlate` — Run sample through pre-demod detector's correlator.
- `audio\dsp\detector_cccf_create`
- `audio\dsp\detector_cccf_destroy` — destroy pre-demod detector object
- `audio\dsp\detector_cccf_print` — print pre-demod detector internal state
- `audio\dsp\detector_cccf_reset` — reset pre-demod detector internal state
- `audio\dsp\presync_cccf_create` — Create pre-demod synchronizer from external sequence
- `audio\dsp\presync_cccf_destroy` — Destroy pre-demod synchronizer, freeing all internal memory
- `audio\dsp\presync_cccf_execute` — Correlate original sequence with internal input buffer
- `audio\dsp\presync_cccf_print` — Print pre-demod synchronizer internal state
- `audio\dsp\presync_cccf_push` — Push input sample into pre-demod synchronizer
- `audio\dsp\presync_cccf_reset` — Reset pre-demod synchronizer internal state
- `audio\dsp\qdetector_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\qdetector_cccf_create` — Create detector with generic sequence
- `audio\dsp\qdetector_cccf_create_linear` — Create detector from sequence of symbols using internal linear interpolator
- `audio\dsp\qdetector_cccf_destroy` — Destroy synchronizer object and free all internal memory
- `audio\dsp\qdetector_cccf_execute` — run detector, looking for sequence; return pointer to aligned, buffered samples
- `audio\dsp\qdetector_cccf_get_buf_len` — Get length of output buffer once detection occurs
- `audio\dsp\qdetector_cccf_get_dphi` — Get carrier frequency offset estimate of detected frame
- `audio\dsp\qdetector_cccf_get_gamma` — Get channel gain of detected frame
- `audio\dsp\qdetector_cccf_get_phi` — Get carrier phase offset estimate of detected frame
- `audio\dsp\qdetector_cccf_get_range` — Get carrier offset search range
- `audio\dsp\qdetector_cccf_get_rxy` — Get correlator output of detected frame
- `audio\dsp\qdetector_cccf_get_seq_len` — Get length of original sequence
- `audio\dsp\qdetector_cccf_get_sequence` — Get pointer to original sequence
- `audio\dsp\qdetector_cccf_get_tau` — Get fractional timing offset estimate of detected frame
- `audio\dsp\qdetector_cccf_get_threshold`
- `audio\dsp\qdetector_cccf_print` — Print synchronizer object information to stdout
- `audio\dsp\qdetector_cccf_reset` — Reset synchronizer object's internal buffer
- `audio\dsp\qdetector_cccf_set_range` — Set carrier offset search range; note that the larger this value is, the more clock cycles execute() will require.
- `audio\dsp\qdetector_cccf_set_range_index` — Set carrier offset search range based on the FFT offset index
- `audio\dsp\qdetector_cccf_set_threshold` — Set detection threshold (should be between 0 and 1, good starting point is 0.5)
- `audio\dsp\qdsync_cccf_copy` — Copy object recursively including all internal objects and state
- `audio\dsp\qdsync_cccf_create_linear` — create detector with generic sequence
- `audio\dsp\qdsync_cccf_destroy` — Destroy synchronizer object and free all internal memory
- `audio\dsp\qdsync_cccf_execute` — execute block of samples
- `audio\dsp\qdsync_cccf_get_dphi` — Get synchronizer frequency offset estimate after frame was detected
- `audio\dsp\qdsync_cccf_get_gamma` — Get synchronizer channel gain after frame was detected
- `audio\dsp\qdsync_cccf_get_phi` — Get synchronizer phase offset estimate after frame was detected
- `audio\dsp\qdsync_cccf_get_range` — Get carrier offset search range
- `audio\dsp\qdsync_cccf_get_rxy` — Get synchronizer correlator output after frame was detected
- `audio\dsp\qdsync_cccf_get_seq_len` — Get length of original sequence
- `audio\dsp\qdsync_cccf_get_sequence` — Get pointer to original sequence
- `audio\dsp\qdsync_cccf_get_tau` — Get synchronizer fractional timing offset after frame was detected
- `audio\dsp\qdsync_cccf_get_threshold`
- `audio\dsp\qdsync_cccf_is_detected`
- `audio\dsp\qdsync_cccf_is_open`
- `audio\dsp\qdsync_cccf_print` — Print synchronizer object information to stdout
- `audio\dsp\qdsync_cccf_reset` — Reset synchronizer object's internal buffer
- `audio\dsp\qdsync_cccf_set_buf_len` — Set callback buffer size (the number of symbol provided to the callback whenever it is invoked).
- `audio\dsp\qdsync_cccf_set_callback` — Set user-defined callback method
- `audio\dsp\qdsync_cccf_set_context` — Set user-defined context value
- `audio\dsp\qdsync_cccf_set_range` — Set carrier offset search range
- `audio\dsp\qdsync_cccf_set_threshold`


<a id="family-dsp-channel"></a>
### Channel models

- `audio\dsp\channel_cccf_add_carrier_offset` — Include carrier offset impairment
- `audio\dsp\channel_cccf_add_multipath` — Include multi-path channel impairment
- `audio\dsp\channel_cccf_add_shadowing` — Include slowly-varying shadowing impairment
- `audio\dsp\channel_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\channel_cccf_create` — Create channel object with default parameters
- `audio\dsp\channel_cccf_destroy` — Destroy channel object, freeing all internal memory
- `audio\dsp\channel_cccf_execute` — Apply channel impairments on single input sample
- `audio\dsp\channel_cccf_execute_block` — Apply channel impairments on block of samples
- `audio\dsp\channel_cccf_print` — Print channel object internals to standard output
- `audio\dsp\tvmpch_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\tvmpch_cccf_create` — Create time-varying multi-path channel emulator object, specifying the number of coefficients, the standard deviation of coefficients, and the coherence time.
- `audio\dsp\tvmpch_cccf_destroy` — Destroy channel object, freeing all internal memory
- `audio\dsp\tvmpch_cccf_execute`
- `audio\dsp\tvmpch_cccf_execute_block` — Apply channel impairments on a block of samples
- `audio\dsp\tvmpch_cccf_execute_one` — Execute filter on one sample, equivalent to push() and execute()
- `audio\dsp\tvmpch_cccf_print` — Print channel object internals to standard output
- `audio\dsp\tvmpch_cccf_push` — Push sample into emulator
- `audio\dsp\tvmpch_cccf_reset` — Reset channel object's state, clearing internal buffers


<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

- `audio\dsp\eqlms_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\eqlms_cccf_copy_coefficients` — Copy internal coefficients to external buffer
- `audio\dsp\eqlms_cccf_create` — Create LMS EQ initialized with external coefficients
- `audio\dsp\eqlms_cccf_create_lowpass` — Create LMS EQ initialized with low-pass filter
- `audio\dsp\eqlms_cccf_create_rnyquist` — Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients.
- `audio\dsp\eqlms_cccf_destroy` — Destroy equalizer object, freeing all internal memory
- `audio\dsp\eqlms_cccf_execute` — Execute internal dot product and return result
- `audio\dsp\eqlms_cccf_execute_block` — Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.
- `audio\dsp\eqlms_cccf_get_bw` — Get equalizer learning rate
- `audio\dsp\eqlms_cccf_get_coefficients` — Get pointer to coefficients array
- `audio\dsp\eqlms_cccf_get_length` — Get length of equalizer object (number of internal coefficients)
- `audio\dsp\eqlms_cccf_get_weights` — Get equalizer's internal coefficients
- `audio\dsp\eqlms_cccf_print` — Print equalizer internal state
- `audio\dsp\eqlms_cccf_push` — Push sample into equalizer internal buffer
- `audio\dsp\eqlms_cccf_push_block` — Push block of samples into internal buffer of equalizer object
- `audio\dsp\eqlms_cccf_recreate` — Recreate LMS EQ initialized with external coefficients
- `audio\dsp\eqlms_cccf_reset` — Reset equalizer object, clearing internal state
- `audio\dsp\eqlms_cccf_set_bw` — Set equalizer learning rate
- `audio\dsp\eqlms_cccf_step` — Step through one cycle of equalizer training
- `audio\dsp\eqlms_cccf_step_blind` — Step through one cycle of equalizer training (blind)
- `audio\dsp\eqlms_cccf_train` — Train equalizer object on group of samples
- `audio\dsp\eqlms_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\eqlms_rrrf_copy_coefficients` — Copy internal coefficients to external buffer
- `audio\dsp\eqlms_rrrf_create` — Create LMS EQ initialized with external coefficients
- `audio\dsp\eqlms_rrrf_create_lowpass` — Create LMS EQ initialized with low-pass filter
- `audio\dsp\eqlms_rrrf_create_rnyquist` — Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients.
- `audio\dsp\eqlms_rrrf_destroy` — Destroy equalizer object, freeing all internal memory
- `audio\dsp\eqlms_rrrf_execute` — Execute internal dot product and return result
- `audio\dsp\eqlms_rrrf_execute_block` — Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.
- `audio\dsp\eqlms_rrrf_get_bw` — Get equalizer learning rate
- `audio\dsp\eqlms_rrrf_get_coefficients` — Get pointer to coefficients array
- `audio\dsp\eqlms_rrrf_get_length` — Get length of equalizer object (number of internal coefficients)
- `audio\dsp\eqlms_rrrf_get_weights` — Get equalizer's internal coefficients
- `audio\dsp\eqlms_rrrf_print` — Print equalizer internal state
- `audio\dsp\eqlms_rrrf_push` — Push sample into equalizer internal buffer
- `audio\dsp\eqlms_rrrf_push_block` — Push block of samples into internal buffer of equalizer object
- `audio\dsp\eqlms_rrrf_recreate` — Recreate LMS EQ initialized with external coefficients
- `audio\dsp\eqlms_rrrf_reset` — Reset equalizer object, clearing internal state
- `audio\dsp\eqlms_rrrf_set_bw` — Set equalizer learning rate
- `audio\dsp\eqlms_rrrf_step` — Step through one cycle of equalizer training
- `audio\dsp\eqlms_rrrf_step_blind` — Step through one cycle of equalizer training (blind)
- `audio\dsp\eqlms_rrrf_train` — Train equalizer object on group of samples
- `audio\dsp\eqrls_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\eqrls_cccf_create` — Create RLS EQ initialized with external coefficients
- `audio\dsp\eqrls_cccf_destroy` — Destroy equalizer object, freeing all internal memory
- `audio\dsp\eqrls_cccf_execute` — Execute internal dot product and return result
- `audio\dsp\eqrls_cccf_get_bw` — Get equalizer learning rate
- `audio\dsp\eqrls_cccf_get_weights` — Get equalizer's internal coefficients
- `audio\dsp\eqrls_cccf_print` — Print equalizer internal state
- `audio\dsp\eqrls_cccf_push` — Push sample into equalizer internal buffer
- `audio\dsp\eqrls_cccf_recreate` — Re-create EQ initialized with external coefficients
- `audio\dsp\eqrls_cccf_reset` — Reset equalizer object, clearing internal state
- `audio\dsp\eqrls_cccf_set_bw` — Set equalizer learning rate
- `audio\dsp\eqrls_cccf_step` — Step through one cycle of equalizer training
- `audio\dsp\eqrls_cccf_train` — Train equalizer object on group of samples
- `audio\dsp\eqrls_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\eqrls_rrrf_create` — Create RLS EQ initialized with external coefficients
- `audio\dsp\eqrls_rrrf_destroy` — Destroy equalizer object, freeing all internal memory
- `audio\dsp\eqrls_rrrf_execute` — Execute internal dot product and return result
- `audio\dsp\eqrls_rrrf_get_bw` — Get equalizer learning rate
- `audio\dsp\eqrls_rrrf_get_weights` — Get equalizer's internal coefficients
- `audio\dsp\eqrls_rrrf_print` — Print equalizer internal state
- `audio\dsp\eqrls_rrrf_push` — Push sample into equalizer internal buffer
- `audio\dsp\eqrls_rrrf_recreate` — Re-create EQ initialized with external coefficients
- `audio\dsp\eqrls_rrrf_reset` — Reset equalizer object, clearing internal state
- `audio\dsp\eqrls_rrrf_set_bw` — Set equalizer learning rate
- `audio\dsp\eqrls_rrrf_step` — Step through one cycle of equalizer training
- `audio\dsp\eqrls_rrrf_train` — Train equalizer object on group of samples


<a id="family-dsp-pilot"></a>
### Pilot symbols

- `audio\dsp\qpilot_num_pilots` — get number of pilots in frame
- `audio\dsp\qpilotgen_copy` — Copy object including all internal objects and state
- `audio\dsp\qpilotgen_create` — Create packet encoder object
- `audio\dsp\qpilotgen_destroy` — Destroy object, freeing all internal memory
- `audio\dsp\qpilotgen_execute` — Insert pilot symbols on input sequence
- `audio\dsp\qpilotgen_print` — Print packet generator to stdout
- `audio\dsp\qpilotgen_recreate` — Re-create packet encoder object
- `audio\dsp\qpilotgen_reset` — Reset packet generator to original state
- `audio\dsp\qpilotsync_copy` — Copy object including all internal objects and state
- `audio\dsp\qpilotsync_create`
- `audio\dsp\qpilotsync_destroy` — Destroy object, freeing all internal memory
- `audio\dsp\qpilotsync_execute` — Recover frame symbols from received frame
- `audio\dsp\qpilotsync_get_dphi` — Get estimate of carrier frequency offset [radians/sample]
- `audio\dsp\qpilotsync_get_evm` — get estimate of error vector magnitude [dB]
- `audio\dsp\qpilotsync_get_gain` — get estimate of signal gain (linear)
- `audio\dsp\qpilotsync_get_phi` — Get estimate of carrier phase offset [radians]
- `audio\dsp\qpilotsync_print` — Print packet generator to stdout
- `audio\dsp\qpilotsync_recreate`
- `audio\dsp\qpilotsync_reset` — Reset packet synchronizer to original state


<a id="family-dsp-symsync"></a>
### Symbol timing

- `audio\dsp\symsync_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\symsync_crcf_create` — Create synchronizer object from external coefficients
- `audio\dsp\symsync_crcf_create_kaiser` — Create symsync using Kaiser filter interpolator.
- `audio\dsp\symsync_crcf_create_rnyquist` — Create square-root Nyquist symbol synchronizer from prototype
- `audio\dsp\symsync_crcf_destroy` — Destroy symsync object, freeing all internal memory
- `audio\dsp\symsync_crcf_execute` — Execute synchronizer on input data array
- `audio\dsp\symsync_crcf_get_del` — Get synchronizer internal delta step size
- `audio\dsp\symsync_crcf_get_rate` — Get synchronizer internal resampling rate
- `audio\dsp\symsync_crcf_get_tau`
- `audio\dsp\symsync_crcf_is_locked` — Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.
- `audio\dsp\symsync_crcf_lock` — Lock the symbol synchronizer's loop control
- `audio\dsp\symsync_crcf_print` — Print symsync object's parameters to stdout
- `audio\dsp\symsync_crcf_reset` — Reset symsync internal state
- `audio\dsp\symsync_crcf_set_del` — Set synchronizer internal delta step size
- `audio\dsp\symsync_crcf_set_lf_bw`
- `audio\dsp\symsync_crcf_set_output_rate` — Set synchronizer output rate (samples/symbol)
- `audio\dsp\symsync_crcf_set_rate` — Set synchronizer internal resampling rate
- `audio\dsp\symsync_crcf_unlock` — Unlock the symbol synchronizer's loop control
- `audio\dsp\symsync_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\symsync_rrrf_create` — Create synchronizer object from external coefficients
- `audio\dsp\symsync_rrrf_create_kaiser` — Create symsync using Kaiser filter interpolator.
- `audio\dsp\symsync_rrrf_create_rnyquist` — Create square-root Nyquist symbol synchronizer from prototype
- `audio\dsp\symsync_rrrf_destroy` — Destroy symsync object, freeing all internal memory
- `audio\dsp\symsync_rrrf_execute` — Execute synchronizer on input data array
- `audio\dsp\symsync_rrrf_get_del` — Get synchronizer internal delta step size
- `audio\dsp\symsync_rrrf_get_rate` — Get synchronizer internal resampling rate
- `audio\dsp\symsync_rrrf_get_tau`
- `audio\dsp\symsync_rrrf_is_locked` — Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.
- `audio\dsp\symsync_rrrf_lock` — Lock the symbol synchronizer's loop control
- `audio\dsp\symsync_rrrf_print` — Print symsync object's parameters to stdout
- `audio\dsp\symsync_rrrf_reset` — Reset symsync internal state
- `audio\dsp\symsync_rrrf_set_del` — Set synchronizer internal delta step size
- `audio\dsp\symsync_rrrf_set_lf_bw`
- `audio\dsp\symsync_rrrf_set_output_rate` — Set synchronizer output rate (samples/symbol)
- `audio\dsp\symsync_rrrf_set_rate` — Set synchronizer internal resampling rate
- `audio\dsp\symsync_rrrf_unlock` — Unlock the symbol synchronizer's loop control


<a id="family-dsp-symtrack"></a>
### Symbol tracking

- `audio\dsp\symtrack_cccf_adjust_frequency` — Adjust internal NCO by requested frequency
- `audio\dsp\symtrack_cccf_adjust_phase` — Adjust internal NCO by requested phase
- `audio\dsp\symtrack_cccf_create` — Create symtrack object, specifying parameters for operation
- `audio\dsp\symtrack_cccf_create_default` — Create symtrack object using default parameters.
- `audio\dsp\symtrack_cccf_destroy` — Destroy symtrack object, freeing all internal memory
- `audio\dsp\symtrack_cccf_execute` — Execute synchronizer on single input sample
- `audio\dsp\symtrack_cccf_execute_block` — execute synchronizer on input data array
- `audio\dsp\symtrack_cccf_get_bandwidth` — Get symtrack internal bandwidth
- `audio\dsp\symtrack_cccf_get_beta` — Get symtrack filter excess bandwidth factor
- `audio\dsp\symtrack_cccf_get_ftype` — Get symtrack filter type
- `audio\dsp\symtrack_cccf_get_k` — Get symtrack samples per symbol
- `audio\dsp\symtrack_cccf_get_m` — Get symtrack filter semi-length [symbols]
- `audio\dsp\symtrack_cccf_get_modscheme` — Get symtrack modulation scheme
- `audio\dsp\symtrack_cccf_print` — Print symtrack object's parameters
- `audio\dsp\symtrack_cccf_reset` — Reset symtrack internal state
- `audio\dsp\symtrack_cccf_set_bandwidth` — Set symtrack internal bandwidth
- `audio\dsp\symtrack_cccf_set_eq_cm` — Set symtrack equalization strategy to constant modulus (default)
- `audio\dsp\symtrack_cccf_set_eq_dd` — Set symtrack equalization strategy to decision directed
- `audio\dsp\symtrack_cccf_set_eq_off`
- `audio\dsp\symtrack_cccf_set_modscheme` — Set symtrack modulation scheme
- `audio\dsp\symtrack_rrrf_adjust_frequency` — Adjust internal NCO by requested frequency
- `audio\dsp\symtrack_rrrf_adjust_phase` — Adjust internal NCO by requested phase
- `audio\dsp\symtrack_rrrf_create` — Create symtrack object, specifying parameters for operation
- `audio\dsp\symtrack_rrrf_create_default` — Create symtrack object using default parameters.
- `audio\dsp\symtrack_rrrf_destroy` — Destroy symtrack object, freeing all internal memory
- `audio\dsp\symtrack_rrrf_execute` — Execute synchronizer on single input sample
- `audio\dsp\symtrack_rrrf_execute_block` — execute synchronizer on input data array
- `audio\dsp\symtrack_rrrf_get_bandwidth` — Get symtrack internal bandwidth
- `audio\dsp\symtrack_rrrf_get_beta` — Get symtrack filter excess bandwidth factor
- `audio\dsp\symtrack_rrrf_get_ftype` — Get symtrack filter type
- `audio\dsp\symtrack_rrrf_get_k` — Get symtrack samples per symbol
- `audio\dsp\symtrack_rrrf_get_m` — Get symtrack filter semi-length [symbols]
- `audio\dsp\symtrack_rrrf_get_modscheme` — Get symtrack modulation scheme
- `audio\dsp\symtrack_rrrf_print` — Print symtrack object's parameters
- `audio\dsp\symtrack_rrrf_reset` — Reset symtrack internal state
- `audio\dsp\symtrack_rrrf_set_bandwidth` — Set symtrack internal bandwidth
- `audio\dsp\symtrack_rrrf_set_eq_cm` — Set symtrack equalization strategy to constant modulus (default)
- `audio\dsp\symtrack_rrrf_set_eq_dd` — Set symtrack equalization strategy to decision directed
- `audio\dsp\symtrack_rrrf_set_eq_off`
- `audio\dsp\symtrack_rrrf_set_modscheme` — Set symtrack modulation scheme


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
