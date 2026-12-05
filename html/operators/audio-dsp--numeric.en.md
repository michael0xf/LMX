# Numeric and special functions

Numeric and special functions — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Numeric methods evaluate special functions, polynomials and supporting quantities for signal processing. Arguments are explicit; coefficients and valid domains belong to each particular function.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-numeric"></a>
## Numeric and special functions


<a id="family-dsp-special"></a>
### Special functions

| Arguments | Meaning and use |
| --- | --- |
| `_z`, `_alpha`, `_beta`, `_nu`, `_n` | Argument and order parameters of special functions: Gamma, Bessel and related functions. |
| `_q`, `q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_level`, `_callback`, `_context`, `_config`, `_fid` | Log settings: message threshold, callback with user data, configuration or output stream. |
| `_i`, `_wlen` | Index and window length for auxiliary window functions. |

- [`audio\dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L47292) — ln(I_v(z)) : log Modified Bessel function of the first kind
- [`audio\dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L47222)
- [`audio\dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L47221)
- [`audio\dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L47220)
- [`audio\dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L47219)
- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L47210)
- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L47211)
- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L47212)
- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L47268)
- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L47280) — n-dimensional inverse Gauss utility function (minimum at _v = {0,0,0...}
- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L47293)
- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47294) — ln( gamma(z,alpha) ) : lower incomplete gamma function
- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47295) — ln( Gamma(z,alpha) ) : upper incomplete gamma function
- [`audio\dsp\liquid_log`](../../docs/core_catalog/bindings/audio.lm2#L47296) — append a log message to the logger
- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L47297) — add callback with context
- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L47298) — add file pointer for which to append logs; use :api:`liquid_logger_close_file` to cease appending to the file
- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L47299) — open file for appending logs, returning pointer to file handle (or NULL upon error); use :api:`liquid_logger_close_file` to cease appending to the file
- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L47300) — close file and remove from callback list
- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/bindings/audio.lm2#L47301) — create logger object with default parameters
- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47302) — destroy logger object, freeing all internal memory
- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L47303)
- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L47304) — get logging level for main display
- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L47305) — get the number of callbacks currently used
- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L47306) — get the number of "debug" log events
- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L47307) — get the number of "error" log events
- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L47308) — get the total number of log events
- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L47309) — get the number of "fatal" log events
- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L47310) — get the number of "info" log events
- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L47311) — get the number of "trace" log events
- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L47312) — get the number of "warning" log events
- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L47313) — print logger information to stdout
- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L47314) — reset internal logger object counters, reset level, clear callbacks
- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L47315) — set output display configuration
- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L47316) — Configure the logging object based on string.
- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L47317)
- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L47318) — add lock function with context
- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47319)
- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L47368)
- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L47375)
- [`audio\dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L48116) — sin(pi x) / (pi x)
- [`audio\dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L48391)


<a id="family-dsp-phase"></a>
### Phase, scale and units

| Arguments | Meaning and use |
| --- | --- |
| `_theta`, `_n` | Array of `_n` phases in radians; `unwrap` modifies it in place to remove 2π jumps. |
| `_v`, `_val`, `_unit`, `_scale` | Value to express with a scale factor; `_unit`/`_scale` receive the selected unit and scale. |

- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L47227) — convert a raw value into a metric-scaled magnitude and return the unit prefix, example: 0.01397 -> 13.97 with unit 'm'
- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47271) — get scale for constant, particularly for plotting purposes
- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L47373) — unwrap phase of array (basic)
- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L47374) — unwrap phase of array (advanced)


<a id="family-dsp-integer"></a>
### Integer supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Integer arguments for factorization, modular exponentiation, primality or bit operations. |
| `_factors`, `_num_factors` | Array of factors found and destination for their count. |

- [`audio\dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L47238) — compute number's prime factors
- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L47239)
- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L47269) — compute greatest common divisor between to integers \(p\) and \(q\)
- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L47281) — is number prime?
- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L47328) — compute c = base^exp (mod n)
- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L47331)
- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L47332) — next power of 2 : y = ceil(log2(_x))
- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L47336) — find smallest primitive root of _n
- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L47337) — find smallest primitive root of _n, assuming _n is prime
- [`audio\dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L47367) — Euler's totient function
- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L47369) — compute number's unique prime factors


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
