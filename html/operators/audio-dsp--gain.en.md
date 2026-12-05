# Gain and automatic gain control

Gain and automatic gain control — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

AGC estimates the input level and adjusts gain. Set its response parameters before supplying samples or blocks. Level estimates, squelch state and current gain can be read from the same object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-gain"></a>
## Gain and automatic gain control


<a id="family-dsp-agc"></a>
### Automatic gain control

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_bt` | Gain-control loop bandwidth–time constant. |
| `_gain`, `_scale`, `_x2` | Linear gain, output scale and input-level estimate. |
| `_rssi`, `_thresh` | RSSI and squelch threshold in dB. |
| `_timeout` | Sample count before the squelch timeout. |

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21519) — Copy object including all internal objects and state
- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21531) — Create automatic gain control object.
- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21542) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21554) — Execute automatic gain control on an single input sample
- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21568) — Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.
- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21583) — Get the agc object's loop filter bandwidth.
- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21595) — Get the gain value currently being applied to the input signal (linear).
- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21607)
- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21619) — Get the output scaling applied to each sample (linear).
- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21631) — Get the input signal's estimated energy level, relative to unity.
- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21643) — Estimate signal level and initialize internal gain on an input array.
- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21657) — Get lock state of agc object
- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21669)
- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21681) — Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.
- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21693) — Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.
- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21705) — Set loop filter bandwidth: attack/release time.
- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21718) — Set the agc object's internal gain by specifying an explicit linear value.
- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21731) — Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.
- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21744) — Set the agc object's output scaling (linear).
- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21757) — Set the agc object's estimate of the input signal by specifying an explicit linear value.
- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21770)
- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21782)
- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21794) — Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)
- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21806) — Get squelch threshold (value in dB)
- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21818) — Get squelch timeout (number of samples)
- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21830)
- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21842) — Set threshold for enabling/disabling squelch.
- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21855) — Set timeout before enabling squelch.
- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21868) — Unlock agc object, and allow amplitude correction to resume.
- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21880) — Copy object including all internal objects and state
- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21892) — Create automatic gain control object.
- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21903) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21915) — Execute automatic gain control on an single input sample
- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21929) — Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.
- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21944) — Get the agc object's loop filter bandwidth.
- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21956) — Get the gain value currently being applied to the input signal (linear).
- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21968)
- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21980) — Get the output scaling applied to each sample (linear).
- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L21992) — Get the input signal's estimated energy level, relative to unity.
- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22004) — Estimate signal level and initialize internal gain on an input array.
- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22018) — Get lock state of agc object
- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22030)
- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22042) — Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.
- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22054) — Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.
- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22066) — Set loop filter bandwidth: attack/release time.
- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22079) — Set the agc object's internal gain by specifying an explicit linear value.
- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22092) — Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.
- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22105) — Set the agc object's output scaling (linear).
- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22118) — Set the agc object's estimate of the input signal by specifying an explicit linear value.
- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22131)
- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22143)
- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22155) — Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)
- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22167) — Get squelch threshold (value in dB)
- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22179) — Get squelch timeout (number of samples)
- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22191)
- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22203) — Set threshold for enabling/disabling squelch.
- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22216) — Set timeout before enabling squelch.
- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22229) — Unlock agc object, and allow amplitude correction to resume.


<a id="family-dsp-compand"></a>
### μ-law compression and expansion

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y` | Input value and complex-result destination; real-valued forms return the result by value. |
| `_mu` | Compander parameter μ controlling compression/expansion nonlinearity. |

- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24471)
- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24485)
- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27294)
- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27308)


<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_m`, `_k` | Number of factors used to construct the polynomial. For `(1+x)^_m(1−x)^_k`, degree is `_m+_k`. |
| `_r`, `_a`, `_b` | Roots or coefficients of factors `x×_b[i]−_a[i]`. |
| `_p` | Output coefficients in ascending powers; their count is one greater than the polynomial degree. |

- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44156) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44169) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44183)
- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44197)
- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44360) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44373) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44387)
- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44401)
- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44564) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44577) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44591)
- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44605)
- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44768) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44781) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44795)
- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44809)


<a id="family-dsp-smatrix"></a>
### Sparse matrices

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49105) — Print sparse matrix in expanded form to stdout
- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49332) — Print sparse matrix in expanded form to stdout
- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49545) — Print sparse matrix in expanded form to stdout


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
