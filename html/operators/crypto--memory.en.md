# Memory and secret clearing

Memory and secret clearing — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

Secret data needs a controlled lifetime: allocation, access protection and clearing before release. Separate functions compare byte sequences and perform supporting operations on them.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-memory"></a>
## Memory and secret clearing

### Byte comparison and operations

Functions take an input length or define one in their contract; comparisons concern the supplied bytes.

- `crypto\apr_crypto_equals` — Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.
- `crypto\crypto_verify16`
- `crypto\crypto_verify32`
- `crypto\crypto_verify64`
- `crypto\crypto_verify_16`
- `crypto\crypto_verify_16_bytes`
- `crypto\crypto_verify_32`
- `crypto\crypto_verify_32_bytes`
- `crypto\crypto_verify_64`
- `crypto\crypto_verify_64_bytes`
- `crypto\crypto_wipe`
- `crypto\mbedtls_calloc`
- `crypto\mbedtls_ct_memcmp` — Constant-time buffer comparison without branches.
- `crypto\mbedtls_memory_buffer_alloc_count_get` — Get the number of alloc/free so far.
- `crypto\mbedtls_memory_buffer_alloc_cur_get` — Get the current heap usage
- `crypto\mbedtls_memory_buffer_alloc_init` — Initialize use of stack-based memory allocator.
- `crypto\mbedtls_memory_buffer_alloc_max_get` — Get the peak heap usage so far
- `crypto\mbedtls_memory_buffer_alloc_max_reset`
- `crypto\mbedtls_memory_buffer_alloc_self_test`
- `crypto\mbedtls_memory_buffer_alloc_status` — Print out the status of the allocated memory (primarily for use after a program should have de-allocated all memory) Prints out a list of 'still allocated' blocks and their stack trace if MBEDTLS_MEMORY_BACKTRACE is defined.
- `crypto\mbedtls_memory_buffer_alloc_verify` — Verifies that all headers in the memory buffer are correct and contain sane values.
- `crypto\mbedtls_memory_buffer_set_verify` — Determine when the allocator should automatically verify the state of the entire chain of headers / meta-data. (Default: MBEDTLS_MEMORY_VERIFY_NONE)
- `crypto\mbedtls_platform_zeroize` — Securely zeroize a buffer
- `crypto\sodium_add`
- `crypto\sodium_compare` — sodium_compare() returns -1 if b1_ < b2_, 1 if b1_ > b2_ and 0 if b1_ == b2_ It is suitable for lexicographical comparisons, or to compare nonces and counters stored in little-endian format.
- `crypto\sodium_increment`
- `crypto\sodium_is_zero`
- `crypto\sodium_memcmp`
- `crypto\sodium_pad`
- `crypto\sodium_sub`
- `crypto\sodium_unpad`

<a id="example-capi_4413cc7f1b85b981"></a>
#### Example: `crypto\crypto_verify16`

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

[LMX example](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L65)


### Clearing secrets

Clearing removes a value from the specified buffer before reuse or release.

- `crypto\apr_crypto_memzero` — Always zero out the buffer provided, without being optimized out by the compiler.
- `crypto\sodium_memzero`
- `crypto\sodium_stackzero`

### Memory with access control

Operations allocate, lock and protect memory; release it after use of the data is complete.

- `crypto\mbedtls_free`
- `crypto\mbedtls_memory_buffer_alloc_free` — Free the mutex for thread-safety and clear remaining memory
- `crypto\mbedtls_platform_set_calloc_free`
- `crypto\mbedtls_psa_crypto_free`
- `crypto\mbedtls_threading_free_alt`
- `crypto\sodium_allocarray`
- `crypto\sodium_free`
- `crypto\sodium_malloc`
- `crypto\sodium_mlock`
- `crypto\sodium_mprotect_noaccess`
- `crypto\sodium_mprotect_readonly`
- `crypto\sodium_mprotect_readwrite`
- `crypto\sodium_munlock`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
