# Oscillators and signal generation

Oscillators and signal generation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An oscillator stores phase and frequency and produces the next sample or block. An NCO also mixes an input signal with its phase; stream generators assemble symbol sequences and multiple sources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-oscillators"></a>
## Oscillators and signal generation


<a id="family-dsp-noise"></a>
### Random samples and distributions

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y` | Density/probability evaluation point; `awgn` and `cawgn` add noise to `_x` in place, `crandnf` writes a complex sample to `_y`. |
| `_a`, `_b` | For a uniform distribution, lower and upper bounds; in Weibull they specify shape and scale. |
| `_eta`, `_sig`, `_nstd` | Normal mean and standard deviation; `_nstd` is the standard deviation of added noise. |
| `_alpha`, `_beta`, `_gamma`, `_g`, `_lambda`, `_m`, `_omega`, `_K` | Parameters of the selected distribution: Gamma/Weibull, exponential rate, Nakagami shape/power or Rice factor. |

- [`audio\dsp\awgn`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22911)
- [`audio\dsp\cawgn`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23665)
- [`audio\dsp\crandnf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24878)
- [`audio\dsp\randexpf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46592) — Exponential f(x) = lambda exp{ -lambda x } where lambda = spread parameter, lambda > 0 x >= 0
- [`audio\dsp\randexpf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46604)
- [`audio\dsp\randexpf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46617)
- [`audio\dsp\randf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46630) — Uniform random number generator, [0,1)
- [`audio\dsp\randf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46641)
- [`audio\dsp\randf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46653)
- [`audio\dsp\randgammaf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46665)
- [`audio\dsp\randgammaf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46678)
- [`audio\dsp\randgammaf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46692)
- [`audio\dsp\randnakmf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46706) — Nakagami-m f(x) = (2/Gamma(m)) (m/omega)^m x^(2m-1) exp{-(m/omega)x^2} where
- [`audio\dsp\randnakmf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46719)
- [`audio\dsp\randnakmf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46733)
- [`audio\dsp\randnf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46747) — Gauss random number generator, N(0,1) f(x) = 1/sqrt(2*pi*sigma^2) * exp{-(x-eta)^2/(2*sigma^2)}
- [`audio\dsp\randnf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46758)
- [`audio\dsp\randnf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46772)
- [`audio\dsp\randricekf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46786) — Rice-K f(x) = (x/sigma^2) exp{ -(x^2+s^2)/(2sigma^2) } I0( x s / sigma^2 ) where s = sqrt( omega*K/(K+1) ) sigma = sqrt(0.5 omega/(K+1)) and K = shape parameter omega = spread parameter I0 = modified Bessel function of the first kind x >= 0
- [`audio\dsp\randricekf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46799)
- [`audio\dsp\randricekf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46813)
- [`audio\dsp\randuf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46827) — Uniform random number generator with arbitrary bounds, [a,b)
- [`audio\dsp\randuf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46840)
- [`audio\dsp\randuf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46854)
- [`audio\dsp\randweibf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46868) — Weibull f(x) = (a/b) (x/b)^(a-1) exp{ -(x/b)^a } where a = alpha : shape parameter b = beta : scaling parameter g = gamma : location (threshold) parameter
- [`audio\dsp\randweibf_cdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46882)
- [`audio\dsp\randweibf_pdf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46897)


<a id="family-dsp-channel"></a>
### Channel models

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_noise_floor`, `_snr` | Noise floor and signal-to-noise ratio in dB for the AWGN channel model. |

- [`audio\dsp\channel_cccf_add_awgn`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24104) — Include additive white Gaussian noise impairment


<a id="family-dsp-dds"></a>
### DDS synthesis and frequency translation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_num_stages` | Number of stages: the rate ratio is `2^_num_stages`. |
| `_fc`, `_bw`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\dds_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25063) — Copy object including all internal objects and state
- [`audio\dsp\dds_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25075) — Create digital synthesizer object
- [`audio\dsp\dds_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25104) — Destroy digital synthesizer object
- [`audio\dsp\dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25140) — Get number of half-band states in DDS object
- [`audio\dsp\dds_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25152) — Get output scaling for synthesizer
- [`audio\dsp\dds_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25179) — Print synthesizer object internals
- [`audio\dsp\dds_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25191) — Reset synthesizer object internals
- [`audio\dsp\dds_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25203) — Set output scaling for synthesizer


<a id="family-dsp-modem"></a>
### Symbol modulation

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio\dsp\modem_gen_rand_sym`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41157) — Generate random symbol for modulation
- [`audio\dsp\modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41359) — Generate random symbol for modulation


<a id="family-dsp-msource"></a>
### Multiple signal sources

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_id` | Source ID within the multiple-signal generator. |
| `_fc`, `_bw`, `_gain` | Center frequency and bandwidth relative to sample rate; source `_gain` is in dB. |
| `_k`, `_m`, `_bt`, `_beta`, `_ms` | Pulse/symbol parameters: samples per symbol, delay, bandwidth–time, roll-off and modulation scheme. |
| `_buf`, `_num_samples` | Output buffer of `_num_samples` complex samples of the combined signal. |
| `_userdata`, `_callback` | User-defined sample generator and its user data. |

- [`audio\dsp\msourcecf_add_chirp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41679) — Add chirp to signal generator, returning id of signal
- [`audio\dsp\msourcecf_add_fsk`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41697) — Add frequency-shift keying modem signal source, returning id of signal
- [`audio\dsp\msourcecf_add_gmsk`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41714) — Add GMSK modem signal source, returning id of signal
- [`audio\dsp\msourcecf_add_modem`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41731) — Add modem signal source, returning id of signal
- [`audio\dsp\msourcecf_add_noise`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41749) — Add noise source to signal generator, returning id of signal
- [`audio\dsp\msourcecf_add_tone`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41764) — Add tone to signal generator, returning id of signal
- [`audio\dsp\msourcecf_add_user`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41779) — Add user-defined signal generator
- [`audio\dsp\msourcecf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41796) — Copy object recursively, including all internal objects and state
- [`audio\dsp\msourcecf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41808) — Create msource object by specifying channelizer parameters
- [`audio\dsp\msourcecf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41822) — Create default msource object with default parameters: M = 1200, m = 4, as = 60
- [`audio\dsp\msourcecf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41833)
- [`audio\dsp\msourcecf_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41845) — Disable signal source with a particular id
- [`audio\dsp\msourcecf_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41858) — Enable signal source with a particular id
- [`audio\dsp\msourcecf_get_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41871) — Get carrier offset to signal
- [`audio\dsp\msourcecf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41885) — Get gain in decibels on signal
- [`audio\dsp\msourcecf_get_num_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41899) — Get number of samples generated by the object so far
- [`audio\dsp\msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41911) — Get number of samples generated by specific source so far
- [`audio\dsp\msourcecf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41925)
- [`audio\dsp\msourcecf_remove`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41937) — Remove signal with a particular id, returning 0 upon success
- [`audio\dsp\msourcecf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41950)
- [`audio\dsp\msourcecf_set_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41962) — Set carrier offset to signal
- [`audio\dsp\msourcecf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41976) — Set gain in decibels on signal
- [`audio\dsp\msourcecf_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41990) — Write block of samples to output buffer


<a id="family-dsp-nco"></a>
### Phase, frequency and mixing

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_dtheta`, `_step` | Frequency or its increment in radians per sample. |
| `_phi`, `_dphi` | Phase, phase increment or PLL error in radians. |
| `_x`, `_y`, `_n` | For mixing, input/output samples and block length; in `vcodirect_frequency`, `_n/_m` specifies a fraction of sample rate. |
| `_s`, `_c` | Destinations for the sine and cosine of the current phase. |
| `_bw`, `_type` | PLL bandwidth and NCO type. |

- [`audio\dsp\nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42724) — Adjust frequency of nco object by a step size in radians per sample
- [`audio\dsp\nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42737) — Adjust phase of nco object by a step of \(\Delta \phi\) radians
- [`audio\dsp\nco_crcf_cexpf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42750) — Compute complex exponential output given internal phase
- [`audio\dsp\nco_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42763) — Copy object including all internal objects and state
- [`audio\dsp\nco_crcf_cos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42775) — Compute cosine output given internal phase
- [`audio\dsp\nco_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42787) — Create nco object with either fixed-point or floating-point phase
- [`audio\dsp\nco_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42799) — Destroy nco object, freeing all internally allocated memory
- [`audio\dsp\nco_crcf_get_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42811) — Get frequency of nco object in radians per sample
- [`audio\dsp\nco_crcf_get_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42823) — Get phase of nco object in radians
- [`audio\dsp\nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42835) — Get frequency of nco object as fraction of sample rate (n/m)
- [`audio\dsp\nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42849) — Rotate input vector down by NCO angle (stepping) Note that this *does* adjust the internal phase as the signal steps through each input sample.
- [`audio\dsp\nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42864) — Rotate input vector up by NCO angle (stepping) Note that this *does* adjust the internal phase as the signal steps through each input sample.
- [`audio\dsp\nco_crcf_mix_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42879) — Rotate input sample down by nco angle.
- [`audio\dsp\nco_crcf_mix_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42893) — Rotate input sample up by nco angle.
- [`audio\dsp\nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42907) — Set bandwidth of internal phase-locked loop
- [`audio\dsp\nco_crcf_pll_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42920) — Step internal phase-locked loop given input phase error, adjusting internal phase and frequency proportional to coefficients defined by internal PLL bandwidth
- [`audio\dsp\nco_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42933) — Print nco object internals to stdout
- [`audio\dsp\nco_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42945) — Set phase/frequency to zero and reset the phase-locked loop filter state
- [`audio\dsp\nco_crcf_set_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42957) — Set frequency of nco object in radians per sample
- [`audio\dsp\nco_crcf_set_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42970) — Set phase of nco object in radians
- [`audio\dsp\nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42983) — Set frequency of nco object as fraction of sample rate (n/m)
- [`audio\dsp\nco_crcf_sin`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L42997) — Compute sine output given internal phase
- [`audio\dsp\nco_crcf_sincos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43009) — Compute sine and cosine outputs given internal phase
- [`audio\dsp\nco_crcf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43023) — Increment phase by internal phase step (frequency)


<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_p`, `_k` | Polynomial coefficients and their count; degree is `_k − 1`. |
| `_roots` | Array for `_k − 1` complex roots. |

- [`audio\dsp\poly_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44240) — Find the complex roots of the polynomial using the Durand-Kerner method
- [`audio\dsp\polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44444) — Find the complex roots of the polynomial using the Durand-Kerner method
- [`audio\dsp\polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44648) — Find the complex roots of the polynomial using the Durand-Kerner method
- [`audio\dsp\polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44852) — Find the complex roots of the polynomial using the Durand-Kerner method


<a id="family-dsp-symstream"></a>
### Modulated symbol streams

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_ms` | Modulation scheme for generated symbols. |
| `_gain` | Linear output-sample gain. |
| `_bw` | Normalized signal bandwidth for `symstreamr`. |
| `_buf`, `_buf_len` | Output buffer and number of complex samples to write. |

- [`audio\dsp\symstreamcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50774) — Copy object recursively including all internal objects and state
- [`audio\dsp\symstreamcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50786) — Create symstream object with default parameters.
- [`audio\dsp\symstreamcf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50797) — Create symstream object with linear modulation
- [`audio\dsp\symstreamcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50813) — Destroy symstream object, freeing all internal memory
- [`audio\dsp\symstreamcf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50825) — Get internal filter excess bandwidth factor
- [`audio\dsp\symstreamcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50837) — Get delay in samples
- [`audio\dsp\symstreamcf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50849) — Get internal filter type
- [`audio\dsp\symstreamcf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50861) — Get internal linear gain (before interpolation)
- [`audio\dsp\symstreamcf_get_k`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50873) — Get internal samples per symbol
- [`audio\dsp\symstreamcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50885) — Get internal filter semi-length
- [`audio\dsp\symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50897) — Get number of samples generated by the object so far
- [`audio\dsp\symstreamcf_get_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50909) — Get internal linear modulation scheme
- [`audio\dsp\symstreamcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50921) — Print symstream object's parameters
- [`audio\dsp\symstreamcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50933) — Reset symstream internal state
- [`audio\dsp\symstreamcf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50945) — Set internal linear gain (before interpolation)
- [`audio\dsp\symstreamcf_set_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50958) — Set internal linear modulation scheme, leaving the filter parameters (interpolator) unmodified
- [`audio\dsp\symstreamcf_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50971) — Write block of samples to output buffer
- [`audio\dsp\symstreamrcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50985) — Copy object recursively including all internal objects and state
- [`audio\dsp\symstreamrcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50997) — Create symstream object with default parameters.
- [`audio\dsp\symstreamrcf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51008) — Create symstream object with linear modulation
- [`audio\dsp\symstreamrcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51024) — Destroy symstream object, freeing all internal memory
- [`audio\dsp\symstreamrcf_get_beta`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51036) — Get internal filter excess bandwidth factor
- [`audio\dsp\symstreamrcf_get_bw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51048) — Get internal signal bandwidth (symbol rate)
- [`audio\dsp\symstreamrcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51060) — Get delay in samples
- [`audio\dsp\symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51072) — Get internal filter type
- [`audio\dsp\symstreamrcf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51084) — Get internal linear gain (before interpolation)
- [`audio\dsp\symstreamrcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51096) — Get internal filter semi-length
- [`audio\dsp\symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51108) — Get internal linear modulation scheme
- [`audio\dsp\symstreamrcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51120) — Print symstream object's parameters
- [`audio\dsp\symstreamrcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51132) — Reset symstream internal state
- [`audio\dsp\symstreamrcf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51144) — Set internal linear gain (before interpolation)
- [`audio\dsp\symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51157) — Set internal linear modulation scheme, leaving the filter parameters (interpolator) unmodified
- [`audio\dsp\symstreamrcf_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L51170) — Write block of samples to output buffer


<a id="family-dsp-synth"></a>
### Frequency synthesis

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_f`, `_df` | Frequency and frequency adjustment in radians per sample. |
| `_phi`, `_dphi` | Phase and phase correction in radians. |
| `_table`, `_length` | Complex waveform table and its element count. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_early`, `_punctual`, `_late`, `_bandwidth` | Tracking correlation points and loop bandwidth. |

- [`audio\dsp\synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52160)
- [`audio\dsp\synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52173)
- [`audio\dsp\synth_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52186)
- [`audio\dsp\synth_crcf_despread`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52199)
- [`audio\dsp\synth_crcf_despread_triple`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52213)
- [`audio\dsp\synth_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52229)
- [`audio\dsp\synth_crcf_get_current`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52241)
- [`audio\dsp\synth_crcf_get_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52253) — get/set/adjust internal frequency/phase
- [`audio\dsp\synth_crcf_get_half_next`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52265)
- [`audio\dsp\synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52277)
- [`audio\dsp\synth_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52289)
- [`audio\dsp\synth_crcf_get_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52301)
- [`audio\dsp\synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52313) — Rotate input vector down by SYNTH angle (stepping)
- [`audio\dsp\synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52328) — Rotate input vector up by SYNTH angle (stepping)
- [`audio\dsp\synth_crcf_mix_down`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52343) — Rotate input sample down by SYNTH angle (no stepping)
- [`audio\dsp\synth_crcf_mix_up`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52357) — Rotate input sample up by SYNTH angle (no stepping)
- [`audio\dsp\synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52371)
- [`audio\dsp\synth_crcf_pll_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52384)
- [`audio\dsp\synth_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52397)
- [`audio\dsp\synth_crcf_set_frequency`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52409)
- [`audio\dsp\synth_crcf_set_phase`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52422)
- [`audio\dsp\synth_crcf_spread`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52435)
- [`audio\dsp\synth_crcf_step`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52449)


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
