# Configuration and diagnostics

Configuration and diagnostics — the Apache APR-util, libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

Initialize the cryptographic library and its randomness sources, then query versions, capabilities and error messages. Capability checks help select an available algorithm variant.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-configuration"></a>
## Configuration and diagnostics

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `crypto\apr_crypto_cleanup` — Clean encryption / decryption context.
- `crypto\apr_crypto_shutdown` — Shutdown the crypto library.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `crypto\apr_crypto_clear` — Zero out the buffer provided when the pool is cleaned up.
- `crypto\apr_crypto_error` — Get the result of the last operation on a context.
- `crypto\apr_crypto_make` — Create a context for supporting encryption.
- `crypto\mbedtls_error_add` — Combines a high-level and low-level error code together.
- `crypto\mbedtls_high_level_strerr` — Translate the high-level part of an Mbed TLS error code into a string representation.
- `crypto\mbedtls_low_level_strerr` — Translate the low-level part of an Mbed TLS error code into a string representation.
- `crypto\mbedtls_ms_time` — Get time in milliseconds.
- `crypto\mbedtls_platform_gmtime_r` — Platform-specific implementation of gmtime_r()
- `crypto\mbedtls_platform_std_nv_seed_read`
- `crypto\mbedtls_platform_std_nv_seed_write`
- `crypto\mbedtls_platform_teardown` — This function performs any platform teardown operations.
- `crypto\mbedtls_platform_win32_snprintf`
- `crypto\mbedtls_platform_win32_vsnprintf`
- `crypto\mbedtls_strerror` — Translate an Mbed TLS error code into a string representation.
- `crypto\psa_register_se_driver` — Register an external cryptoprocessor (secure element) driver.
- `crypto\sodium_misuse`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `crypto\apr_crypto_driver_name` — Return the name of the driver.
- `crypto\apr_crypto_get_driver` — Get the driver struct for a name
- `crypto\mbedtls_timing_get_delay` — Get the status of delays (Memory helper: number of delays passed.)
- `crypto\mbedtls_timing_get_final_delay` — Get the final timing delay
- `crypto\mbedtls_timing_get_timer`
- `crypto\mbedtls_version_check_feature` — Check if support for a feature was compiled into this Mbed TLS binary.
- `crypto\mbedtls_version_get_number` — Get the version number.
- `crypto\mbedtls_version_get_string` — Get the version string ("x.y.z").
- `crypto\mbedtls_version_get_string_full` — Get the full version string ("Mbed TLS x.y.z").
- `crypto\psa_interruptible_get_max_ops` — Get the maximum number of ops allowed to be executed by an interruptible function in a single call.
- `crypto\sodium_runtime_has_armcrypto`
- `crypto\sodium_runtime_has_avx`
- `crypto\sodium_runtime_has_avx2`
- `crypto\sodium_runtime_has_avx512f`
- `crypto\sodium_runtime_has_neon`
- `crypto\sodium_runtime_has_pclmul`
- `crypto\sodium_runtime_has_rdrand`
- `crypto\sodium_runtime_has_sse2`
- `crypto\sodium_runtime_has_sse3`
- `crypto\sodium_runtime_has_sse41`
- `crypto\sodium_runtime_has_ssse3`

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
            return: C99Direct_capi_b30b8cb798a1ae9c\invoke()
```

The example check expects: `50726656`.

[LMX example](../../docs/core_catalog/bindings/base_mbedtls.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/base_mbedtls.help.lmx#L56)


### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `crypto\apr_crypto_init`
- `crypto\psa_crypto_init`
- `crypto\sodium_init`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `crypto\mbedtls_debug_set_threshold` — Set the threshold error level to handle globally all debug output.
- `crypto\mbedtls_platform_set_exit`
- `crypto\mbedtls_platform_set_fprintf`
- `crypto\mbedtls_platform_set_nv_seed` — This function allows configuring custom seed file writing and reading functions.
- `crypto\mbedtls_platform_set_printf`
- `crypto\mbedtls_platform_set_setbuf`
- `crypto\mbedtls_platform_set_snprintf`
- `crypto\mbedtls_platform_set_time`
- `crypto\mbedtls_platform_set_vsnprintf`
- `crypto\mbedtls_platform_setup` — This function performs any platform-specific initialization operations.
- `crypto\mbedtls_threading_set_alt`
- `crypto\mbedtls_timing_set_delay` — Set a pair of delays to watch (See mbedtls_timing_get_delay().)
- `crypto\psa_interruptible_set_max_ops` — Set the maximum number of ops allowed to be executed by an interruptible function in a single call.
- `crypto\sodium_set_misuse_handler`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
