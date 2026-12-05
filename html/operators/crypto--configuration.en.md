# Configuration and diagnostics

Configuration and diagnostics — the Apache APR-util, libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

<a id="purpose-configuration"></a>
## Configuration and diagnostics

- [`crypto\apr_crypto_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L225) — Clean encryption / decryption context.
- [`crypto\apr_crypto_clear`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L226) — Zero out the buffer provided when the pool is cleaned up.
- [`crypto\apr_crypto_driver_name`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L227) — Return the name of the driver.
- [`crypto\apr_crypto_error`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L229) — Get the result of the last operation on a context.
- [`crypto\apr_crypto_get_driver`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L232) — Get the driver struct for a name
- [`crypto\apr_crypto_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L233)
- [`crypto\apr_crypto_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L235) — Create a context for supporting encryption.
- [`crypto\apr_crypto_shutdown`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L238) — Shutdown the crypto library.
- [`crypto\mbedtls_debug_set_threshold`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L532) — Set the threshold error level to handle globally all debug output.
- [`crypto\mbedtls_error_add`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L677) — Combines a high-level and low-level error code together.
- [`crypto\mbedtls_high_level_strerr`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L692) — Translate the high-level part of an Mbed TLS error code into a string representation.
- [`crypto\mbedtls_low_level_strerr`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L729) — Translate the low-level part of an Mbed TLS error code into a string representation.
- [`crypto\mbedtls_ms_time`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L824) — Get time in milliseconds.
- [`crypto\mbedtls_platform_gmtime_r`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L934) — Platform-specific implementation of gmtime_r()
- [`crypto\mbedtls_platform_set_exit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L936)
- [`crypto\mbedtls_platform_set_fprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L937)
- [`crypto\mbedtls_platform_set_nv_seed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L938) — This function allows configuring custom seed file writing and reading functions.
- [`crypto\mbedtls_platform_set_printf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L939)
- [`crypto\mbedtls_platform_set_setbuf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L940)
- [`crypto\mbedtls_platform_set_snprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L941)
- [`crypto\mbedtls_platform_set_time`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L942)
- [`crypto\mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L943)
- [`crypto\mbedtls_platform_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L944) — This function performs any platform-specific initialization operations.
- [`crypto\mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L945)
- [`crypto\mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L946)
- [`crypto\mbedtls_platform_teardown`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L947) — This function performs any platform teardown operations.
- [`crypto\mbedtls_platform_win32_snprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L948)
- [`crypto\mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L949)
- [`crypto\mbedtls_strerror`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1239) — Translate an Mbed TLS error code into a string representation.
- [`crypto\mbedtls_threading_set_alt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1245)
- [`crypto\mbedtls_timing_get_delay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1247) — Get the status of delays (Memory helper: number of delays passed.)
- [`crypto\mbedtls_timing_get_final_delay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1248) — Get the final timing delay
- [`crypto\mbedtls_timing_get_timer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1249)
- [`crypto\mbedtls_timing_set_delay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1250) — Set a pair of delays to watch (See mbedtls_timing_get_delay().)
- [`crypto\mbedtls_version_check_feature`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1251) — Check if support for a feature was compiled into this Mbed TLS binary.
- [`crypto\mbedtls_version_get_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1252) — Get the version number.
- [`crypto\mbedtls_version_get_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1253) — Get the version string ("x.y.z").
- [`crypto\mbedtls_version_get_string_full`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1254) — Get the full version string ("Mbed TLS x.y.z").
- [`crypto\psa_crypto_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1373)
- [`crypto\psa_interruptible_get_max_ops`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1432) — Get the maximum number of ops allowed to be executed by an interruptible function in a single call.
- [`crypto\psa_interruptible_set_max_ops`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1433) — Set the maximum number of ops allowed to be executed by an interruptible function in a single call.
- [`crypto\psa_register_se_driver`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1487) — Register an external cryptoprocessor (secure element) driver.
- [`crypto\sodium_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L827)
- [`crypto\sodium_misuse`](../../docs/core_catalog/catalog/base_libsodium.lmx#L833)
- [`crypto\sodium_runtime_has_armcrypto`](../../docs/core_catalog/catalog/base_libsodium.lmx#L841)
- [`crypto\sodium_runtime_has_avx`](../../docs/core_catalog/catalog/base_libsodium.lmx#L842)
- [`crypto\sodium_runtime_has_avx2`](../../docs/core_catalog/catalog/base_libsodium.lmx#L843)
- [`crypto\sodium_runtime_has_avx512f`](../../docs/core_catalog/catalog/base_libsodium.lmx#L844)
- [`crypto\sodium_runtime_has_neon`](../../docs/core_catalog/catalog/base_libsodium.lmx#L845)
- [`crypto\sodium_runtime_has_pclmul`](../../docs/core_catalog/catalog/base_libsodium.lmx#L846)
- [`crypto\sodium_runtime_has_rdrand`](../../docs/core_catalog/catalog/base_libsodium.lmx#L847)
- [`crypto\sodium_runtime_has_sse2`](../../docs/core_catalog/catalog/base_libsodium.lmx#L848)
- [`crypto\sodium_runtime_has_sse3`](../../docs/core_catalog/catalog/base_libsodium.lmx#L849)
- [`crypto\sodium_runtime_has_sse41`](../../docs/core_catalog/catalog/base_libsodium.lmx#L850)
- [`crypto\sodium_runtime_has_ssse3`](../../docs/core_catalog/catalog/base_libsodium.lmx#L851)
- [`crypto\sodium_set_misuse_handler`](../../docs/core_catalog/catalog/base_libsodium.lmx#L852)

<a id="example-capi_b30b8cb798a1ae9c"></a>
### Example: `crypto\mbedtls_version_get_number`

Read the pinned encoded Mbed TLS version.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: C99Direct_capi_b30b8cb798a1ae9c\invoke()
```

The example check expects: `50726656`.

[Example and result check](../../docs/core_catalog/bindings/base_mbedtls.help.lmx)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
