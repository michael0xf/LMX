# Memory and secret clearing

Memory and secret clearing — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Secret data needs a controlled lifetime: allocation, access protection and clearing before release. Separate functions compare byte sequences and perform supporting operations on them.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L105) | Additional APR services: encoding, containers, XML and data access. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto\crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L27653) — Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.
- [`crypto\crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L28108)
- [`crypto\crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L28109)
- [`crypto\crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L28110)
- [`crypto\crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L28111)
- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28112)
- [`crypto\crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L28113)
- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28114)
- [`crypto\crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L28115)
- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28116)
- [`crypto\crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L28117)
- [`crypto\mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L28228)
- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L28310) — Constant-time buffer comparison without branches.
- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L28539) — Get the number of alloc/free so far.
- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L28540) — Get the current heap usage
- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L28542) — Initialize use of stack-based memory allocator.
- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L28543) — Get the peak heap usage so far
- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L28544)
- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28545)
- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L28546) — Print out the status of the allocated memory (primarily for use after a program should have de-allocated all memory) Prints out a list of 'still allocated' blocks and their stack trace if MBEDTLS_MEMORY_BACKTRACE is defined.
- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28547) — Verifies that all headers in the memory buffer are correct and contain sane values.
- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28548) — Determine when the allocator should automatically verify the state of the entire chain of headers / meta-data. (Default: MBEDTLS_MEMORY_VERIFY_NONE)
- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L28699) — Securely zeroize a buffer
- [`crypto\add`](../../docs/core_catalog/bindings/crypto.lm2#L27367)
- [`crypto\compare`](../../docs/core_catalog/bindings/crypto.lm2#L27375) — sodium_compare() returns -1 if b1_ < b2_, 1 if b1_ > b2_ and 0 if b1_ == b2_ It is suitable for lexicographical comparisons, or to compare nonces and counters stored in little-endian format.
- [`crypto\increment`](../../docs/core_catalog/bindings/crypto.lm2#L28158)
- [`crypto\is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L28161)
- [`crypto\memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L28806)
- [`crypto\pad`](../../docs/core_catalog/bindings/crypto.lm2#L28814)
- [`crypto\sub`](../../docs/core_catalog/bindings/crypto.lm2#L28975)
- [`crypto\unpad`](../../docs/core_catalog/bindings/crypto.lm2#L28976)

<a id="example-capi_4413cc7f1b85b981"></a>
#### Example: `crypto\crypto_verify16`

Compare two 16-byte values differing in one byte and check the mismatch result -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: crypto\monocypher\prepared\crypto_verify16(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L66)


### Clearing secrets

Clearing removes a value from the specified buffer before reuse or release.

`buffer`/`pnt` is the span to clear, and `size`/`len` is its byte length. Sodium_stackzero takes only the number of stack bytes to clear.

- [`crypto\crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L27812) — Always zero out the buffer provided, without being optimized out by the compiler.
- [`crypto\memzero`](../../docs/core_catalog/bindings/crypto.lm2#L28807)
- [`crypto\stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L28974)

### Memory with access control

Operations allocate, lock and protect memory; release it after use of the data is complete.

| Arguments | Meaning and use |
| --- | --- |
| `ptr`, `addr`, `len` | Allocated block or protected-range address; `len` is the byte range for lock/unlock. `mprotect_*` changes access to a sodium-allocated block. |
| `size`, `count` | `malloc` takes bytes; `allocarray` takes `count` elements of `size` bytes each. |
| `calloc_func`, `free_func` | Paired zero-initializing allocation and release functions for Mbed TLS. |

- [`crypto\mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L28459)
- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L28541) — Free the mutex for thread-safety and clear remaining memory
- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L28684)
- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L28707)
- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L28796)
- [`crypto\allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L27368)
- [`crypto\free`](../../docs/core_catalog/bindings/crypto.lm2#L28156)
- [`crypto\malloc`](../../docs/core_catalog/bindings/crypto.lm2#L28162)
- [`crypto\mlock`](../../docs/core_catalog/bindings/crypto.lm2#L28809)
- [`crypto\mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L28810)
- [`crypto\mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L28811)
- [`crypto\mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L28812)
- [`crypto\munlock`](../../docs/core_catalog/bindings/crypto.lm2#L28813)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
