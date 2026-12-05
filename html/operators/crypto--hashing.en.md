# Cryptographic hashes

Cryptographic hashes — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A hash maps an arbitrary-length message to a result of a defined size. A one-shot operation accepts the entire input; a streaming operation uses state and successive chunks. Output size and keyed operation depend on the selected family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-hashing"></a>
## Cryptographic hashes

### BLAKE2 and configurable hashing

Family parameters select the output size; keyed forms also accept a key.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state` | BLAKE2b state; init fixes hash length and key, update adds chunks, and final writes the result. |
| `message`, `message_size`, `in`, `inlen` | Input bytes and message length in bytes. |
| `hash`, `hash_size`, `out`, `outlen` | A result buffer of the selected length. Monocypher permits 1…64 bytes; libsodium generichash bounds come from bytes_min/bytes_max. |
| `key`, `key_size`, `keylen`, `k`, `salt`, `personal` | An optional key enables keyed hashing; salt/personal are separate fixed BLAKE2b fields. Sizes come from arguments or the family’s size functions. |

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L27484)
- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L27485)
- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L27486)
- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L27487)
- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L27488)
- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L27489)
- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L27655)
- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L27656)
- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27657)
- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27658)
- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27659)
- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L27660)
- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L27661)
- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L27662)
- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27663)
- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27664)
- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27665)
- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27666)
- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27667)
- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L27668)
- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27669)
- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27670)
- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L27671)
- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27672)
- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27673)
- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27674)
- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L27675)
- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L27676)
- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27677)
- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27678)
- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27679)
- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27680)
- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27681)
- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27682)
- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L27683)

### Hash contexts and hash verification

Shared operations select an algorithm, accumulate input and obtain or compare the result.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Hash state retains a computation between update and finish; clone takes separate source and destination. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | An identifier or descriptor selects the hash; Mbed TLS setup uses hmac to prepare HMAC support in the context. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Input is bytes with a length or a file path. RIPEMD-160 internal_process takes one full block. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish writes a hash into a buffer of explicit capacity; compare/verify reads the expected hash. Hash_length reports the length or supplies it in verify form. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L27687)
- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27688)
- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27689)
- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L28491) — RIPEMD-160 process data block (internal use only)
- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L28507) — This function calculates the message-digest of a buffer, with respect to a configurable message-digest algorithm in a single call.
- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28516) — This function clones the state of a message-digest context.
- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L28517) — This function calculates the message-digest checksum result of the contents of the provided file.
- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28518) — This function finishes the digest operation, and writes the result to the output buffer.
- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L28519) — This function clears the internal structure of ctx and frees any embedded internal structure, but does not free ctx itself.
- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L28520) — This function returns the name of the message digest for the message-digest information structure given.
- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L28521) — This function extracts the message-digest size from the message-digest information structure.
- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28522) — This function gives the message-digest size associated to message-digest type.
- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28523) — This function extracts the message-digest type from the message-digest information structure.
- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L28529) — This function returns the message-digest information from the given context.
- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L28530) — This function returns the message-digest information associated with the given digest name.
- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28531) — This function returns the message-digest information associated with the given digest type.
- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L28532) — This function initializes a message-digest context without binding it to a particular message-digest algorithm.
- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L28533) — This function returns the list of digests supported by the generic digest module.
- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28534) — This function returns the PSA algorithm identifier associated with the given digest type.
- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28535) — This function selects the message digest algorithm to use, and allocates internal structures.
- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28536) — This function starts a message-digest computation.
- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28537) — This function returns the given digest type associated with the PSA algorithm identifier.
- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L28538) — This function feeds an input buffer into an ongoing message-digest computation.
- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L28714) — Output = RIPEMD-160( input buffer )
- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28715) — Clone (the state of) a RIPEMD-160 context
- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28716)
- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L28717)
- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L28718)
- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28719)
- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28720)
- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L28721)
- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L28831) — Check if PSA is capable of handling the specified hash algorithm.
- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28871) — Abort a hash operation.
- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28872) — Clone a hash operation.
- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L28873) — Calculate the hash (digest) of a message and compare it with a reference value.
- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L28874) — Calculate the hash (digest) of a message.
- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28875) — Finish the calculation of the hash of a message.
- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28876)
- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28877) — Set up a multipart hash operation.
- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L28878) — Add a message fragment to a multipart hash operation.
- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28879) — Finish the calculation of the hash of a message and compare it with an expected value.

### SHA-2

SHA-256 and SHA-512 have separate state and output sizes; update accepts the next input chunk.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | State of the selected SHA-2 variant; clone copies an intermediate computation. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update reads the next bytes; internal_process takes a full block: 64 bytes for SHA-256 and 128 for SHA-512. |
| `is224`, `is384`, `output`, `out` | Is224 selects SHA-224 instead of SHA-256, and is384 selects SHA-384 instead of SHA-512. Follow the function’s output-buffer contract: SHA-256 APIs declare 32 bytes, and SHA-512 APIs declare 64. |
| `verbose` | A nonzero value enables detailed self-test output. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L27690)
- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27691)
- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L27692)
- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L27693)
- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27694)
- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L27695)
- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L27708)
- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27709)
- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L27710)
- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L27711)
- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27712)
- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L27713)
- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L28493) — This function processes a single data block within the ongoing SHA-256 computation.
- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L28494) — This function processes a single data block within the ongoing SHA-512 computation.
- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28766) — The SHA-224 checkup routine.
- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L28767) — This function calculates the SHA-224 or SHA-256 checksum of a buffer.
- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28768) — This function clones the state of a SHA-256 context.
- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28769) — This function finishes the SHA-256 operation, and writes the result to the output buffer.
- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L28770) — This function clears a SHA-256 context.
- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L28771) — This function initializes a SHA-256 context.
- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28772) — The SHA-256 checkup routine.
- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28773) — This function starts a SHA-224 or SHA-256 checksum calculation.
- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L28774) — This function feeds an input buffer into an ongoing SHA-256 checksum calculation.
- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28776) — The SHA-384 checkup routine.
- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L28784) — This function calculates the SHA-512 or SHA-384 checksum of a buffer.
- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28785) — This function clones the state of a SHA-512 context.
- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28786) — This function finishes the SHA-512 operation, and writes the result to the output buffer.
- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L28787) — This function clears a SHA-512 context.
- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L28788) — This function initializes a SHA-512 context.
- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28789) — The SHA-512 checkup routine.
- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28790) — This function starts a SHA-384 or SHA-512 checksum calculation.
- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L28791) — This function feeds an input buffer into an ongoing SHA-512 checksum calculation.

### SHA-3 and Keccak

This family includes operations on Keccak state and result-producing functions built on it.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | State holds SHA-3; Mbed TLS id selects its size, and clone copies state from src to dst. |
| `input`, `ilen`, `in`, `inlen` | Message bytes and their length. |
| `output`, `olen`, `out` | The output buffer receives the selected hash size. Libsodium SHA3-256/512 writes 32/64 bytes; Mbed TLS takes capacity olen. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L27696)
- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27697)
- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L27698)
- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L27699)
- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27700)
- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L27701)
- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L27702)
- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27703)
- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L27704)
- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L27705)
- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27706)
- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L27707)
- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L28775) — This function calculates the SHA-3 checksum of a buffer.
- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28777) — This function clones the state of a SHA-3 context.
- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28778) — This function finishes the SHA-3 operation, and writes the result to the output buffer.
- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L28779) — This function clears a SHA-3 context.
- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L28780) — This function initializes a SHA-3 context.
- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28781) — Checkup routine for the algorithms implemented by this module: SHA3-224, SHA3-256, SHA3-384, SHA3-512.
- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28782) — This function starts a SHA-3 checksum calculation.
- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L28783) — This function feeds an input buffer into an ongoing SHA-3 checksum calculation.

### Short keyed hashes

These functions compute a short result using a supplied key.

| Arguments | Purpose and use |
| --- | --- |
| `in`, `inlen` | Input message bytes and their count. |
| `k` | A 16-byte SipHash key; keygen fills it with a new value. |
| `out` | SipHash-2-4 writes 8 bytes and SipHash-x-2-4 writes 16. Bytes/keybytes queries return the selected family’s sizes. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L28002)
- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28003)
- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28004)
- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28005)
- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28006)
- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L28007)
- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28008)
- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28009)
- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L28010)
- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28011)
- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28012)

### SHAKE and extendable output

The caller specifies the output length for functions supporting extendable output.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `domain` | State holds SHAKE/TurboSHAKE; init_with_domain selects a domain-separation byte for the computation. |
| `in`, `inlen` | Update adds inlen input bytes before switching to squeeze. |
| `out`, `outlen` | Squeeze writes outlen bytes; later squeeze calls continue the same output stream. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L28124)
- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28125)
- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28126)
- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L28127)
- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28128)
- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28129)
- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28130)
- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L28131)
- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L28132)
- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28133)
- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28134)
- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L28135)
- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28136)
- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28137)
- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28138)
- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L28139)
- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L28140)
- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28141)
- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28142)
- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L28143)
- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28144)
- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28145)
- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28146)
- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L28147)
- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L28148)
- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28149)
- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28150)
- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L28151)
- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28152)
- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28153)
- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28154)
- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L28155)

### MD2, MD4 and MD5

Each algorithm has its own state, chunk processing and final result.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `dst`, `src` | Ctx holds hash state; clone copies it from src to dst. |
| `input`, `ilen`, `data` | Input/ilen specifies the next message bytes; internal_process takes one full block of the selected hash. |
| `output`, `verbose` | Output receives the 16-byte MD5 result; verbose enables detailed self-test output. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L28490) — MD5 process data block (internal use only)
- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L28508) — Output = MD5( input buffer )
- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28509) — Clone (the state of) an MD5 context
- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28510)
- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L28511)
- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L28512)
- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28513)
- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28514)
- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L28515)

### SHA-1

One-shot and streaming forms produce the result of the same selected algorithm.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `dst`, `src` | Ctx holds hash state; clone copies it from src to dst. |
| `input`, `ilen`, `data` | Input/ilen specifies the next message bytes; internal_process takes one full block of the selected hash. |
| `output`, `verbose` | Output receives the 20-byte SHA-1 result; verbose enables detailed self-test output. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L28492) — SHA-1 process data block (internal use only).
- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L28758) — This function calculates the SHA-1 checksum of a buffer.
- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28759) — This function clones the state of a SHA-1 context.
- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28760) — This function finishes the SHA-1 operation, and writes the result to the output buffer.
- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L28761) — This function clears a SHA-1 context.
- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L28762) — This function initializes a SHA-1 context.
- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28763) — The SHA-1 checkup routine.
- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28764) — This function starts a SHA-1 checksum calculation.
- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L28765) — This function feeds an input buffer into an ongoing SHA-1 checksum calculation.

### Keccak permutation

Operations initialize state, apply the permutation, and read or change its bytes.

| Arguments | Purpose and use |
| --- | --- |
| `state` | Keccak-f[1600] state contains 25 64-bit words; permutation updates it in place. |
| `bytes`, `offset`, `length` | Inject XORs input bytes into state, and extract reads bytes from it. Offset and length select a byte span in the state. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27597)
- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L27598)
- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L27599)
- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L27600)
- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27601)
- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27602)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
