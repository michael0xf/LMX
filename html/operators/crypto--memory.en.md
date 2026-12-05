# Memory and secret clearing

Memory and secret clearing — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `x`, `y`, `b1_`, `b2_`, `buf1`, `buf2` | Two input ranges to compare. `sodium_add/sub` updates `a` in place and reads `b`; integers use little-endian byte order. |
| `n`, `nlen`, `size`, `len` | Byte lengths; for `calloc`, `n` is an element count and `size` the bytes per element. For `increment/is_zero`, `n` is the integer buffer and `nlen` its length. verify16/32/64 variants read exactly 16/32/64 bytes. |
| `secret`, `buf` | Mutable memory to wipe or pad; `memory_buffer_alloc_init` uses `buf` as allocator storage. `unpad` only reads the buffer. |
| `blocksize`, `max_buflen`, `unpadded_buflen`, `padded_buflen`, `padded_buflen_p`, `unpadded_buflen_p` | Block size and buffer capacity in bytes; `pad` takes the original length and outputs the padded length, while `unpad` takes the padded length and outputs the original length. |
| `alloc_count`, `free_count`, `cur_blocks`, `max_blocks`, `cur_used`, `max_used` | Output statistics: allocation/free and block counts, current/peak used bytes. |
| `verify`, `verbose` | `verify` selects allocator verification mode; `verbose` enables self-test result output. |

- [`crypto\apr_crypto_equals`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3892) — Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.
- [`crypto\crypto_verify16`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1264)
- [`crypto\crypto_verify32`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1277)
- [`crypto\crypto_verify64`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1290)
- [`crypto\crypto_verify_16`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10872)
- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5612)
- [`crypto\crypto_verify_32`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10885)
- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5618)
- [`crypto\crypto_verify_64`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10898)
- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5624)
- [`crypto\crypto_wipe`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1303)
- [`crypto\mbedtls_calloc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10370)
- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11468) — Constant-time buffer comparison without branches.
- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14663) — Get the number of alloc/free so far.
- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14676) — Get the current heap usage
- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14689) — Initialize use of stack-based memory allocator.
- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14702) — Get the peak heap usage so far
- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9291)
- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9296)
- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9304) — Print out the status of the allocated memory (primarily for use after a program should have de-allocated all memory) Prints out a list of 'still allocated' blocks and their stack trace if MBEDTLS_MEMORY_BACKTRACE is defined.
- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9309) — Verifies that all headers in the memory buffer are correct and contain sane values.
- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9315) — Determine when the allocator should automatically verify the state of the entire chain of headers / meta-data. (Default: MBEDTLS_MEMORY_VERIFY_NONE)
- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16976) — Securely zeroize a buffer
- [`crypto\sodium_add`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11313)
- [`crypto\sodium_compare`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11404) — sodium_compare() returns -1 if b1_ < b2_, 1 if b1_ > b2_ and 0 if b1_ == b2_ It is suitable for lexicographical comparisons, or to compare nonces and counters stored in little-endian format.
- [`crypto\sodium_increment`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11448)
- [`crypto\sodium_is_zero`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11475)
- [`crypto\sodium_memcmp`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11500)
- [`crypto\sodium_pad`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11589)
- [`crypto\sodium_sub`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11617)
- [`crypto\sodium_unpad`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11631)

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

`buffer`/`pnt` is the span to clear, and `size`/`len` is its byte length. Sodium_stackzero takes only the number of stack bytes to clear.

- [`crypto\apr_crypto_memzero`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4003) — Always zero out the buffer provided, without being optimized out by the compiler.
- [`crypto\sodium_memzero`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11514)
- [`crypto\sodium_stackzero`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5787)

### Memory with access control

Operations allocate, lock and protect memory; release it after use of the data is complete.

| Arguments | Meaning and use |
| --- | --- |
| `ptr`, `addr`, `len` | Allocated block or protected-range address; `len` is the byte range for lock/unlock. `mprotect_*` changes access to a sodium-allocated block. |
| `size`, `count` | `malloc` takes bytes; `allocarray` takes `count` elements of `size` bytes each. |
| `calloc_func`, `free_func` | Paired zero-initializing allocation and release functions for Mbed TLS. |

- [`crypto\mbedtls_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13601)
- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9286) — Free the mutex for thread-safety and clear remaining memory
- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16786)
- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9354)
- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9423)
- [`crypto\sodium_allocarray`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11327)
- [`crypto\sodium_free`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11418)
- [`crypto\sodium_malloc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11488)
- [`crypto\sodium_mlock`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11527)
- [`crypto\sodium_mprotect_noaccess`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11540)
- [`crypto\sodium_mprotect_readonly`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11552)
- [`crypto\sodium_mprotect_readwrite`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11564)
- [`crypto\sodium_munlock`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11576)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
