# Gain and automatic gain control

Gain and automatic gain control — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

AGC estimates the input level and adjusts gain. Set its response parameters before supplying samples or blocks. Level estimates, squelch state and current gain can be read from the same object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-gain"></a>
## Gain and automatic gain control


<a id="family-dsp-agc"></a>
### Automatic gain control

- `audio\dsp\agc_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\agc_crcf_create` — Create automatic gain control object.
- `audio\dsp\agc_crcf_destroy` — Destroy object, freeing all internally-allocated memory.
- `audio\dsp\agc_crcf_execute` — Execute automatic gain control on an single input sample
- `audio\dsp\agc_crcf_execute_block` — Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.
- `audio\dsp\agc_crcf_get_bandwidth` — Get the agc object's loop filter bandwidth.
- `audio\dsp\agc_crcf_get_gain` — Get the gain value currently being applied to the input signal (linear).
- `audio\dsp\agc_crcf_get_rssi`
- `audio\dsp\agc_crcf_get_scale` — Get the output scaling applied to each sample (linear).
- `audio\dsp\agc_crcf_get_signal_level` — Get the input signal's estimated energy level, relative to unity.
- `audio\dsp\agc_crcf_init` — Estimate signal level and initialize internal gain on an input array.
- `audio\dsp\agc_crcf_is_locked` — Get lock state of agc object
- `audio\dsp\agc_crcf_lock`
- `audio\dsp\agc_crcf_print` — Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.
- `audio\dsp\agc_crcf_reset` — Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.
- `audio\dsp\agc_crcf_set_bandwidth` — Set loop filter bandwidth: attack/release time.
- `audio\dsp\agc_crcf_set_gain` — Set the agc object's internal gain by specifying an explicit linear value.
- `audio\dsp\agc_crcf_set_rssi` — Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.
- `audio\dsp\agc_crcf_set_scale` — Set the agc object's output scaling (linear).
- `audio\dsp\agc_crcf_set_signal_level` — Set the agc object's estimate of the input signal by specifying an explicit linear value.
- `audio\dsp\agc_crcf_squelch_disable`
- `audio\dsp\agc_crcf_squelch_enable`
- `audio\dsp\agc_crcf_squelch_get_status` — Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)
- `audio\dsp\agc_crcf_squelch_get_threshold` — Get squelch threshold (value in dB)
- `audio\dsp\agc_crcf_squelch_get_timeout` — Get squelch timeout (number of samples)
- `audio\dsp\agc_crcf_squelch_is_enabled`
- `audio\dsp\agc_crcf_squelch_set_threshold` — Set threshold for enabling/disabling squelch.
- `audio\dsp\agc_crcf_squelch_set_timeout` — Set timeout before enabling squelch.
- `audio\dsp\agc_crcf_unlock` — Unlock agc object, and allow amplitude correction to resume.
- `audio\dsp\agc_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\agc_rrrf_create` — Create automatic gain control object.
- `audio\dsp\agc_rrrf_destroy` — Destroy object, freeing all internally-allocated memory.
- `audio\dsp\agc_rrrf_execute` — Execute automatic gain control on an single input sample
- `audio\dsp\agc_rrrf_execute_block` — Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.
- `audio\dsp\agc_rrrf_get_bandwidth` — Get the agc object's loop filter bandwidth.
- `audio\dsp\agc_rrrf_get_gain` — Get the gain value currently being applied to the input signal (linear).
- `audio\dsp\agc_rrrf_get_rssi`
- `audio\dsp\agc_rrrf_get_scale` — Get the output scaling applied to each sample (linear).
- `audio\dsp\agc_rrrf_get_signal_level` — Get the input signal's estimated energy level, relative to unity.
- `audio\dsp\agc_rrrf_init` — Estimate signal level and initialize internal gain on an input array.
- `audio\dsp\agc_rrrf_is_locked` — Get lock state of agc object
- `audio\dsp\agc_rrrf_lock`
- `audio\dsp\agc_rrrf_print` — Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.
- `audio\dsp\agc_rrrf_reset` — Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.
- `audio\dsp\agc_rrrf_set_bandwidth` — Set loop filter bandwidth: attack/release time.
- `audio\dsp\agc_rrrf_set_gain` — Set the agc object's internal gain by specifying an explicit linear value.
- `audio\dsp\agc_rrrf_set_rssi` — Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.
- `audio\dsp\agc_rrrf_set_scale` — Set the agc object's output scaling (linear).
- `audio\dsp\agc_rrrf_set_signal_level` — Set the agc object's estimate of the input signal by specifying an explicit linear value.
- `audio\dsp\agc_rrrf_squelch_disable`
- `audio\dsp\agc_rrrf_squelch_enable`
- `audio\dsp\agc_rrrf_squelch_get_status` — Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)
- `audio\dsp\agc_rrrf_squelch_get_threshold` — Get squelch threshold (value in dB)
- `audio\dsp\agc_rrrf_squelch_get_timeout` — Get squelch timeout (number of samples)
- `audio\dsp\agc_rrrf_squelch_is_enabled`
- `audio\dsp\agc_rrrf_squelch_set_threshold` — Set threshold for enabling/disabling squelch.
- `audio\dsp\agc_rrrf_squelch_set_timeout` — Set timeout before enabling squelch.
- `audio\dsp\agc_rrrf_unlock` — Unlock agc object, and allow amplitude correction to resume.


<a id="family-dsp-compand"></a>
### μ-law compression and expansion

- `audio\dsp\compress_cf_mulaw`
- `audio\dsp\compress_mulaw`
- `audio\dsp\expand_cf_mulaw`
- `audio\dsp\expand_mulaw`


<a id="family-dsp-polynomial"></a>
### Polynomials

- `audio\dsp\poly_expandbinomial` — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\poly_expandbinomial_pm` — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\poly_expandroots`
- `audio\dsp\poly_expandroots2`
- `audio\dsp\polyc_expandbinomial` — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\polyc_expandbinomial_pm` — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\polyc_expandroots`
- `audio\dsp\polyc_expandroots2`
- `audio\dsp\polycf_expandbinomial` — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\polycf_expandbinomial_pm` — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\polycf_expandroots`
- `audio\dsp\polycf_expandroots2`
- `audio\dsp\polyf_expandbinomial` — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\polyf_expandbinomial_pm` — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- `audio\dsp\polyf_expandroots`
- `audio\dsp\polyf_expandroots2`


<a id="family-dsp-smatrix"></a>
### Sparse matrices

- `audio\dsp\smatrixb_print_expanded` — Print sparse matrix in expanded form to stdout
- `audio\dsp\smatrixf_print_expanded` — Print sparse matrix in expanded form to stdout
- `audio\dsp\smatrixi_print_expanded` — Print sparse matrix in expanded form to stdout


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
