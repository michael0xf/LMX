# Resampling

Resampling — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

Resampling changes sample rate. Interpolation increases the sample count, decimation decreases it, and a rational resampler uses a ratio of two integers. For arbitrary ratios, use the actual number of output samples produced.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-resampling"></a>
## Resampling

Change sample rate through interpolation and decimation.


<a id="family-dsp-dds"></a>
### DDS synthesis and frequency translation

- `audio\dsp\dds_cccf_decim_execute` — Run DDS object as decimator
- `audio\dsp\dds_cccf_get_delay_decim` — Get delay (samples) when running as decimator
- `audio\dsp\dds_cccf_get_delay_interp` — Get delay (samples) when running as interpolator
- `audio\dsp\dds_cccf_interp_execute` — Run DDS object as interpolator


<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

- `audio\dsp\eqlms_cccf_decim_execute` — Execute equalizer as decimator
- `audio\dsp\eqlms_rrrf_decim_execute` — Execute equalizer as decimator


<a id="family-dsp-msresamp"></a>
### Multistage rate changes

- `audio\dsp\msresamp2_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\msresamp2_cccf_create` — Create multi-stage half-band resampler as either decimator or interpolator.
- `audio\dsp\msresamp2_cccf_destroy` — Destroy multi-stage half-band resampler, freeing all internal memory
- `audio\dsp\msresamp2_cccf_execute` — Execute multi-stage resampler, M = 2^num_stages
- `audio\dsp\msresamp2_cccf_get_delay` — Get group delay (number of output samples)
- `audio\dsp\msresamp2_cccf_get_num_stages` — Get number of half-band resampling stages in object
- `audio\dsp\msresamp2_cccf_get_rate` — Get multi-stage half-band resampling rate
- `audio\dsp\msresamp2_cccf_get_type` — Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)
- `audio\dsp\msresamp2_cccf_print` — Print msresamp object internals to stdout
- `audio\dsp\msresamp2_cccf_reset` — Reset msresamp object internal state
- `audio\dsp\msresamp2_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\msresamp2_crcf_create` — Create multi-stage half-band resampler as either decimator or interpolator.
- `audio\dsp\msresamp2_crcf_destroy` — Destroy multi-stage half-band resampler, freeing all internal memory
- `audio\dsp\msresamp2_crcf_execute` — Execute multi-stage resampler, M = 2^num_stages
- `audio\dsp\msresamp2_crcf_get_delay` — Get group delay (number of output samples)
- `audio\dsp\msresamp2_crcf_get_num_stages` — Get number of half-band resampling stages in object
- `audio\dsp\msresamp2_crcf_get_rate` — Get multi-stage half-band resampling rate
- `audio\dsp\msresamp2_crcf_get_type` — Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)
- `audio\dsp\msresamp2_crcf_print` — Print msresamp object internals to stdout
- `audio\dsp\msresamp2_crcf_reset` — Reset msresamp object internal state
- `audio\dsp\msresamp2_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\msresamp2_rrrf_create` — Create multi-stage half-band resampler as either decimator or interpolator.
- `audio\dsp\msresamp2_rrrf_destroy` — Destroy multi-stage half-band resampler, freeing all internal memory
- `audio\dsp\msresamp2_rrrf_execute` — Execute multi-stage resampler, M = 2^num_stages
- `audio\dsp\msresamp2_rrrf_get_delay` — Get group delay (number of output samples)
- `audio\dsp\msresamp2_rrrf_get_num_stages` — Get number of half-band resampling stages in object
- `audio\dsp\msresamp2_rrrf_get_rate` — Get multi-stage half-band resampling rate
- `audio\dsp\msresamp2_rrrf_get_type` — Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)
- `audio\dsp\msresamp2_rrrf_print` — Print msresamp object internals to stdout
- `audio\dsp\msresamp2_rrrf_reset` — Reset msresamp object internal state
- `audio\dsp\msresamp_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\msresamp_cccf_create` — Create multi-stage arbitrary resampler
- `audio\dsp\msresamp_cccf_destroy` — Destroy multi-stage arbitrary resampler
- `audio\dsp\msresamp_cccf_execute` — Execute multi-stage resampler on one or more input samples.
- `audio\dsp\msresamp_cccf_get_delay` — Get filter delay (output samples)
- `audio\dsp\msresamp_cccf_get_num_output` — Get the number of output samples given current state and input buffer size.
- `audio\dsp\msresamp_cccf_get_rate` — get overall resampling rate
- `audio\dsp\msresamp_cccf_print` — Print msresamp object internals to stdout
- `audio\dsp\msresamp_cccf_reset` — Reset msresamp object internal state
- `audio\dsp\msresamp_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\msresamp_crcf_create` — Create multi-stage arbitrary resampler
- `audio\dsp\msresamp_crcf_destroy` — Destroy multi-stage arbitrary resampler
- `audio\dsp\msresamp_crcf_execute` — Execute multi-stage resampler on one or more input samples.
- `audio\dsp\msresamp_crcf_get_delay` — Get filter delay (output samples)
- `audio\dsp\msresamp_crcf_get_num_output` — Get the number of output samples given current state and input buffer size.
- `audio\dsp\msresamp_crcf_get_rate` — get overall resampling rate
- `audio\dsp\msresamp_crcf_print` — Print msresamp object internals to stdout
- `audio\dsp\msresamp_crcf_reset` — Reset msresamp object internal state
- `audio\dsp\msresamp_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\msresamp_rrrf_create` — Create multi-stage arbitrary resampler
- `audio\dsp\msresamp_rrrf_destroy` — Destroy multi-stage arbitrary resampler
- `audio\dsp\msresamp_rrrf_execute` — Execute multi-stage resampler on one or more input samples.
- `audio\dsp\msresamp_rrrf_get_delay` — Get filter delay (output samples)
- `audio\dsp\msresamp_rrrf_get_num_output` — Get the number of output samples given current state and input buffer size.
- `audio\dsp\msresamp_rrrf_get_rate` — get overall resampling rate
- `audio\dsp\msresamp_rrrf_print` — Print msresamp object internals to stdout
- `audio\dsp\msresamp_rrrf_reset` — Reset msresamp object internal state


<a id="family-dsp-polynomial"></a>
### Polynomials

- `audio\dsp\poly_interp_lagrange` — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.
- `audio\dsp\polyc_interp_lagrange` — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.
- `audio\dsp\polycf_interp_lagrange` — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.
- `audio\dsp\polyf_interp_lagrange` — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.


<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

- `audio\dsp\resamp2_cccf_analyzer_execute` — Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples.
- `audio\dsp\resamp2_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\resamp2_cccf_create` — Create half-band resampler from design prototype.
- `audio\dsp\resamp2_cccf_decim_execute` — Execute resampler as half-band decimator on a pair of sequential time-domain input samples.
- `audio\dsp\resamp2_cccf_destroy` — Destroy resampler, freeing all internally-allocated memory
- `audio\dsp\resamp2_cccf_get_delay` — Get resampler filter delay (semi-length m)
- `audio\dsp\resamp2_cccf_get_scale`
- `audio\dsp\resamp2_cccf_interp_execute` — Execute resampler as half-band interpolator on a single input sample
- `audio\dsp\resamp2_cccf_print` — print resampler object's internals to stdout
- `audio\dsp\resamp2_cccf_recreate` — Re-create half-band resampler with new properties
- `audio\dsp\resamp2_cccf_reset`
- `audio\dsp\resamp2_cccf_set_scale`
- `audio\dsp\resamp2_cccf_synthesizer_execute` — Execute resampler as half-band synthesis filterbank on a pair of input samples.
- `audio\dsp\resamp2_crcf_analyzer_execute` — Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples.
- `audio\dsp\resamp2_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\resamp2_crcf_create` — Create half-band resampler from design prototype.
- `audio\dsp\resamp2_crcf_decim_execute` — Execute resampler as half-band decimator on a pair of sequential time-domain input samples.
- `audio\dsp\resamp2_crcf_destroy` — Destroy resampler, freeing all internally-allocated memory
- `audio\dsp\resamp2_crcf_get_delay` — Get resampler filter delay (semi-length m)
- `audio\dsp\resamp2_crcf_get_scale`
- `audio\dsp\resamp2_crcf_interp_execute` — Execute resampler as half-band interpolator on a single input sample
- `audio\dsp\resamp2_crcf_print` — print resampler object's internals to stdout
- `audio\dsp\resamp2_crcf_recreate` — Re-create half-band resampler with new properties
- `audio\dsp\resamp2_crcf_reset`
- `audio\dsp\resamp2_crcf_set_scale`
- `audio\dsp\resamp2_crcf_synthesizer_execute` — Execute resampler as half-band synthesis filterbank on a pair of input samples.
- `audio\dsp\resamp2_rrrf_analyzer_execute` — Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples.
- `audio\dsp\resamp2_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\resamp2_rrrf_create` — Create half-band resampler from design prototype.
- `audio\dsp\resamp2_rrrf_decim_execute` — Execute resampler as half-band decimator on a pair of sequential time-domain input samples.
- `audio\dsp\resamp2_rrrf_destroy` — Destroy resampler, freeing all internally-allocated memory
- `audio\dsp\resamp2_rrrf_get_delay` — Get resampler filter delay (semi-length m)
- `audio\dsp\resamp2_rrrf_get_scale`
- `audio\dsp\resamp2_rrrf_interp_execute` — Execute resampler as half-band interpolator on a single input sample
- `audio\dsp\resamp2_rrrf_print` — print resampler object's internals to stdout
- `audio\dsp\resamp2_rrrf_recreate` — Re-create half-band resampler with new properties
- `audio\dsp\resamp2_rrrf_reset`
- `audio\dsp\resamp2_rrrf_set_scale`
- `audio\dsp\resamp2_rrrf_synthesizer_execute` — Execute resampler as half-band synthesis filterbank on a pair of input samples.


<a id="family-dsp-resamp"></a>
### Arbitrary rate ratios

- `audio\dsp\resamp_cccf_adjust_rate` — adjust rate of arbitrary resampler
- `audio\dsp\resamp_cccf_adjust_timing_phase` — Adjust resampling timing phase
- `audio\dsp\resamp_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\resamp_cccf_create` — Create arbitrary resampler object from filter prototype
- `audio\dsp\resamp_cccf_create_default` — Create arbitrary resampler object with a specified input resampling rate and default parameters.
- `audio\dsp\resamp_cccf_destroy` — Destroy arbitrary resampler object, freeing all internal memory
- `audio\dsp\resamp_cccf_execute` — Execute arbitrary resampler on a single input sample and store the resulting samples in the output array.
- `audio\dsp\resamp_cccf_execute_block` — Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array.
- `audio\dsp\resamp_cccf_get_delay` — Get resampler delay (filter semi-length \(m\))
- `audio\dsp\resamp_cccf_get_num_output` — Get the number of output samples given current state and input buffer size.
- `audio\dsp\resamp_cccf_get_rate` — Get rate of arbitrary resampler
- `audio\dsp\resamp_cccf_get_scale` — Get output scaling for resampler
- `audio\dsp\resamp_cccf_print` — Print resamp object internals to stdout
- `audio\dsp\resamp_cccf_reset` — Reset resamp object internals
- `audio\dsp\resamp_cccf_set_rate` — Set rate of arbitrary resampler
- `audio\dsp\resamp_cccf_set_scale` — Set output scaling for resampler
- `audio\dsp\resamp_cccf_set_timing_phase` — Set resampling timing phase
- `audio\dsp\resamp_crcf_adjust_rate` — adjust rate of arbitrary resampler
- `audio\dsp\resamp_crcf_adjust_timing_phase` — Adjust resampling timing phase
- `audio\dsp\resamp_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\resamp_crcf_create` — Create arbitrary resampler object from filter prototype
- `audio\dsp\resamp_crcf_create_default` — Create arbitrary resampler object with a specified input resampling rate and default parameters.
- `audio\dsp\resamp_crcf_destroy` — Destroy arbitrary resampler object, freeing all internal memory
- `audio\dsp\resamp_crcf_execute` — Execute arbitrary resampler on a single input sample and store the resulting samples in the output array.
- `audio\dsp\resamp_crcf_execute_block` — Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array.
- `audio\dsp\resamp_crcf_get_delay` — Get resampler delay (filter semi-length \(m\))
- `audio\dsp\resamp_crcf_get_num_output` — Get the number of output samples given current state and input buffer size.
- `audio\dsp\resamp_crcf_get_rate` — Get rate of arbitrary resampler
- `audio\dsp\resamp_crcf_get_scale` — Get output scaling for resampler
- `audio\dsp\resamp_crcf_print` — Print resamp object internals to stdout
- `audio\dsp\resamp_crcf_reset` — Reset resamp object internals
- `audio\dsp\resamp_crcf_set_rate` — Set rate of arbitrary resampler
- `audio\dsp\resamp_crcf_set_scale` — Set output scaling for resampler
- `audio\dsp\resamp_crcf_set_timing_phase` — Set resampling timing phase
- `audio\dsp\resamp_rrrf_adjust_rate` — adjust rate of arbitrary resampler
- `audio\dsp\resamp_rrrf_adjust_timing_phase` — Adjust resampling timing phase
- `audio\dsp\resamp_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\resamp_rrrf_create` — Create arbitrary resampler object from filter prototype
- `audio\dsp\resamp_rrrf_create_default` — Create arbitrary resampler object with a specified input resampling rate and default parameters.
- `audio\dsp\resamp_rrrf_destroy` — Destroy arbitrary resampler object, freeing all internal memory
- `audio\dsp\resamp_rrrf_execute` — Execute arbitrary resampler on a single input sample and store the resulting samples in the output array.
- `audio\dsp\resamp_rrrf_execute_block` — Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array.
- `audio\dsp\resamp_rrrf_get_delay` — Get resampler delay (filter semi-length \(m\))
- `audio\dsp\resamp_rrrf_get_num_output` — Get the number of output samples given current state and input buffer size.
- `audio\dsp\resamp_rrrf_get_rate` — Get rate of arbitrary resampler
- `audio\dsp\resamp_rrrf_get_scale` — Get output scaling for resampler
- `audio\dsp\resamp_rrrf_print` — Print resamp object internals to stdout
- `audio\dsp\resamp_rrrf_reset` — Reset resamp object internals
- `audio\dsp\resamp_rrrf_set_rate` — Set rate of arbitrary resampler
- `audio\dsp\resamp_rrrf_set_scale` — Set output scaling for resampler
- `audio\dsp\resamp_rrrf_set_timing_phase` — Set resampling timing phase


<a id="family-dsp-rresamp"></a>
### Rational rate ratios

- `audio\dsp\rresamp_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\rresamp_cccf_create` — Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim.
- `audio\dsp\rresamp_cccf_create_default` — Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters.
- `audio\dsp\rresamp_cccf_create_kaiser`
- `audio\dsp\rresamp_cccf_create_prototype`
- `audio\dsp\rresamp_cccf_destroy` — Destroy resampler object, freeing all internal memory
- `audio\dsp\rresamp_cccf_execute` — Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array.
- `audio\dsp\rresamp_cccf_execute_block` — Execute on a block of samples
- `audio\dsp\rresamp_cccf_get_P` — Get original interpolation factor when object was created, before removing greatest common divisor
- `audio\dsp\rresamp_cccf_get_Q` — Get original decimation factor \(Q\) when object was created before removing greatest common divisor
- `audio\dsp\rresamp_cccf_get_block_len` — Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values
- `audio\dsp\rresamp_cccf_get_decim` — Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor
- `audio\dsp\rresamp_cccf_get_delay` — Get resampler delay (filter semi-length \(m\))
- `audio\dsp\rresamp_cccf_get_interp` — Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor
- `audio\dsp\rresamp_cccf_get_rate` — Get rate of resampler, \(r = P/Q\) = interp/decim
- `audio\dsp\rresamp_cccf_get_scale` — Get output scaling for filter
- `audio\dsp\rresamp_cccf_print` — Print resampler object internals to stdout
- `audio\dsp\rresamp_cccf_reset` — Reset resampler object internals
- `audio\dsp\rresamp_cccf_set_scale` — Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)
- `audio\dsp\rresamp_cccf_write` — Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output.
- `audio\dsp\rresamp_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\rresamp_crcf_create` — Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim.
- `audio\dsp\rresamp_crcf_create_default` — Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters.
- `audio\dsp\rresamp_crcf_create_kaiser`
- `audio\dsp\rresamp_crcf_create_prototype`
- `audio\dsp\rresamp_crcf_destroy` — Destroy resampler object, freeing all internal memory
- `audio\dsp\rresamp_crcf_execute` — Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array.
- `audio\dsp\rresamp_crcf_execute_block` — Execute on a block of samples
- `audio\dsp\rresamp_crcf_get_P` — Get original interpolation factor when object was created, before removing greatest common divisor
- `audio\dsp\rresamp_crcf_get_Q` — Get original decimation factor \(Q\) when object was created before removing greatest common divisor
- `audio\dsp\rresamp_crcf_get_block_len` — Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values
- `audio\dsp\rresamp_crcf_get_decim` — Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor
- `audio\dsp\rresamp_crcf_get_delay` — Get resampler delay (filter semi-length \(m\))
- `audio\dsp\rresamp_crcf_get_interp` — Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor
- `audio\dsp\rresamp_crcf_get_rate` — Get rate of resampler, \(r = P/Q\) = interp/decim
- `audio\dsp\rresamp_crcf_get_scale` — Get output scaling for filter
- `audio\dsp\rresamp_crcf_print` — Print resampler object internals to stdout
- `audio\dsp\rresamp_crcf_reset` — Reset resampler object internals
- `audio\dsp\rresamp_crcf_set_scale` — Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)
- `audio\dsp\rresamp_crcf_write` — Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output.
- `audio\dsp\rresamp_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\rresamp_rrrf_create` — Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim.
- `audio\dsp\rresamp_rrrf_create_default` — Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters.
- `audio\dsp\rresamp_rrrf_create_kaiser`
- `audio\dsp\rresamp_rrrf_create_prototype`
- `audio\dsp\rresamp_rrrf_destroy` — Destroy resampler object, freeing all internal memory
- `audio\dsp\rresamp_rrrf_execute` — Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array.
- `audio\dsp\rresamp_rrrf_execute_block` — Execute on a block of samples
- `audio\dsp\rresamp_rrrf_get_P` — Get original interpolation factor when object was created, before removing greatest common divisor
- `audio\dsp\rresamp_rrrf_get_Q` — Get original decimation factor \(Q\) when object was created before removing greatest common divisor
- `audio\dsp\rresamp_rrrf_get_block_len` — Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values
- `audio\dsp\rresamp_rrrf_get_decim` — Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor
- `audio\dsp\rresamp_rrrf_get_delay` — Get resampler delay (filter semi-length \(m\))
- `audio\dsp\rresamp_rrrf_get_interp` — Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor
- `audio\dsp\rresamp_rrrf_get_rate` — Get rate of resampler, \(r = P/Q\) = interp/decim
- `audio\dsp\rresamp_rrrf_get_scale` — Get output scaling for filter
- `audio\dsp\rresamp_rrrf_print` — Print resampler object internals to stdout
- `audio\dsp\rresamp_rrrf_reset` — Reset resampler object internals
- `audio\dsp\rresamp_rrrf_set_scale` — Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)
- `audio\dsp\rresamp_rrrf_write` — Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
