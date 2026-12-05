# Cryptographic hashes

Cryptographic hashes — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

A hash maps an arbitrary-length message to a result of a defined size. A one-shot operation accepts the entire input; a streaming operation uses state and successive chunks. Output size and keyed operation depend on the selected family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-hashing"></a>
## Cryptographic hashes

### BLAKE2 and configurable hashing

Family parameters select the output size; keyed forms also accept a key.

- `crypto\crypto_blake2b`
- `crypto\crypto_blake2b_final`
- `crypto\crypto_blake2b_init`
- `crypto\crypto_blake2b_keyed`
- `crypto\crypto_blake2b_keyed_init`
- `crypto\crypto_blake2b_update`
- `crypto\crypto_generichash`
- `crypto\crypto_generichash_blake2b`
- `crypto\crypto_generichash_blake2b_bytes`
- `crypto\crypto_generichash_blake2b_bytes_max`
- `crypto\crypto_generichash_blake2b_bytes_min`
- `crypto\crypto_generichash_blake2b_final`
- `crypto\crypto_generichash_blake2b_init`
- `crypto\crypto_generichash_blake2b_init_salt_personal`
- `crypto\crypto_generichash_blake2b_keybytes`
- `crypto\crypto_generichash_blake2b_keybytes_max`
- `crypto\crypto_generichash_blake2b_keybytes_min`
- `crypto\crypto_generichash_blake2b_keygen`
- `crypto\crypto_generichash_blake2b_personalbytes`
- `crypto\crypto_generichash_blake2b_salt_personal`
- `crypto\crypto_generichash_blake2b_saltbytes`
- `crypto\crypto_generichash_blake2b_statebytes`
- `crypto\crypto_generichash_blake2b_update`
- `crypto\crypto_generichash_bytes`
- `crypto\crypto_generichash_bytes_max`
- `crypto\crypto_generichash_bytes_min`
- `crypto\crypto_generichash_final`
- `crypto\crypto_generichash_init`
- `crypto\crypto_generichash_keybytes`
- `crypto\crypto_generichash_keybytes_max`
- `crypto\crypto_generichash_keybytes_min`
- `crypto\crypto_generichash_keygen`
- `crypto\crypto_generichash_primitive`
- `crypto\crypto_generichash_statebytes`
- `crypto\crypto_generichash_update`

### Hash contexts and hash verification

Shared operations select an algorithm, accumulate input and obtain or compare the result.

- `crypto\crypto_hash`
- `crypto\crypto_hash_bytes`
- `crypto\crypto_hash_primitive`
- `crypto\mbedtls_internal_ripemd160_process` — RIPEMD-160 process data block (internal use only)
- `crypto\mbedtls_md` — This function calculates the message-digest of a buffer, with respect to a configurable message-digest algorithm in a single call.
- `crypto\mbedtls_md_clone` — This function clones the state of a message-digest context.
- `crypto\mbedtls_md_file` — This function calculates the message-digest checksum result of the contents of the provided file.
- `crypto\mbedtls_md_finish` — This function finishes the digest operation, and writes the result to the output buffer.
- `crypto\mbedtls_md_free` — This function clears the internal structure of ctx and frees any embedded internal structure, but does not free ctx itself.
- `crypto\mbedtls_md_get_name` — This function returns the name of the message digest for the message-digest information structure given.
- `crypto\mbedtls_md_get_size` — This function extracts the message-digest size from the message-digest information structure.
- `crypto\mbedtls_md_get_size_from_type` — This function gives the message-digest size associated to message-digest type.
- `crypto\mbedtls_md_get_type` — This function extracts the message-digest type from the message-digest information structure.
- `crypto\mbedtls_md_info_from_ctx` — This function returns the message-digest information from the given context.
- `crypto\mbedtls_md_info_from_string` — This function returns the message-digest information associated with the given digest name.
- `crypto\mbedtls_md_info_from_type` — This function returns the message-digest information associated with the given digest type.
- `crypto\mbedtls_md_init` — This function initializes a message-digest context without binding it to a particular message-digest algorithm.
- `crypto\mbedtls_md_list` — This function returns the list of digests supported by the generic digest module.
- `crypto\mbedtls_md_psa_alg_from_type` — This function returns the PSA algorithm identifier associated with the given digest type.
- `crypto\mbedtls_md_setup` — This function selects the message digest algorithm to use, and allocates internal structures.
- `crypto\mbedtls_md_starts` — This function starts a message-digest computation.
- `crypto\mbedtls_md_type_from_psa_alg` — This function returns the given digest type associated with the PSA algorithm identifier.
- `crypto\mbedtls_md_update` — This function feeds an input buffer into an ongoing message-digest computation.
- `crypto\mbedtls_ripemd160` — Output = RIPEMD-160( input buffer )
- `crypto\mbedtls_ripemd160_clone` — Clone (the state of) a RIPEMD-160 context
- `crypto\mbedtls_ripemd160_finish`
- `crypto\mbedtls_ripemd160_free`
- `crypto\mbedtls_ripemd160_init`
- `crypto\mbedtls_ripemd160_self_test`
- `crypto\mbedtls_ripemd160_starts`
- `crypto\mbedtls_ripemd160_update`
- `crypto\psa_can_do_hash` — Check if PSA is capable of handling the specified hash algorithm.
- `crypto\psa_hash_abort` — Abort a hash operation.
- `crypto\psa_hash_clone` — Clone a hash operation.
- `crypto\psa_hash_compare` — Calculate the hash (digest) of a message and compare it with a reference value.
- `crypto\psa_hash_compute` — Calculate the hash (digest) of a message.
- `crypto\psa_hash_finish` — Finish the calculation of the hash of a message.
- `crypto\psa_hash_operation_init`
- `crypto\psa_hash_setup` — Set up a multipart hash operation.
- `crypto\psa_hash_update` — Add a message fragment to a multipart hash operation.
- `crypto\psa_hash_verify` — Finish the calculation of the hash of a message and compare it with an expected value.

### SHA-2

SHA-256 and SHA-512 have separate state and output sizes; update accepts the next input chunk.

- `crypto\crypto_hash_sha256`
- `crypto\crypto_hash_sha256_bytes`
- `crypto\crypto_hash_sha256_final`
- `crypto\crypto_hash_sha256_init`
- `crypto\crypto_hash_sha256_statebytes`
- `crypto\crypto_hash_sha256_update`
- `crypto\crypto_hash_sha512`
- `crypto\crypto_hash_sha512_bytes`
- `crypto\crypto_hash_sha512_final`
- `crypto\crypto_hash_sha512_init`
- `crypto\crypto_hash_sha512_statebytes`
- `crypto\crypto_hash_sha512_update`
- `crypto\mbedtls_internal_sha256_process` — This function processes a single data block within the ongoing SHA-256 computation.
- `crypto\mbedtls_internal_sha512_process` — This function processes a single data block within the ongoing SHA-512 computation.
- `crypto\mbedtls_sha224_self_test` — The SHA-224 checkup routine.
- `crypto\mbedtls_sha256` — This function calculates the SHA-224 or SHA-256 checksum of a buffer.
- `crypto\mbedtls_sha256_clone` — This function clones the state of a SHA-256 context.
- `crypto\mbedtls_sha256_finish` — This function finishes the SHA-256 operation, and writes the result to the output buffer.
- `crypto\mbedtls_sha256_free` — This function clears a SHA-256 context.
- `crypto\mbedtls_sha256_init` — This function initializes a SHA-256 context.
- `crypto\mbedtls_sha256_self_test` — The SHA-256 checkup routine.
- `crypto\mbedtls_sha256_starts` — This function starts a SHA-224 or SHA-256 checksum calculation.
- `crypto\mbedtls_sha256_update` — This function feeds an input buffer into an ongoing SHA-256 checksum calculation.
- `crypto\mbedtls_sha384_self_test` — The SHA-384 checkup routine.
- `crypto\mbedtls_sha512` — This function calculates the SHA-512 or SHA-384 checksum of a buffer.
- `crypto\mbedtls_sha512_clone` — This function clones the state of a SHA-512 context.
- `crypto\mbedtls_sha512_finish` — This function finishes the SHA-512 operation, and writes the result to the output buffer.
- `crypto\mbedtls_sha512_free` — This function clears a SHA-512 context.
- `crypto\mbedtls_sha512_init` — This function initializes a SHA-512 context.
- `crypto\mbedtls_sha512_self_test` — The SHA-512 checkup routine.
- `crypto\mbedtls_sha512_starts` — This function starts a SHA-384 or SHA-512 checksum calculation.
- `crypto\mbedtls_sha512_update` — This function feeds an input buffer into an ongoing SHA-512 checksum calculation.

### SHA-3 and Keccak

This family includes operations on Keccak state and result-producing functions built on it.

- `crypto\crypto_hash_sha3256`
- `crypto\crypto_hash_sha3256_bytes`
- `crypto\crypto_hash_sha3256_final`
- `crypto\crypto_hash_sha3256_init`
- `crypto\crypto_hash_sha3256_statebytes`
- `crypto\crypto_hash_sha3256_update`
- `crypto\crypto_hash_sha3512`
- `crypto\crypto_hash_sha3512_bytes`
- `crypto\crypto_hash_sha3512_final`
- `crypto\crypto_hash_sha3512_init`
- `crypto\crypto_hash_sha3512_statebytes`
- `crypto\crypto_hash_sha3512_update`
- `crypto\mbedtls_sha3` — This function calculates the SHA-3 checksum of a buffer.
- `crypto\mbedtls_sha3_clone` — This function clones the state of a SHA-3 context.
- `crypto\mbedtls_sha3_finish` — This function finishes the SHA-3 operation, and writes the result to the output buffer.
- `crypto\mbedtls_sha3_free` — This function clears a SHA-3 context.
- `crypto\mbedtls_sha3_init` — This function initializes a SHA-3 context.
- `crypto\mbedtls_sha3_self_test` — Checkup routine for the algorithms implemented by this module: SHA3-224, SHA3-256, SHA3-384, SHA3-512.
- `crypto\mbedtls_sha3_starts` — This function starts a SHA-3 checksum calculation.
- `crypto\mbedtls_sha3_update` — This function feeds an input buffer into an ongoing SHA-3 checksum calculation.

### Short keyed hashes

These functions compute a short result using a supplied key.

- `crypto\crypto_shorthash`
- `crypto\crypto_shorthash_bytes`
- `crypto\crypto_shorthash_keybytes`
- `crypto\crypto_shorthash_keygen`
- `crypto\crypto_shorthash_primitive`
- `crypto\crypto_shorthash_siphash24`
- `crypto\crypto_shorthash_siphash24_bytes`
- `crypto\crypto_shorthash_siphash24_keybytes`
- `crypto\crypto_shorthash_siphashx24`
- `crypto\crypto_shorthash_siphashx24_bytes`
- `crypto\crypto_shorthash_siphashx24_keybytes`

### SHAKE and extendable output

The caller specifies the output length for functions supporting extendable output.

- `crypto\crypto_xof_shake128`
- `crypto\crypto_xof_shake128_blockbytes`
- `crypto\crypto_xof_shake128_domain_standard`
- `crypto\crypto_xof_shake128_init`
- `crypto\crypto_xof_shake128_init_with_domain`
- `crypto\crypto_xof_shake128_squeeze`
- `crypto\crypto_xof_shake128_statebytes`
- `crypto\crypto_xof_shake128_update`
- `crypto\crypto_xof_shake256`
- `crypto\crypto_xof_shake256_blockbytes`
- `crypto\crypto_xof_shake256_domain_standard`
- `crypto\crypto_xof_shake256_init`
- `crypto\crypto_xof_shake256_init_with_domain`
- `crypto\crypto_xof_shake256_squeeze`
- `crypto\crypto_xof_shake256_statebytes`
- `crypto\crypto_xof_shake256_update`
- `crypto\crypto_xof_turboshake128`
- `crypto\crypto_xof_turboshake128_blockbytes`
- `crypto\crypto_xof_turboshake128_domain_standard`
- `crypto\crypto_xof_turboshake128_init`
- `crypto\crypto_xof_turboshake128_init_with_domain`
- `crypto\crypto_xof_turboshake128_squeeze`
- `crypto\crypto_xof_turboshake128_statebytes`
- `crypto\crypto_xof_turboshake128_update`
- `crypto\crypto_xof_turboshake256`
- `crypto\crypto_xof_turboshake256_blockbytes`
- `crypto\crypto_xof_turboshake256_domain_standard`
- `crypto\crypto_xof_turboshake256_init`
- `crypto\crypto_xof_turboshake256_init_with_domain`
- `crypto\crypto_xof_turboshake256_squeeze`
- `crypto\crypto_xof_turboshake256_statebytes`
- `crypto\crypto_xof_turboshake256_update`

### MD2, MD4 and MD5

Each algorithm has its own state, chunk processing and final result.

- `crypto\mbedtls_internal_md5_process` — MD5 process data block (internal use only)
- `crypto\mbedtls_md5` — Output = MD5( input buffer )
- `crypto\mbedtls_md5_clone` — Clone (the state of) an MD5 context
- `crypto\mbedtls_md5_finish`
- `crypto\mbedtls_md5_free`
- `crypto\mbedtls_md5_init`
- `crypto\mbedtls_md5_self_test`
- `crypto\mbedtls_md5_starts`
- `crypto\mbedtls_md5_update`

### SHA-1

One-shot and streaming forms produce the result of the same selected algorithm.

- `crypto\mbedtls_internal_sha1_process` — SHA-1 process data block (internal use only).
- `crypto\mbedtls_sha1` — This function calculates the SHA-1 checksum of a buffer.
- `crypto\mbedtls_sha1_clone` — This function clones the state of a SHA-1 context.
- `crypto\mbedtls_sha1_finish` — This function finishes the SHA-1 operation, and writes the result to the output buffer.
- `crypto\mbedtls_sha1_free` — This function clears a SHA-1 context.
- `crypto\mbedtls_sha1_init` — This function initializes a SHA-1 context.
- `crypto\mbedtls_sha1_self_test` — The SHA-1 checkup routine.
- `crypto\mbedtls_sha1_starts` — This function starts a SHA-1 checksum calculation.
- `crypto\mbedtls_sha1_update` — This function feeds an input buffer into an ongoing SHA-1 checksum calculation.

### Keccak permutation

Operations initialize state, apply the permutation, and read or change its bytes.

- `crypto\crypto_core_keccak1600_extract_bytes`
- `crypto\crypto_core_keccak1600_init`
- `crypto\crypto_core_keccak1600_permute_12`
- `crypto\crypto_core_keccak1600_permute_24`
- `crypto\crypto_core_keccak1600_statebytes`
- `crypto\crypto_core_keccak1600_xor_bytes`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
