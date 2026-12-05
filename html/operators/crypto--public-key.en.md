# Asymmetric encryption and keys

Asymmetric encryption and keys — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

These operations use public and private keys for key-pair preparation, encryption, decryption and related checks. For RSA, padding and hash parameters are part of the operation choice; box operations also take the peers’ keys and a nonce.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

<a id="purpose-public-key"></a>
## Asymmetric encryption and keys

### Protected messages between peers

Peer keys and a nonce define the message context; open verifies and decrypts the received result.

- `crypto\crypto_box`
- `crypto\crypto_box_afternm`
- `crypto\crypto_box_beforenm`
- `crypto\crypto_box_beforenmbytes`
- `crypto\crypto_box_boxzerobytes`
- `crypto\crypto_box_detached`
- `crypto\crypto_box_detached_afternm`
- `crypto\crypto_box_easy`
- `crypto\crypto_box_easy_afternm`
- `crypto\crypto_box_keypair`
- `crypto\crypto_box_macbytes`
- `crypto\crypto_box_messagebytes_max`
- `crypto\crypto_box_noncebytes`
- `crypto\crypto_box_open`
- `crypto\crypto_box_open_afternm`
- `crypto\crypto_box_open_detached`
- `crypto\crypto_box_open_detached_afternm`
- `crypto\crypto_box_open_easy`
- `crypto\crypto_box_open_easy_afternm`
- `crypto\crypto_box_primitive`
- `crypto\crypto_box_publickeybytes`
- `crypto\crypto_box_seal`
- `crypto\crypto_box_seal_open`
- `crypto\crypto_box_sealbytes`
- `crypto\crypto_box_secretkeybytes`
- `crypto\crypto_box_seed_keypair`
- `crypto\crypto_box_seedbytes`
- `crypto\crypto_box_zerobytes`

### Public-key contexts

A context combines a key, its format and supported encryption and verification operations.

- `crypto\mbedtls_pk_can_do` — Tell if a context can do the operation given by type
- `crypto\mbedtls_pk_can_do_ext` — Tell if context can do the operation given by PSA algorithm
- `crypto\mbedtls_pk_check_pair`
- `crypto\mbedtls_pk_copy_from_psa` — Create a PK context starting from a key stored in PSA.
- `crypto\mbedtls_pk_copy_public_from_psa` — Create a PK context for the public key of a PSA key.
- `crypto\mbedtls_pk_debug`
- `crypto\mbedtls_pk_decrypt`
- `crypto\mbedtls_pk_ec` — Quick access to an EC context inside a PK context.
- `crypto\mbedtls_pk_encrypt` — Encrypt message (including padding if relevant).
- `crypto\mbedtls_pk_free` — Free the components of a #mbedtls_pk_context.
- `crypto\mbedtls_pk_get_bitlen` — Get the size in bits of the underlying key
- `crypto\mbedtls_pk_get_len` — Get the length in bytes of the underlying key
- `crypto\mbedtls_pk_get_name` — Access the type name
- `crypto\mbedtls_pk_get_psa_attributes` — Determine valid PSA attributes that can be used to import a key into PSA.
- `crypto\mbedtls_pk_get_type` — Get the key type
- `crypto\mbedtls_pk_import_into_psa` — Import a key into the PSA key store.
- `crypto\mbedtls_pk_info_from_type` — Return information associated with the given PK type
- `crypto\mbedtls_pk_init` — Initialize a #mbedtls_pk_context (as NONE).
- `crypto\mbedtls_pk_parse_key`
- `crypto\mbedtls_pk_parse_keyfile`
- `crypto\mbedtls_pk_parse_public_key` — Parse a public key in PEM or DER format
- `crypto\mbedtls_pk_parse_public_keyfile` — Load and parse a public key
- `crypto\mbedtls_pk_parse_subpubkey` — Parse a SubjectPublicKeyInfo DER structure
- `crypto\mbedtls_pk_restart_free` — Free the components of a restart context
- `crypto\mbedtls_pk_restart_init` — Initialize a restart context
- `crypto\mbedtls_pk_setup` — Initialize a PK context with the information given and allocates the type-specific PK subcontext.
- `crypto\mbedtls_pk_setup_opaque` — Initialize a PK context to wrap a PSA key.
- `crypto\mbedtls_pk_verify` — Verify signature (including padding if relevant).
- `crypto\mbedtls_pk_verify_ext` — Verify signature, with options. (Includes verification of the padding depending on type.)
- `crypto\mbedtls_pk_verify_restartable` — Restartable version of mbedtls_pk_verify()
- `crypto\mbedtls_pk_write_key_der`
- `crypto\mbedtls_pk_write_key_pem`
- `crypto\mbedtls_pk_write_pubkey`
- `crypto\mbedtls_pk_write_pubkey_der`
- `crypto\mbedtls_pk_write_pubkey_pem`
- `crypto\mbedtls_pkcs7_free` — Unallocate all PKCS #7 data and zeroize the memory.
- `crypto\mbedtls_pkcs7_init`
- `crypto\mbedtls_pkcs7_parse_der` — Parse a single DER formatted PKCS #7 detached signature.
- `crypto\psa_asymmetric_decrypt`
- `crypto\psa_asymmetric_encrypt` — Encrypt a short message with a public key.

### RSA: keys, padding and operations

The context stores key components and selected parameters; operations use that prepared context.

- `crypto\mbedtls_pk_rsa` — Quick access to an RSA context inside a PK context.
- `crypto\mbedtls_pk_setup_rsa_alt` — Initialize an RSA-alt context
- `crypto\mbedtls_rsa_check_privkey`
- `crypto\mbedtls_rsa_check_pub_priv`
- `crypto\mbedtls_rsa_check_pubkey` — This function checks if a context contains at least an RSA public key.
- `crypto\mbedtls_rsa_complete`
- `crypto\mbedtls_rsa_copy` — This function copies the components of an RSA context.
- `crypto\mbedtls_rsa_export` — This function exports the core parameters of an RSA key.
- `crypto\mbedtls_rsa_export_crt`
- `crypto\mbedtls_rsa_export_raw` — This function exports core parameters of an RSA key in raw big-endian binary format.
- `crypto\mbedtls_rsa_free` — This function frees the components of an RSA key.
- `crypto\mbedtls_rsa_gen_key` — This function generates an RSA keypair.
- `crypto\mbedtls_rsa_get_bitlen` — This function retrieves the length of the RSA modulus in bits.
- `crypto\mbedtls_rsa_get_len` — This function retrieves the length of RSA modulus in Bytes.
- `crypto\mbedtls_rsa_get_md_alg` — This function retrieves hash identifier of mbedtls_md_type_t type.
- `crypto\mbedtls_rsa_get_padding_mode` — This function retrieves padding mode of initialized RSA context.
- `crypto\mbedtls_rsa_import`
- `crypto\mbedtls_rsa_import_raw`
- `crypto\mbedtls_rsa_init` — This function initializes an RSA context.
- `crypto\mbedtls_rsa_pkcs1_decrypt` — This function performs an RSA operation, then removes the message padding.
- `crypto\mbedtls_rsa_pkcs1_encrypt` — This function adds the message padding, then performs an RSA operation.
- `crypto\mbedtls_rsa_pkcs1_verify` — This function performs a public RSA operation and checks the message digest.
- `crypto\mbedtls_rsa_private`
- `crypto\mbedtls_rsa_public` — This function performs an RSA public key operation.
- `crypto\mbedtls_rsa_rsaes_oaep_decrypt` — This function performs a PKCS#1 v2.1 OAEP decryption operation (RSAES-OAEP-DECRYPT).
- `crypto\mbedtls_rsa_rsaes_oaep_encrypt` — This function performs a PKCS#1 v2.1 OAEP encryption operation (RSAES-OAEP-ENCRYPT).
- `crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt` — This function performs a PKCS#1 v1.5 decryption operation (RSAES-PKCS1-v1_5-DECRYPT).
- `crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt` — This function performs a PKCS#1 v1.5 encryption operation (RSAES-PKCS1-v1_5-ENCRYPT).
- `crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify` — This function performs a PKCS#1 v1.5 verification operation (RSASSA-PKCS1-v1_5-VERIFY).
- `crypto\mbedtls_rsa_rsassa_pss_verify` — This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).
- `crypto\mbedtls_rsa_rsassa_pss_verify_ext` — This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).
- `crypto\mbedtls_rsa_self_test` — The RSA checkup routine.
- `crypto\mbedtls_rsa_set_padding`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
