# Resampling

Resampling — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | The DDS decimator takes `2^num_stages` samples and writes one; the interpolator takes one and writes `2^num_stages`. |

- [`audio\dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25090) — Run DDS object as decimator
- [`audio\dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25116) — Get delay (samples) when running as decimator
- [`audio\dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25128) — Get delay (samples) when running as interpolator
- [`audio\dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25165) — Run DDS object as interpolator


<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_k` | The equalizer takes `_k` input samples, advances its history and writes one output `_y`. |

- [`audio\dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26398) — Execute equalizer as decimator
- [`audio\dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26691) — Execute equalizer as decimator


<a id="family-dsp-msresamp"></a>
### Multistage rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_r`, `_type`, `_num_stages` | Output/input rate ratio, or direction and number of stages with ratio `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Input of `_nx` samples, output buffer and destination for actual output count `_ny`. |
| `_num_input` | Future input count used to calculate required output capacity. |
| `_fc`, `_f0`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio\dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42004) — Copy object including all internal objects and state
- [`audio\dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42016) — Create multi-stage half-band resampler as either decimator or interpolator.
- [`audio\dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42032) — Destroy multi-stage half-band resampler, freeing all internal memory
- [`audio\dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42044) — Execute multi-stage resampler, M = 2^num_stages
- [`audio\dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42058) — Get group delay (number of output samples)
- [`audio\dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42070) — Get number of half-band resampling stages in object
- [`audio\dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42082) — Get multi-stage half-band resampling rate
- [`audio\dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42094) — Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)
- [`audio\dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42106) — Print msresamp object internals to stdout
- [`audio\dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42118) — Reset msresamp object internal state
- [`audio\dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42130) — Copy object including all internal objects and state
- [`audio\dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42142) — Create multi-stage half-band resampler as either decimator or interpolator.
- [`audio\dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42158) — Destroy multi-stage half-band resampler, freeing all internal memory
- [`audio\dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42170) — Execute multi-stage resampler, M = 2^num_stages
- [`audio\dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42184) — Get group delay (number of output samples)
- [`audio\dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42196) — Get number of half-band resampling stages in object
- [`audio\dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42208) — Get multi-stage half-band resampling rate
- [`audio\dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42220) — Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)
- [`audio\dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42232) — Print msresamp object internals to stdout
- [`audio\dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42244) — Reset msresamp object internal state
- [`audio\dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42256) — Copy object including all internal objects and state
- [`audio\dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42268) — Create multi-stage half-band resampler as either decimator or interpolator.
- [`audio\dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42284) — Destroy multi-stage half-band resampler, freeing all internal memory
- [`audio\dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42296) — Execute multi-stage resampler, M = 2^num_stages
- [`audio\dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42310) — Get group delay (number of output samples)
- [`audio\dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42322) — Get number of half-band resampling stages in object
- [`audio\dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42334) — Get multi-stage half-band resampling rate
- [`audio\dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42346) — Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)
- [`audio\dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42358) — Print msresamp object internals to stdout
- [`audio\dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42370) — Reset msresamp object internal state
- [`audio\dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42382) — Copy object including all internal objects and state
- [`audio\dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42394) — Create multi-stage arbitrary resampler
- [`audio\dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42407) — Destroy multi-stage arbitrary resampler
- [`audio\dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42419) — Execute multi-stage resampler on one or more input samples.
- [`audio\dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42435) — Get filter delay (output samples)
- [`audio\dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42447) — Get the number of output samples given current state and input buffer size.
- [`audio\dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42460) — get overall resampling rate
- [`audio\dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42472) — Print msresamp object internals to stdout
- [`audio\dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42484) — Reset msresamp object internal state
- [`audio\dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42496) — Copy object including all internal objects and state
- [`audio\dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42508) — Create multi-stage arbitrary resampler
- [`audio\dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42521) — Destroy multi-stage arbitrary resampler
- [`audio\dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42533) — Execute multi-stage resampler on one or more input samples.
- [`audio\dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42549) — Get filter delay (output samples)
- [`audio\dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42561) — Get the number of output samples given current state and input buffer size.
- [`audio\dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42574) — get overall resampling rate
- [`audio\dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42586) — Print msresamp object internals to stdout
- [`audio\dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42598) — Reset msresamp object internal state
- [`audio\dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42610) — Copy object including all internal objects and state
- [`audio\dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42622) — Create multi-stage arbitrary resampler
- [`audio\dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42635) — Destroy multi-stage arbitrary resampler
- [`audio\dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42647) — Execute multi-stage resampler on one or more input samples.
- [`audio\dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42663) — Get filter delay (output samples)
- [`audio\dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42675) — Get the number of output samples given current state and input buffer size.
- [`audio\dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42688) — get overall resampling rate
- [`audio\dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42700) — Print msresamp object internals to stdout
- [`audio\dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42712) — Reset msresamp object internal state


<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Coordinates and values of `_n` known interpolation points. |
| `_x0` | Coordinate at which the interpolated value is evaluated. |

- [`audio\dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44299) — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.
- [`audio\dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44503) — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.
- [`audio\dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44707) — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.
- [`audio\dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44911) — Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.


<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | Decimation reads two samples and writes one; interpolation reads one and writes two. |
| `_m`, `_f0`, `_as` | Filter semi-length, normalized center frequency and attenuation in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46912) — Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples.
- [`audio\dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46926) — Copy object including all internal objects and state
- [`audio\dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46938) — Create half-band resampler from design prototype.
- [`audio\dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46952) — Execute resampler as half-band decimator on a pair of sequential time-domain input samples.
- [`audio\dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46966) — Destroy resampler, freeing all internally-allocated memory
- [`audio\dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46993) — Get resampler filter delay (semi-length m)
- [`audio\dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47005)
- [`audio\dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47018) — Execute resampler as half-band interpolator on a single input sample
- [`audio\dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47032) — print resampler object's internals to stdout
- [`audio\dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47044) — Re-create half-band resampler with new properties
- [`audio\dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47059)
- [`audio\dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47071)
- [`audio\dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47084) — Execute resampler as half-band synthesis filterbank on a pair of input samples.
- [`audio\dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47098) — Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples.
- [`audio\dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47112) — Copy object including all internal objects and state
- [`audio\dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47124) — Create half-band resampler from design prototype.
- [`audio\dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47138) — Execute resampler as half-band decimator on a pair of sequential time-domain input samples.
- [`audio\dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47152) — Destroy resampler, freeing all internally-allocated memory
- [`audio\dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47179) — Get resampler filter delay (semi-length m)
- [`audio\dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47191)
- [`audio\dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47204) — Execute resampler as half-band interpolator on a single input sample
- [`audio\dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47218) — print resampler object's internals to stdout
- [`audio\dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47230) — Re-create half-band resampler with new properties
- [`audio\dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47245)
- [`audio\dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47257)
- [`audio\dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47270) — Execute resampler as half-band synthesis filterbank on a pair of input samples.
- [`audio\dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47284) — Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples.
- [`audio\dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47298) — Copy object including all internal objects and state
- [`audio\dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47310) — Create half-band resampler from design prototype.
- [`audio\dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47324) — Execute resampler as half-band decimator on a pair of sequential time-domain input samples.
- [`audio\dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47338) — Destroy resampler, freeing all internally-allocated memory
- [`audio\dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47365) — Get resampler filter delay (semi-length m)
- [`audio\dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47377)
- [`audio\dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47390) — Execute resampler as half-band interpolator on a single input sample
- [`audio\dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47404) — print resampler object's internals to stdout
- [`audio\dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47416) — Re-create half-band resampler with new properties
- [`audio\dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47431)
- [`audio\dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47443)
- [`audio\dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47456) — Execute resampler as half-band synthesis filterbank on a pair of input samples.


<a id="family-dsp-resamp"></a>
### Arbitrary rate ratios

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_rate`, `_gamma` | Output/input sample-rate ratio; `_gamma` adjusts it multiplicatively. |
| `_x`, `_nx`, `_y`, `_ny`, `_num_written` | One input sample or a block of `_nx`; output buffer and actual number written. |
| `_num_input` | Input-sample count for predicting output size. |
| `_m`, `_npfb`, `_tau`, `_delta` | Filter semi-length, bank phase count, current timing offset `_tau` and its adjustment `_delta` in samples. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47470) — adjust rate of arbitrary resampler
- [`audio\dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47483) — Adjust resampling timing phase
- [`audio\dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47496) — Copy object including all internal objects and state
- [`audio\dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47508) — Create arbitrary resampler object from filter prototype
- [`audio\dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47524) — Create arbitrary resampler object with a specified input resampling rate and default parameters.
- [`audio\dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47536) — Destroy arbitrary resampler object, freeing all internal memory
- [`audio\dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47548) — Execute arbitrary resampler on a single input sample and store the resulting samples in the output array.
- [`audio\dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47563) — Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array.
- [`audio\dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47579) — Get resampler delay (filter semi-length \(m\))
- [`audio\dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47591) — Get the number of output samples given current state and input buffer size.
- [`audio\dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47604) — Get rate of arbitrary resampler
- [`audio\dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47616) — Get output scaling for resampler
- [`audio\dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47629) — Print resamp object internals to stdout
- [`audio\dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47641) — Reset resamp object internals
- [`audio\dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47653) — Set rate of arbitrary resampler
- [`audio\dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47666) — Set output scaling for resampler
- [`audio\dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47679) — Set resampling timing phase
- [`audio\dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47692) — adjust rate of arbitrary resampler
- [`audio\dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47705) — Adjust resampling timing phase
- [`audio\dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47718) — Copy object including all internal objects and state
- [`audio\dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47730) — Create arbitrary resampler object from filter prototype
- [`audio\dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47746) — Create arbitrary resampler object with a specified input resampling rate and default parameters.
- [`audio\dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47758) — Destroy arbitrary resampler object, freeing all internal memory
- [`audio\dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47770) — Execute arbitrary resampler on a single input sample and store the resulting samples in the output array.
- [`audio\dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47785) — Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array.
- [`audio\dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47801) — Get resampler delay (filter semi-length \(m\))
- [`audio\dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47813) — Get the number of output samples given current state and input buffer size.
- [`audio\dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47826) — Get rate of arbitrary resampler
- [`audio\dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47838) — Get output scaling for resampler
- [`audio\dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47851) — Print resamp object internals to stdout
- [`audio\dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47863) — Reset resamp object internals
- [`audio\dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47875) — Set rate of arbitrary resampler
- [`audio\dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47888) — Set output scaling for resampler
- [`audio\dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47901) — Set resampling timing phase
- [`audio\dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47914) — adjust rate of arbitrary resampler
- [`audio\dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47927) — Adjust resampling timing phase
- [`audio\dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47940) — Copy object including all internal objects and state
- [`audio\dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47952) — Create arbitrary resampler object from filter prototype
- [`audio\dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47968) — Create arbitrary resampler object with a specified input resampling rate and default parameters.
- [`audio\dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47980) — Destroy arbitrary resampler object, freeing all internal memory
- [`audio\dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47992) — Execute arbitrary resampler on a single input sample and store the resulting samples in the output array.
- [`audio\dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48007) — Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array.
- [`audio\dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48023) — Get resampler delay (filter semi-length \(m\))
- [`audio\dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48035) — Get the number of output samples given current state and input buffer size.
- [`audio\dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48048) — Get rate of arbitrary resampler
- [`audio\dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48060) — Get output scaling for resampler
- [`audio\dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48073) — Print resamp object internals to stdout
- [`audio\dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48085) — Reset resamp object internals
- [`audio\dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48097) — Set rate of arbitrary resampler
- [`audio\dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48110) — Set output scaling for resampler
- [`audio\dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48123) — Set resampling timing phase


<a id="family-dsp-rresamp"></a>
### Rational rate ratios

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_interp`, `_decim` | Integers P and Q: output/input sample-rate ratio is P/Q. |
| `_x`, `_y`, `_n` | `execute` converts Q input samples to P outputs; `execute_block` repeats this `_n` times. |
| `_buf` | For `write`, an input block of `get_decim` samples after removing common factors of P and Q. |
| `_h`, `_m` | Prototype coefficients and semi-length; explicit coefficients have size `2×_interp×_m`. |
| `_bw`, `_as`, `_beta`, `_type` | Normalized bandwidth, attenuation in dB, roll-off and prototype type. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48136) — Copy object including all internal objects and state
- [`audio\dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48148) — Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim.
- [`audio\dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48163) — Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters.
- [`audio\dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48176)
- [`audio\dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48192)
- [`audio\dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48208) — Destroy resampler object, freeing all internal memory
- [`audio\dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48220) — Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array.
- [`audio\dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48234) — Execute on a block of samples
- [`audio\dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48249) — Get original interpolation factor when object was created, before removing greatest common divisor
- [`audio\dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48261) — Get original decimation factor \(Q\) when object was created before removing greatest common divisor
- [`audio\dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48273) — Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values
- [`audio\dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48285) — Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor
- [`audio\dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48297) — Get resampler delay (filter semi-length \(m\))
- [`audio\dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48309) — Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor
- [`audio\dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48321) — Get rate of resampler, \(r = P/Q\) = interp/decim
- [`audio\dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48333) — Get output scaling for filter
- [`audio\dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48346) — Print resampler object internals to stdout
- [`audio\dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48358) — Reset resampler object internals
- [`audio\dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48370) — Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)
- [`audio\dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48383) — Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output.
- [`audio\dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48396) — Copy object including all internal objects and state
- [`audio\dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48408) — Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim.
- [`audio\dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48423) — Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters.
- [`audio\dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48436)
- [`audio\dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48452)
- [`audio\dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48468) — Destroy resampler object, freeing all internal memory
- [`audio\dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48480) — Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array.
- [`audio\dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48494) — Execute on a block of samples
- [`audio\dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48509) — Get original interpolation factor when object was created, before removing greatest common divisor
- [`audio\dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48521) — Get original decimation factor \(Q\) when object was created before removing greatest common divisor
- [`audio\dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48533) — Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values
- [`audio\dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48545) — Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor
- [`audio\dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48557) — Get resampler delay (filter semi-length \(m\))
- [`audio\dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48569) — Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor
- [`audio\dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48581) — Get rate of resampler, \(r = P/Q\) = interp/decim
- [`audio\dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48593) — Get output scaling for filter
- [`audio\dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48606) — Print resampler object internals to stdout
- [`audio\dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48618) — Reset resampler object internals
- [`audio\dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48630) — Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)
- [`audio\dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48643) — Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output.
- [`audio\dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48656) — Copy object including all internal objects and state
- [`audio\dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48668) — Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim.
- [`audio\dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48683) — Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters.
- [`audio\dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48696)
- [`audio\dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48712)
- [`audio\dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48728) — Destroy resampler object, freeing all internal memory
- [`audio\dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48740) — Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array.
- [`audio\dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48754) — Execute on a block of samples
- [`audio\dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48769) — Get original interpolation factor when object was created, before removing greatest common divisor
- [`audio\dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48781) — Get original decimation factor \(Q\) when object was created before removing greatest common divisor
- [`audio\dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48793) — Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values
- [`audio\dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48805) — Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor
- [`audio\dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48817) — Get resampler delay (filter semi-length \(m\))
- [`audio\dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48829) — Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor
- [`audio\dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48841) — Get rate of resampler, \(r = P/Q\) = interp/decim
- [`audio\dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48853) — Get output scaling for filter
- [`audio\dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48866) — Print resampler object internals to stdout
- [`audio\dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48878) — Reset resampler object internals
- [`audio\dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48890) — Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)
- [`audio\dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48903) — Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
