# Gain and automatic gain control

Gain and automatic gain control — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-gain"></a>
## Gain and automatic gain control

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L438) — Copy object including all internal objects and state
- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L439) — Create automatic gain control object.
- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L440) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L441) — Execute automatic gain control on an single input sample
- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L442) — Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.
- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L443) — Get the agc object's loop filter bandwidth.
- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L444) — Get the gain value currently being applied to the input signal (linear).
- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L445)
- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L446) — Get the output scaling applied to each sample (linear).
- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L447) — Get the input signal's estimated energy level, relative to unity.
- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L448) — Estimate signal level and initialize internal gain on an input array.
- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L449) — Get lock state of agc object
- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L450)
- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L451) — Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.
- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L452) — Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.
- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L453) — Set loop filter bandwidth: attack/release time.
- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L454) — Set the agc object's internal gain by specifying an explicit linear value.
- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L455) — Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.
- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L456) — Set the agc object's output scaling (linear).
- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L457) — Set the agc object's estimate of the input signal by specifying an explicit linear value.
- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L458)
- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L459)
- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L460) — Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)
- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L461) — Get squelch threshold (value in dB)
- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L462) — Get squelch timeout (number of samples)
- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L463)
- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L464) — Set threshold for enabling/disabling squelch.
- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L465) — Set timeout before enabling squelch.
- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L466) — Unlock agc object, and allow amplitude correction to resume.
- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L467) — Copy object including all internal objects and state
- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L468) — Create automatic gain control object.
- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L469) — Destroy object, freeing all internally-allocated memory.
- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L470) — Execute automatic gain control on an single input sample
- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L471) — Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.
- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L472) — Get the agc object's loop filter bandwidth.
- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L473) — Get the gain value currently being applied to the input signal (linear).
- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L474)
- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L475) — Get the output scaling applied to each sample (linear).
- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L476) — Get the input signal's estimated energy level, relative to unity.
- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L477) — Estimate signal level and initialize internal gain on an input array.
- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L478) — Get lock state of agc object
- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L479)
- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L480) — Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.
- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L481) — Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.
- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L482) — Set loop filter bandwidth: attack/release time.
- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L483) — Set the agc object's internal gain by specifying an explicit linear value.
- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L484) — Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.
- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L485) — Set the agc object's output scaling (linear).
- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L486) — Set the agc object's estimate of the input signal by specifying an explicit linear value.
- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L487)
- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L488)
- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L489) — Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)
- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L490) — Get squelch threshold (value in dB)
- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L491) — Get squelch timeout (number of samples)
- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L492)
- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L493) — Set threshold for enabling/disabling squelch.
- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L494) — Set timeout before enabling squelch.
- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L495) — Unlock agc object, and allow amplitude correction to resume.
- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L669)
- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L670)
- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L886)
- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L887)
- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2168) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2169) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2170)
- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2171)
- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2182) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2183) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2184)
- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2185)
- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2196) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2197) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2198)
- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2199)
- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2210) — Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2211) — Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \)
- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2212)
- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2213)
- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2542) — Print sparse matrix in expanded form to stdout
- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2559) — Print sparse matrix in expanded form to stdout
- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2575) — Print sparse matrix in expanded form to stdout

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
