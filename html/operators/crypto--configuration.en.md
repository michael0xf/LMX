# Configuration and diagnostics

Configuration and diagnostics — the Apache APR-util, libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Initialize the cryptographic library and its randomness sources, then query versions, capabilities and error messages. Capability checks help select an available algorithm variant.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L105) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-configuration"></a>
## Configuration and diagnostics

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`f` is the APR crypto context to clean up; `driver` is the crypto driver to shut down.

- [`crypto\crypto_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L27566) — Clean encryption / decryption context.
- [`crypto\crypto_shutdown`](../../docs/core_catalog/bindings/crypto.lm2#L28013) — Shutdown the crypto library.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Meaning and use |
| --- | --- |
| `f`, `driver`, `params`, `pool`, `result` | Crypto driver, its parameters and APR pool. `make` creates `f`; `error` reads an existing `f` and returns error details through `result`. |
| `buffer`, `size`, `buflen`, `errnum`, `error_code`, `high`, `low`, `file`, `line` | `crypto_clear` registers wiping of `size` bytes in `buffer` when the pool is cleaned up; `strerror` writes the `errnum` description into capacity `buflen`. `high/low` are error-code parts, and `file/line` identify the error location. |
| `buf`, `buf_len` | Seed buffer and byte length: read fills the buffer; write reads it. |
| `tt`, `tm_buf` | Epoch time in seconds and output UTC calendar fields. |
| `s`, `n`, `fmt`, `arg`, `varargs` | Output string, byte capacity, format and substituted values. |
| `location`, `methods`, `ctx` | Secure-key location and driver method table; `ctx` is platform state to tear down. |

- [`crypto\crypto_clear`](../../docs/core_catalog/bindings/crypto.lm2#L27567) — Zero out the buffer provided when the pool is cleaned up.
- [`crypto\crypto_error`](../../docs/core_catalog/bindings/crypto.lm2#L27654) — Get the result of the last operation on a context.
- [`crypto\crypto_make`](../../docs/core_catalog/bindings/crypto.lm2#L27811) — Create a context for supporting encryption.
- [`crypto\mbedtls_error_add`](../../docs/core_catalog/bindings/crypto.lm2#L28458) — Combines a high-level and low-level error code together.
- [`crypto\mbedtls_high_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L28470) — Translate the high-level part of an Mbed TLS error code into a string representation.
- [`crypto\mbedtls_low_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L28506) — Translate the low-level part of an Mbed TLS error code into a string representation.
- [`crypto\mbedtls_ms_time`](../../docs/core_catalog/bindings/crypto.lm2#L28597) — Get time in milliseconds.
- [`crypto\mbedtls_platform_gmtime_r`](../../docs/core_catalog/bindings/crypto.lm2#L28683) — Platform-specific implementation of gmtime_r()
- [`crypto\mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/bindings/crypto.lm2#L28694)
- [`crypto\mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/bindings/crypto.lm2#L28695)
- [`crypto\mbedtls_platform_teardown`](../../docs/core_catalog/bindings/crypto.lm2#L28696) — This function performs any platform teardown operations.
- [`crypto\mbedtls_platform_win32_snprintf`](../../docs/core_catalog/bindings/crypto.lm2#L28697)
- [`crypto\mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L28698)
- [`crypto\mbedtls_strerror`](../../docs/core_catalog/bindings/crypto.lm2#L28792) — Translate an Mbed TLS error code into a string representation.
- [`crypto\psa_register_se_driver`](../../docs/core_catalog/bindings/crypto.lm2#L28936) — Register an external cryptoprocessor (secure element) driver.
- [`crypto\misuse`](../../docs/core_catalog/bindings/crypto.lm2#L28808)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Meaning and use |
| --- | --- |
| `driver`, `name`, `params`, `result`, `pool` | `driver_name` reads a driver. `get_driver` selects one by `name` and `params`, outputs it through `driver` and error details through `result`; storage belongs to `pool`. |
| `data`, `val`, `reset` | Timer state: `get_timer` returns milliseconds and restarts timing when `reset` is set; `get_delay` returns status −1/0/1/2, while `get_final_delay` returns the configured final delay in milliseconds. |
| `feature`, `string` | `feature` names the feature to check. `string` receives the version: at least 9 bytes for the short form or 18 for the full form. |

`runtime_has_*`, `version_get_number` and `interruptible_get_max_ops` take no arguments and return the corresponding environment property.

- [`crypto\crypto_driver_name`](../../docs/core_catalog/bindings/crypto.lm2#L27635) — Return the name of the driver.
- [`crypto\crypto_get_driver`](../../docs/core_catalog/bindings/crypto.lm2#L27686) — Get the driver struct for a name
- [`crypto\mbedtls_timing_get_delay`](../../docs/core_catalog/bindings/crypto.lm2#L28798) — Get the status of delays (Memory helper: number of delays passed.)
- [`crypto\mbedtls_timing_get_final_delay`](../../docs/core_catalog/bindings/crypto.lm2#L28799) — Get the final timing delay
- [`crypto\mbedtls_timing_get_timer`](../../docs/core_catalog/bindings/crypto.lm2#L28800)
- [`crypto\mbedtls_version_check_feature`](../../docs/core_catalog/bindings/crypto.lm2#L28802) — Check if support for a feature was compiled into this Mbed TLS binary.
- [`crypto\mbedtls_version_get_number`](../../docs/core_catalog/bindings/crypto.lm2#L28803) — Get the version number.
- [`crypto\mbedtls_version_get_string`](../../docs/core_catalog/bindings/crypto.lm2#L28804) — Get the version string ("x.y.z").
- [`crypto\mbedtls_version_get_string_full`](../../docs/core_catalog/bindings/crypto.lm2#L28805) — Get the full version string ("Mbed TLS x.y.z").
- [`crypto\psa_interruptible_get_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L28881) — Get the maximum number of ops allowed to be executed by an interruptible function in a single call.
- [`crypto\runtime_has_armcrypto`](../../docs/core_catalog/bindings/crypto.lm2#L28962)
- [`crypto\runtime_has_avx`](../../docs/core_catalog/bindings/crypto.lm2#L28963)
- [`crypto\runtime_has_avx2`](../../docs/core_catalog/bindings/crypto.lm2#L28964)
- [`crypto\runtime_has_avx512f`](../../docs/core_catalog/bindings/crypto.lm2#L28965)
- [`crypto\runtime_has_neon`](../../docs/core_catalog/bindings/crypto.lm2#L28966)
- [`crypto\runtime_has_pclmul`](../../docs/core_catalog/bindings/crypto.lm2#L28967)
- [`crypto\runtime_has_rdrand`](../../docs/core_catalog/bindings/crypto.lm2#L28968)
- [`crypto\runtime_has_sse2`](../../docs/core_catalog/bindings/crypto.lm2#L28969)
- [`crypto\runtime_has_sse3`](../../docs/core_catalog/bindings/crypto.lm2#L28970)
- [`crypto\runtime_has_sse41`](../../docs/core_catalog/bindings/crypto.lm2#L28971)
- [`crypto\runtime_has_ssse3`](../../docs/core_catalog/bindings/crypto.lm2#L28972)

<a id="example-capi_b30b8cb798a1ae9c"></a>
#### Example: `crypto\mbedtls_version_get_number`

Read the pinned encoded Mbed TLS version.

**Checked values**

| Inputs | Result |
| --- | --- |
| No arguments | `50726656` |

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: crypto\mbedtls_version_get_number()
```

The example check expects: `50726656`.

[LMX example](../../docs/core_catalog/bindings/base_mbedtls.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/base_mbedtls.help.lmx#L58)


### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`pool` owns APR crypto initialization state. Psa_crypto_init and sodium_init take no arguments.

- [`crypto\crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L27714)
- [`crypto\psa_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L28852)
- [`crypto\init`](../../docs/core_catalog/bindings/crypto.lm2#L28159)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Meaning and use |
| --- | --- |
| `exit_func`, `fprintf_func`, `printf_func`, `setbuf_func`, `snprintf_func`, `vsnprintf_func`, `time_func` | Functions Mbed TLS uses for exit, formatted output, stream buffering and time. |
| `nv_seed_read_func`, `nv_seed_write_func` | Functions to read/write the seed in persistent storage. |
| `mutex_init`, `mutex_free`, `mutex_lock`, `mutex_unlock` | Matching mutex initialization, release, lock and unlock functions. |
| `data`, `int_ms`, `fin_ms` | Timer state and intermediate/final delays in milliseconds. `fin_ms = 0` cancels the timer. |
| `threshold`, `max_ops` | Diagnostic threshold; `max_ops` limits work between resumptions of an interruptible PSA operation. |
| `ctx`, `handler` | Platform state to initialize and sodium callback for critical API misuse. |

- [`crypto\mbedtls_debug_set_threshold`](../../docs/core_catalog/bindings/crypto.lm2#L28325) — Set the threshold error level to handle globally all debug output.
- [`crypto\mbedtls_platform_set_exit`](../../docs/core_catalog/bindings/crypto.lm2#L28685)
- [`crypto\mbedtls_platform_set_fprintf`](../../docs/core_catalog/bindings/crypto.lm2#L28686)
- [`crypto\mbedtls_platform_set_nv_seed`](../../docs/core_catalog/bindings/crypto.lm2#L28687) — This function allows configuring custom seed file writing and reading functions.
- [`crypto\mbedtls_platform_set_printf`](../../docs/core_catalog/bindings/crypto.lm2#L28688)
- [`crypto\mbedtls_platform_set_setbuf`](../../docs/core_catalog/bindings/crypto.lm2#L28689)
- [`crypto\mbedtls_platform_set_snprintf`](../../docs/core_catalog/bindings/crypto.lm2#L28690)
- [`crypto\mbedtls_platform_set_time`](../../docs/core_catalog/bindings/crypto.lm2#L28691)
- [`crypto\mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L28692)
- [`crypto\mbedtls_platform_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28693) — This function performs any platform-specific initialization operations.
- [`crypto\mbedtls_threading_set_alt`](../../docs/core_catalog/bindings/crypto.lm2#L28797)
- [`crypto\mbedtls_timing_set_delay`](../../docs/core_catalog/bindings/crypto.lm2#L28801) — Set a pair of delays to watch (See mbedtls_timing_get_delay().)
- [`crypto\psa_interruptible_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L28882) — Set the maximum number of ops allowed to be executed by an interruptible function in a single call.
- [`crypto\set_misuse_handler`](../../docs/core_catalog/bindings/crypto.lm2#L28973)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
