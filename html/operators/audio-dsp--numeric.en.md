# Numeric and special functions

Numeric and special functions — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

Numeric methods evaluate special functions, polynomials and supporting quantities for signal processing. Arguments are explicit; coefficients and valid domains belong to each particular function.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-numeric"></a>
## Numeric and special functions


<a id="family-dsp-special"></a>
### Special functions

- `audio\dsp\liquid_lnbesselif` — ln(I_v(z)) : log Modified Bessel function of the first kind
- `audio\dsp\liquid_besseljf`
- `audio\dsp\liquid_besselj0f`
- `audio\dsp\liquid_besselif`
- `audio\dsp\liquid_besseli0f`
- `audio\dsp\liquid_MarcumQ1f`
- `audio\dsp\liquid_MarcumQf`
- `audio\dsp\liquid_Qf`
- `audio\dsp\liquid_gammaf`
- `audio\dsp\liquid_invgauss` — n-dimensional inverse Gauss utility function (minimum at _v = {0,0,0...}
- `audio\dsp\liquid_lngammaf`
- `audio\dsp\liquid_lnlowergammaf` — ln( gamma(z,alpha) ) : lower incomplete gamma function
- `audio\dsp\liquid_lnuppergammaf` — ln( Gamma(z,alpha) ) : upper incomplete gamma function
- `audio\dsp\liquid_log` — append a log message to the logger
- `audio\dsp\liquid_logger_add_callback` — add callback with context
- `audio\dsp\liquid_logger_add_file` — add file pointer for which to append logs; use :api:`liquid_logger_close_file` to cease appending to the file
- `audio\dsp\liquid_logger_add_filename` — open file for appending logs, returning pointer to file handle (or NULL upon error); use :api:`liquid_logger_close_file` to cease appending to the file
- `audio\dsp\liquid_logger_close_file` — close file and remove from callback list
- `audio\dsp\liquid_logger_create` — create logger object with default parameters
- `audio\dsp\liquid_logger_destroy` — destroy logger object, freeing all internal memory
- `audio\dsp\liquid_logger_get_config`
- `audio\dsp\liquid_logger_get_level` — get logging level for main display
- `audio\dsp\liquid_logger_get_num_callbacks` — get the number of callbacks currently used
- `audio\dsp\liquid_logger_get_num_debug` — get the number of "debug" log events
- `audio\dsp\liquid_logger_get_num_error` — get the number of "error" log events
- `audio\dsp\liquid_logger_get_num_events` — get the total number of log events
- `audio\dsp\liquid_logger_get_num_fatal` — get the number of "fatal" log events
- `audio\dsp\liquid_logger_get_num_info` — get the number of "info" log events
- `audio\dsp\liquid_logger_get_num_trace` — get the number of "trace" log events
- `audio\dsp\liquid_logger_get_num_warn` — get the number of "warning" log events
- `audio\dsp\liquid_logger_print` — print logger information to stdout
- `audio\dsp\liquid_logger_reset` — reset internal logger object counters, reset level, clear callbacks
- `audio\dsp\liquid_logger_set_config` — set output display configuration
- `audio\dsp\liquid_logger_set_config_str` — Configure the logging object based on string.
- `audio\dsp\liquid_logger_set_level`
- `audio\dsp\liquid_logger_set_lock` — add lock function with context
- `audio\dsp\liquid_lowergammaf`
- `audio\dsp\liquid_triangular`
- `audio\dsp\liquid_uppergammaf`
- `audio\dsp\sincf` — sin(pi x) / (pi x)
- `audio\dsp\triangular`


<a id="family-dsp-phase"></a>
### Phase, scale and units

- `audio\dsp\liquid_convert_units` — convert a raw value into a metric-scaled magnitude and return the unit prefix, example: 0.01397 -> 13.97 with unit 'm'
- `audio\dsp\liquid_get_scale` — get scale for constant, particularly for plotting purposes
- `audio\dsp\liquid_unwrap_phase` — unwrap phase of array (basic)
- `audio\dsp\liquid_unwrap_phase2` — unwrap phase of array (advanced)


<a id="family-dsp-integer"></a>
### Integer supporting operations

- `audio\dsp\liquid_factor` — compute number's prime factors
- `audio\dsp\liquid_factorialf`
- `audio\dsp\liquid_gcd` — compute greatest common divisor between to integers \(p\) and \(q\)
- `audio\dsp\liquid_is_prime` — is number prime?
- `audio\dsp\liquid_modpow` — compute c = base^exp (mod n)
- `audio\dsp\liquid_nchoosek`
- `audio\dsp\liquid_nextpow2` — next power of 2 : y = ceil(log2(_x))
- `audio\dsp\liquid_primitive_root` — find smallest primitive root of _n
- `audio\dsp\liquid_primitive_root_prime` — find smallest primitive root of _n, assuming _n is prime
- `audio\dsp\liquid_totient` — Euler's totient function
- `audio\dsp\liquid_unique_factor` — compute number's unique prime factors


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
