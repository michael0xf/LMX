# Memory and secret clearing

Memory and secret clearing — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-memory"></a>
## Memory and secret clearing

- [`crypto\apr_crypto_block_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L218) — Clean encryption / decryption context.
- [`crypto\apr_crypto_block_decrypt`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L219) — Decrypt data provided by in, write it to out.
- [`crypto\apr_crypto_block_decrypt_finish`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L220) — Decrypt final data block, write it to out.
- [`crypto\apr_crypto_block_decrypt_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L221) — Initialise a context for decrypting arbitrary data using the given key.
- [`crypto\apr_crypto_block_encrypt`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L222) — Encrypt data provided by in, write it to out.
- [`crypto\apr_crypto_block_encrypt_finish`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L223) — Encrypt final data block, write it to out.
- [`crypto\apr_crypto_block_encrypt_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L224) — Initialise a context for encrypting arbitrary data using the given key.
- [`crypto\apr_crypto_equals`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L228) — Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.
- [`crypto\apr_crypto_memzero`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L236) — Always zero out the buffer provided, without being optimized out by the compiler.
- [`crypto\crypto_verify16`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L95)
- [`crypto\crypto_verify32`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L96)
- [`crypto\crypto_verify64`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L97)
- [`crypto\crypto_verify_16`](../../docs/core_catalog/catalog/base_libsodium.lmx#L765)
- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L766)
- [`crypto\crypto_verify_32`](../../docs/core_catalog/catalog/base_libsodium.lmx#L767)
- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L768)
- [`crypto\crypto_verify_64`](../../docs/core_catalog/catalog/base_libsodium.lmx#L769)
- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L770)
- [`crypto\crypto_wipe`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L98)
- [`crypto\mbedtls_calloc`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L434)
- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L516) — Constant-time buffer comparison without branches.
- [`crypto\mbedtls_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L681)
- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L766) — Get the number of alloc/free so far.
- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L767) — Get the current heap usage
- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L768) — Free the mutex for thread-safety and clear remaining memory
- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L769) — Initialize use of stack-based memory allocator.
- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L770) — Get the peak heap usage so far
- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L771)
- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L772)
- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L773) — Print out the status of the allocated memory (primarily for use after a program should have de-allocated all memory) Prints out a list of 'still allocated' blocks and their stack trace if MBEDTLS_MEMORY_BACKTRACE is defined.
- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L774) — Verifies that all headers in the memory buffer are correct and contain sane values.
- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L775) — Determine when the allocator should automatically verify the state of the entire chain of headers / meta-data. (Default: MBEDTLS_MEMORY_VERIFY_NONE)
- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L935)
- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L950) — Securely zeroize a buffer
- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L959)
- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1244)
- [`crypto\sodium_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L815)
- [`crypto\sodium_allocarray`](../../docs/core_catalog/catalog/base_libsodium.lmx#L816)
- [`crypto\sodium_compare`](../../docs/core_catalog/catalog/base_libsodium.lmx#L823) — sodium_compare() returns -1 if b1_ < b2_, 1 if b1_ > b2_ and 0 if b1_ == b2_ It is suitable for lexicographical comparisons, or to compare nonces and counters stored in little-endian format.
- [`crypto\sodium_free`](../../docs/core_catalog/catalog/base_libsodium.lmx#L824)
- [`crypto\sodium_increment`](../../docs/core_catalog/catalog/base_libsodium.lmx#L826)
- [`crypto\sodium_is_zero`](../../docs/core_catalog/catalog/base_libsodium.lmx#L829)
- [`crypto\sodium_malloc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L830)
- [`crypto\sodium_memcmp`](../../docs/core_catalog/catalog/base_libsodium.lmx#L831)
- [`crypto\sodium_memzero`](../../docs/core_catalog/catalog/base_libsodium.lmx#L832)
- [`crypto\sodium_mlock`](../../docs/core_catalog/catalog/base_libsodium.lmx#L834)
- [`crypto\sodium_mprotect_noaccess`](../../docs/core_catalog/catalog/base_libsodium.lmx#L835)
- [`crypto\sodium_mprotect_readonly`](../../docs/core_catalog/catalog/base_libsodium.lmx#L836)
- [`crypto\sodium_mprotect_readwrite`](../../docs/core_catalog/catalog/base_libsodium.lmx#L837)
- [`crypto\sodium_munlock`](../../docs/core_catalog/catalog/base_libsodium.lmx#L838)
- [`crypto\sodium_pad`](../../docs/core_catalog/catalog/base_libsodium.lmx#L839)
- [`crypto\sodium_stackzero`](../../docs/core_catalog/catalog/base_libsodium.lmx#L853)
- [`crypto\sodium_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L854)
- [`crypto\sodium_unpad`](../../docs/core_catalog/catalog/base_libsodium.lmx#L855)

<a id="example-capi_4413cc7f1b85b981"></a>
### Example: `crypto\crypto_verify16`

Compare two 16-byte values differing in one byte and check the mismatch result -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_monocypher\capi_4413cc7f1b85b981(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | A readable 16-byte all-zero array. |
| `arg_b` | A readable 16-byte array whose first byte is 1 and whose remaining bytes are zero. |

Conditions of this example:

- Both regions contain at least 16 readable bytes; no C-string terminator semantics apply.
- Both inputs are borrowed read-only; the comparison retains no pointer.

The example check expects: `-1`.

[Example and result check](../../docs/core_catalog/bindings/systems_monocypher.help.lmx)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
