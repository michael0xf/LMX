# Passwords and key derivation

Passwords and key derivation — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

A password-based derivation uses a salt and explicit memory and time costs. Verify a stored password-hash representation with its matching verification function. A KDF from an existing key serves a separate purpose: deriving keys for distinct contexts.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-passwords"></a>
## Passwords and key derivation

### Password hashing and verification

Choose a salt and computation costs; verify a stored string representation using the parameters it contains.

- `crypto\apr_crypto_passphrase` — Create a key from the given passphrase.
- `crypto\crypto_pwhash`
- `crypto\crypto_pwhash_alg_default`
- `crypto\crypto_pwhash_bytes_max`
- `crypto\crypto_pwhash_bytes_min`
- `crypto\crypto_pwhash_memlimit_interactive`
- `crypto\crypto_pwhash_memlimit_max`
- `crypto\crypto_pwhash_memlimit_min`
- `crypto\crypto_pwhash_memlimit_moderate`
- `crypto\crypto_pwhash_memlimit_sensitive`
- `crypto\crypto_pwhash_opslimit_interactive`
- `crypto\crypto_pwhash_opslimit_max`
- `crypto\crypto_pwhash_opslimit_min`
- `crypto\crypto_pwhash_opslimit_moderate`
- `crypto\crypto_pwhash_opslimit_sensitive`
- `crypto\crypto_pwhash_passwd_max`
- `crypto\crypto_pwhash_passwd_min`
- `crypto\crypto_pwhash_primitive`
- `crypto\crypto_pwhash_saltbytes`
- `crypto\crypto_pwhash_str`
- `crypto\crypto_pwhash_str_alg`
- `crypto\crypto_pwhash_str_needs_rehash`
- `crypto\crypto_pwhash_str_verify`
- `crypto\crypto_pwhash_strbytes`
- `crypto\crypto_pwhash_strprefix`

### Argon2

Inputs include the password, salt, and memory and computation parameters of the selected Argon2 variant.

- `crypto\crypto_argon2`
- `crypto\crypto_pwhash_alg_argon2i13`
- `crypto\crypto_pwhash_alg_argon2id13`
- `crypto\crypto_pwhash_argon2i`
- `crypto\crypto_pwhash_argon2i_alg_argon2i13`
- `crypto\crypto_pwhash_argon2i_bytes_max`
- `crypto\crypto_pwhash_argon2i_bytes_min`
- `crypto\crypto_pwhash_argon2i_memlimit_interactive`
- `crypto\crypto_pwhash_argon2i_memlimit_max`
- `crypto\crypto_pwhash_argon2i_memlimit_min`
- `crypto\crypto_pwhash_argon2i_memlimit_moderate`
- `crypto\crypto_pwhash_argon2i_memlimit_sensitive`
- `crypto\crypto_pwhash_argon2i_opslimit_interactive`
- `crypto\crypto_pwhash_argon2i_opslimit_max`
- `crypto\crypto_pwhash_argon2i_opslimit_min`
- `crypto\crypto_pwhash_argon2i_opslimit_moderate`
- `crypto\crypto_pwhash_argon2i_opslimit_sensitive`
- `crypto\crypto_pwhash_argon2i_passwd_max`
- `crypto\crypto_pwhash_argon2i_passwd_min`
- `crypto\crypto_pwhash_argon2i_saltbytes`
- `crypto\crypto_pwhash_argon2i_str`
- `crypto\crypto_pwhash_argon2i_str_needs_rehash`
- `crypto\crypto_pwhash_argon2i_str_verify`
- `crypto\crypto_pwhash_argon2i_strbytes`
- `crypto\crypto_pwhash_argon2i_strprefix`
- `crypto\crypto_pwhash_argon2id`
- `crypto\crypto_pwhash_argon2id_alg_argon2id13`
- `crypto\crypto_pwhash_argon2id_bytes_max`
- `crypto\crypto_pwhash_argon2id_bytes_min`
- `crypto\crypto_pwhash_argon2id_memlimit_interactive`
- `crypto\crypto_pwhash_argon2id_memlimit_max`
- `crypto\crypto_pwhash_argon2id_memlimit_min`
- `crypto\crypto_pwhash_argon2id_memlimit_moderate`
- `crypto\crypto_pwhash_argon2id_memlimit_sensitive`
- `crypto\crypto_pwhash_argon2id_opslimit_interactive`
- `crypto\crypto_pwhash_argon2id_opslimit_max`
- `crypto\crypto_pwhash_argon2id_opslimit_min`
- `crypto\crypto_pwhash_argon2id_opslimit_moderate`
- `crypto\crypto_pwhash_argon2id_opslimit_sensitive`
- `crypto\crypto_pwhash_argon2id_passwd_max`
- `crypto\crypto_pwhash_argon2id_passwd_min`
- `crypto\crypto_pwhash_argon2id_saltbytes`
- `crypto\crypto_pwhash_argon2id_str`
- `crypto\crypto_pwhash_argon2id_str_needs_rehash`
- `crypto\crypto_pwhash_argon2id_str_verify`
- `crypto\crypto_pwhash_argon2id_strbytes`
- `crypto\crypto_pwhash_argon2id_strprefix`

### Keys from existing key material

Deriving subkeys associates the source key with a context, identifier or additional input defined by the selected KDF.

- `crypto\crypto_kdf_blake2b_bytes_max`
- `crypto\crypto_kdf_blake2b_bytes_min`
- `crypto\crypto_kdf_blake2b_contextbytes`
- `crypto\crypto_kdf_blake2b_derive_from_key`
- `crypto\crypto_kdf_blake2b_keybytes`
- `crypto\crypto_kdf_bytes_max`
- `crypto\crypto_kdf_bytes_min`
- `crypto\crypto_kdf_contextbytes`
- `crypto\crypto_kdf_derive_from_key`
- `crypto\crypto_kdf_keybytes`
- `crypto\crypto_kdf_keygen`
- `crypto\crypto_kdf_primitive`
- `crypto\psa_key_derivation_abort` — Abort a key derivation operation.
- `crypto\psa_key_derivation_get_capacity` — Retrieve the current capacity of a key derivation operation.
- `crypto\psa_key_derivation_input_bytes` — Provide an input for key derivation or key agreement.
- `crypto\psa_key_derivation_input_integer` — Provide a numeric input for key derivation or key agreement.
- `crypto\psa_key_derivation_input_key` — Provide an input for key derivation in the form of a key.
- `crypto\psa_key_derivation_key_agreement`
- `crypto\psa_key_derivation_operation_init`
- `crypto\psa_key_derivation_output_bytes` — Read some data from a key derivation operation.
- `crypto\psa_key_derivation_output_key` — Derive a key from an ongoing key derivation operation.
- `crypto\psa_key_derivation_output_key_custom` — Derive a key from an ongoing key derivation operation with custom production parameters.
- `crypto\psa_key_derivation_output_key_ext`
- `crypto\psa_key_derivation_set_capacity` — Set the maximum capacity of a key derivation operation.
- `crypto\psa_key_derivation_setup` — Set up a key derivation operation.
- `crypto\psa_key_derivation_verify_bytes` — Compare output data from a key derivation operation to an expected value.
- `crypto\psa_key_derivation_verify_key` — Compare output data from a key derivation operation to an expected value stored in a key object.

### HKDF: extract and expand

Extract obtains an intermediate key; expand produces the requested output length with the supplied info.

- `crypto\crypto_kdf_hkdf_sha256_bytes_max`
- `crypto\crypto_kdf_hkdf_sha256_bytes_min`
- `crypto\crypto_kdf_hkdf_sha256_expand`
- `crypto\crypto_kdf_hkdf_sha256_extract`
- `crypto\crypto_kdf_hkdf_sha256_extract_final`
- `crypto\crypto_kdf_hkdf_sha256_extract_init`
- `crypto\crypto_kdf_hkdf_sha256_extract_update`
- `crypto\crypto_kdf_hkdf_sha256_keybytes`
- `crypto\crypto_kdf_hkdf_sha256_keygen`
- `crypto\crypto_kdf_hkdf_sha256_statebytes`
- `crypto\crypto_kdf_hkdf_sha512_bytes_max`
- `crypto\crypto_kdf_hkdf_sha512_bytes_min`
- `crypto\crypto_kdf_hkdf_sha512_expand`
- `crypto\crypto_kdf_hkdf_sha512_extract`
- `crypto\crypto_kdf_hkdf_sha512_extract_final`
- `crypto\crypto_kdf_hkdf_sha512_extract_init`
- `crypto\crypto_kdf_hkdf_sha512_extract_update`
- `crypto\crypto_kdf_hkdf_sha512_keybytes`
- `crypto\crypto_kdf_hkdf_sha512_keygen`
- `crypto\crypto_kdf_hkdf_sha512_statebytes`
- `crypto\crypto_sha512_hkdf`
- `crypto\crypto_sha512_hkdf_expand`
- `crypto\mbedtls_hkdf` — This is the HMAC-based Extract-and-Expand Key Derivation Function (HKDF).
- `crypto\mbedtls_hkdf_expand` — Expand the supplied prk into several additional pseudorandom keys, which is the output of the HKDF.
- `crypto\mbedtls_hkdf_extract` — Take the input keying material ikm and extract from it a fixed-length pseudorandom key prk.

### scrypt

Memory and computation parameters determine the cost of deriving a key from a password.

- `crypto\crypto_pwhash_scryptsalsa208sha256`
- `crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_ll`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`
- `crypto\crypto_pwhash_scryptsalsa208sha256_str`
- `crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`
- `crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`
- `crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`
- `crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`

### Password-authenticated key exchange

PAKE state connects the password, peer roles and the sequence of input and output messages.

- `crypto\mbedtls_ecjpake_check` — Check if an ECJPAKE context is ready for use.
- `crypto\mbedtls_ecjpake_derive_secret` — Derive the shared secret (TLS: Pre-Master Secret).
- `crypto\mbedtls_ecjpake_free` — This clears an ECJPAKE context and frees any embedded data structure.
- `crypto\mbedtls_ecjpake_init` — Initialize an ECJPAKE context.
- `crypto\mbedtls_ecjpake_read_round_one` — Read and process the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).
- `crypto\mbedtls_ecjpake_read_round_two` — Read and process the second round message (TLS: contents of the Client/ServerKeyExchange).
- `crypto\mbedtls_ecjpake_self_test`
- `crypto\mbedtls_ecjpake_set_point_format` — Set the point format for future reads and writes.
- `crypto\mbedtls_ecjpake_setup` — Set up an ECJPAKE context for use.
- `crypto\mbedtls_ecjpake_write_round_one` — Generate and write the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).
- `crypto\mbedtls_ecjpake_write_round_two` — Generate and write the second round message (TLS: contents of the Client/ServerKeyExchange).
- `crypto\mbedtls_ecjpake_write_shared_key` — Write the shared key material to be passed to a Key Derivation Function as described in RFC8236.
- `crypto\psa_crypto_driver_pake_get_cipher_suite` — Get the cipher suite from given inputs.
- `crypto\psa_crypto_driver_pake_get_password` — Get the password from given inputs.
- `crypto\psa_crypto_driver_pake_get_password_len` — Get the length of the password in bytes from given inputs.
- `crypto\psa_crypto_driver_pake_get_peer` — Get the peer id from given inputs.
- `crypto\psa_crypto_driver_pake_get_peer_len` — Get the length of the peer id in bytes from given inputs.
- `crypto\psa_crypto_driver_pake_get_user` — Get the user id from given inputs.
- `crypto\psa_crypto_driver_pake_get_user_len` — Get the length of the user id in bytes from given inputs.
- `crypto\psa_pake_abort` — Abort a PAKE operation.
- `crypto\psa_pake_cipher_suite_init`
- `crypto\psa_pake_cs_get_algorithm` — Retrieve the PAKE algorithm from a PAKE cipher suite.
- `crypto\psa_pake_cs_get_bits` — Retrieve the PAKE primitive bit-size from a PAKE cipher suite.
- `crypto\psa_pake_cs_get_family` — Retrieve the PAKE family from a PAKE cipher suite.
- `crypto\psa_pake_cs_get_hash` — Retrieve the hash algorithm from a PAKE cipher suite.
- `crypto\psa_pake_cs_get_primitive` — Retrieve the primitive from a PAKE cipher suite.
- `crypto\psa_pake_cs_set_algorithm` — Declare the PAKE algorithm for the cipher suite.
- `crypto\psa_pake_cs_set_hash` — Declare the hash algorithm for a PAKE cipher suite.
- `crypto\psa_pake_cs_set_primitive` — Declare the primitive for a PAKE cipher suite.
- `crypto\psa_pake_get_implicit_key` — Get implicitly confirmed shared secret from a PAKE.
- `crypto\psa_pake_input` — Provide input for a step of a password-authenticated key exchange.
- `crypto\psa_pake_operation_init`
- `crypto\psa_pake_output` — Get output for a step of a password-authenticated key exchange.
- `crypto\psa_pake_set_password_key` — Set the password for a password-authenticated key exchange from key ID.
- `crypto\psa_pake_set_peer` — Set the peer ID for a password-authenticated key exchange.
- `crypto\psa_pake_set_role` — Set the application role for a password-authenticated key exchange.
- `crypto\psa_pake_set_user` — Set the user ID for a password-authenticated key exchange.
- `crypto\psa_pake_setup` — Set the session information for a password-authenticated key exchange.

### PKCS and PBKDF2

These families derive key material according to the parameters of their format and derivation function.

- `crypto\mbedtls_oid_get_pkcs12_pbe_alg` — Translate PKCS#12 PBE algorithm OID into md_type and cipher_type
- `crypto\mbedtls_pkcs12_derivation` — The PKCS#12 derivation function uses a password and a salt to produce pseudo-random bits for a particular "purpose".
- `crypto\mbedtls_pkcs12_pbe`
- `crypto\mbedtls_pkcs12_pbe_ext` — PKCS12 Password Based function (encryption / decryption) for cipher-based and mbedtls_md-based PBE's
- `crypto\mbedtls_pkcs5_pbes2`
- `crypto\mbedtls_pkcs5_pbes2_ext` — PKCS#5 PBES2 function
- `crypto\mbedtls_pkcs5_pbkdf2_hmac`
- `crypto\mbedtls_pkcs5_pbkdf2_hmac_ext` — PKCS#5 PBKDF2 using HMAC without using the HMAC context
- `crypto\mbedtls_pkcs5_self_test`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
