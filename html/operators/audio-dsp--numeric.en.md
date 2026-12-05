# Numeric and special functions

Numeric and special functions — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-numeric"></a>
## Numeric and special functions

- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1603)
- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1604)
- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1605)
- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1620) — convert a raw value into a metric-scaled magnitude and return the unit prefix, example: 0.01397 -> 13.97 with unit 'm'
- [`audio\dsp\liquid_factor`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1633) — compute number's prime factors
- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1634)
- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1663)
- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1664) — compute greatest common divisor between to integers \(p\) and \(q\)
- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1666) — get scale for constant, particularly for plotting purposes
- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1675) — n-dimensional inverse Gauss utility function (minimum at _v = {0,0,0...}
- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1676) — is number prime?
- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1688)
- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1689) — ln( gamma(z,alpha) ) : lower incomplete gamma function
- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1690) — ln( Gamma(z,alpha) ) : upper incomplete gamma function
- [`audio\dsp\liquid_log`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1692) — append a log message to the logger
- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1700) — add callback with context
- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1701) — add file pointer for which to append logs; use :api:`liquid_logger_close_file` to cease appending to the file
- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1702) — open file for appending logs, returning pointer to file handle (or NULL upon error); use :api:`liquid_logger_close_file` to cease appending to the file
- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1703) — close file and remove from callback list
- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1704) — create logger object with default parameters
- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1705) — destroy logger object, freeing all internal memory
- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1706)
- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1707) — get logging level for main display
- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1708) — get the number of callbacks currently used
- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1709) — get the number of "debug" log events
- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1710) — get the number of "error" log events
- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1711) — get the total number of log events
- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1712) — get the number of "fatal" log events
- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1713) — get the number of "info" log events
- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1714) — get the number of "trace" log events
- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1715) — get the number of "warning" log events
- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1716) — print logger information to stdout
- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1717) — reset internal logger object counters, reset level, clear callbacks
- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1718) — set output display configuration
- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1719) — Configure the logging object based on string.
- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1720)
- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1721) — add lock function with context
- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1722)
- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1731) — compute c = base^exp (mod n)
- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1734)
- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1735) — next power of 2 : y = ceil(log2(_x))
- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1739) — find smallest primitive root of _n
- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1740) — find smallest primitive root of _n, assuming _n is prime
- [`audio\dsp\liquid_totient`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1770) — Euler's totient function
- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1771)
- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1772) — compute number's unique prime factors
- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1776) — unwrap phase of array (basic)
- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1777) — unwrap phase of array (advanced)
- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1778)
- [`audio\dsp\sincf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2529) — sin(pi x) / (pi x)
- [`audio\dsp\triangular`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2804)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
