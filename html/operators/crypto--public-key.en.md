# Asymmetric encryption and keys

Asymmetric encryption and keys — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |

<a id="purpose-public-key"></a>
## Asymmetric encryption and keys

- [`crypto\crypto_box`](../../docs/core_catalog/catalog/base_libsodium.lmx#L203)
- [`crypto\crypto_box_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L204)
- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L205)
- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L206)
- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L207)
- [`crypto\crypto_box_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L245)
- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L246)
- [`crypto\crypto_box_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L247)
- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L248)
- [`crypto\crypto_box_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L249)
- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L250)
- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L251)
- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L252)
- [`crypto\crypto_box_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L253)
- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L254)
- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L255)
- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L256)
- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L257)
- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L258)
- [`crypto\crypto_box_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L259)
- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L260)
- [`crypto\crypto_box_seal`](../../docs/core_catalog/catalog/base_libsodium.lmx#L261)
- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L262)
- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L263)
- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L264)
- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L265)
- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L266)
- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L267)
- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L877) — Tell if a context can do the operation given by type
- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L878) — Tell if context can do the operation given by PSA algorithm
- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L879)
- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L880) — Create a PK context starting from a key stored in PSA.
- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L881) — Create a PK context for the public key of a PSA key.
- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L882)
- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L883)
- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L884) — Quick access to an EC context inside a PK context.
- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L885) — Encrypt message (including padding if relevant).
- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L886) — Free the components of a #mbedtls_pk_context.
- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L887) — Get the size in bits of the underlying key
- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L888) — Get the length in bytes of the underlying key
- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L889) — Access the type name
- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L890) — Determine valid PSA attributes that can be used to import a key into PSA.
- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L891) — Get the key type
- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L892) — Import a key into the PSA key store.
- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L893) — Return information associated with the given PK type
- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L894) — Initialize a #mbedtls_pk_context (as NONE).
- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L895)
- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L896)
- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L897) — Parse a public key in PEM or DER format
- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L898) — Load and parse a public key
- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L899) — Parse a SubjectPublicKeyInfo DER structure
- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L900) — Free the components of a restart context
- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L901) — Initialize a restart context
- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L902) — Quick access to an RSA context inside a PK context.
- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L906) — Initialize a PK context with the information given and allocates the type-specific PK subcontext.
- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L907) — Initialize a PK context to wrap a PSA key.
- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L908) — Initialize an RSA-alt context
- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L912) — Verify signature (including padding if relevant).
- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L913) — Verify signature, with options. (Includes verification of the padding depending on type.)
- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L914) — Restartable version of mbedtls_pk_verify()
- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L915)
- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L916)
- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L917)
- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L918)
- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L919)
- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L928) — Unallocate all PKCS #7 data and zeroize the memory.
- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L929)
- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L930) — Parse a single DER formatted PKCS #7 detached signature.
- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L978)
- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L979)
- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L980) — This function checks if a context contains at least an RSA public key.
- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L981)
- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L982) — This function copies the components of an RSA context.
- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L983) — This function exports the core parameters of an RSA key.
- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L984)
- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L985) — This function exports core parameters of an RSA key in raw big-endian binary format.
- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L986) — This function frees the components of an RSA key.
- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L987) — This function generates an RSA keypair.
- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L988) — This function retrieves the length of the RSA modulus in bits.
- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L989) — This function retrieves the length of RSA modulus in Bytes.
- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L990) — This function retrieves hash identifier of mbedtls_md_type_t type.
- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L991) — This function retrieves padding mode of initialized RSA context.
- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L992)
- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L993)
- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L994) — This function initializes an RSA context.
- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L995) — This function performs an RSA operation, then removes the message padding.
- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L996) — This function adds the message padding, then performs an RSA operation.
- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L998) — This function performs a public RSA operation and checks the message digest.
- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L999)
- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1000) — This function performs an RSA public key operation.
- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1001) — This function performs a PKCS#1 v2.1 OAEP decryption operation (RSAES-OAEP-DECRYPT).
- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1002) — This function performs a PKCS#1 v2.1 OAEP encryption operation (RSAES-OAEP-ENCRYPT).
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1003) — This function performs a PKCS#1 v1.5 decryption operation (RSAES-PKCS1-v1_5-DECRYPT).
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1004) — This function performs a PKCS#1 v1.5 encryption operation (RSAES-PKCS1-v1_5-ENCRYPT).
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1006) — This function performs a PKCS#1 v1.5 verification operation (RSASSA-PKCS1-v1_5-VERIFY).
- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1009) — This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).
- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1010) — This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).
- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1011) — The RSA checkup routine.
- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1012)
- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1349)
- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1350) — Encrypt a short message with a public key.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
