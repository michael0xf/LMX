# Digital signatures

Digital signatures — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

A private key creates a signature and a public key verifies it. Detached variants pass the signature separately from the message. Point and scalar operations are separate families used as building blocks of cryptographic algorithms.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-signatures"></a>
## Digital signatures

### Ed25519 points and scalars

These operations perform group arithmetic and validate element representations.

- `crypto\crypto_core_ed25519_add`
- `crypto\crypto_core_ed25519_bytes`
- `crypto\crypto_core_ed25519_from_hash`
- `crypto\crypto_core_ed25519_from_uniform`
- `crypto\crypto_core_ed25519_hashbytes`
- `crypto\crypto_core_ed25519_is_valid_point`
- `crypto\crypto_core_ed25519_nonreducedscalarbytes`
- `crypto\crypto_core_ed25519_random`
- `crypto\crypto_core_ed25519_scalar_add`
- `crypto\crypto_core_ed25519_scalar_complement`
- `crypto\crypto_core_ed25519_scalar_invert`
- `crypto\crypto_core_ed25519_scalar_mul`
- `crypto\crypto_core_ed25519_scalar_negate`
- `crypto\crypto_core_ed25519_scalar_random`
- `crypto\crypto_core_ed25519_scalar_reduce`
- `crypto\crypto_core_ed25519_scalar_sub`
- `crypto\crypto_core_ed25519_scalarbytes`
- `crypto\crypto_core_ed25519_sub`
- `crypto\crypto_core_ed25519_uniformbytes`

### Ed25519 and EdDSA signatures

Key preparation, signing and verification use a matching variant and message format.

- `crypto\crypto_ed25519_check`
- `crypto\crypto_ed25519_key_pair`
- `crypto\crypto_ed25519_ph_check`
- `crypto\crypto_ed25519_ph_sign`
- `crypto\crypto_ed25519_sign`
- `crypto\crypto_eddsa_check`
- `crypto\crypto_eddsa_check_equation`
- `crypto\crypto_eddsa_key_pair`
- `crypto\crypto_eddsa_mul_add`
- `crypto\crypto_eddsa_reduce`
- `crypto\crypto_eddsa_scalarbase`
- `crypto\crypto_eddsa_sign`
- `crypto\crypto_eddsa_to_x25519`
- `crypto\crypto_eddsa_trim_scalar`
- `crypto\crypto_sign`
- `crypto\crypto_sign_bytes`
- `crypto\crypto_sign_detached`
- `crypto\crypto_sign_ed25519`
- `crypto\crypto_sign_ed25519_bytes`
- `crypto\crypto_sign_ed25519_detached`
- `crypto\crypto_sign_ed25519_keypair`
- `crypto\crypto_sign_ed25519_messagebytes_max`
- `crypto\crypto_sign_ed25519_open`
- `crypto\crypto_sign_ed25519_pk_to_curve25519`
- `crypto\crypto_sign_ed25519_publickeybytes`
- `crypto\crypto_sign_ed25519_secretkeybytes`
- `crypto\crypto_sign_ed25519_seed_keypair`
- `crypto\crypto_sign_ed25519_seedbytes`
- `crypto\crypto_sign_ed25519_sk_to_curve25519`
- `crypto\crypto_sign_ed25519_sk_to_pk`
- `crypto\crypto_sign_ed25519_sk_to_seed`
- `crypto\crypto_sign_ed25519_verify_detached`
- `crypto\crypto_sign_ed25519ph_final_create`
- `crypto\crypto_sign_ed25519ph_final_verify`
- `crypto\crypto_sign_ed25519ph_init`
- `crypto\crypto_sign_ed25519ph_statebytes`
- `crypto\crypto_sign_ed25519ph_update`
- `crypto\crypto_sign_edwards25519sha512batch`
- `crypto\crypto_sign_edwards25519sha512batch_keypair`
- `crypto\crypto_sign_edwards25519sha512batch_open`
- `crypto\crypto_sign_final_create`
- `crypto\crypto_sign_final_verify`
- `crypto\crypto_sign_init`
- `crypto\crypto_sign_keypair`
- `crypto\crypto_sign_messagebytes_max`
- `crypto\crypto_sign_open`
- `crypto\crypto_sign_primitive`
- `crypto\crypto_sign_publickeybytes`
- `crypto\crypto_sign_secretkeybytes`
- `crypto\crypto_sign_seed_keypair`
- `crypto\crypto_sign_seedbytes`
- `crypto\crypto_sign_statebytes`
- `crypto\crypto_sign_update`
- `crypto\crypto_sign_verify_detached`

### Signing and verification

Select a key and message or hash format; verification reports whether the signature is valid.

- `crypto\crypto_scalarmult_ed25519`
- `crypto\crypto_scalarmult_ed25519_base`
- `crypto\crypto_scalarmult_ed25519_base_noclamp`
- `crypto\crypto_scalarmult_ed25519_bytes`
- `crypto\crypto_scalarmult_ed25519_noclamp`
- `crypto\crypto_scalarmult_ed25519_scalarbytes`
- `crypto\crypto_sha512`
- `crypto\crypto_sha512_final`
- `crypto\crypto_sha512_hmac`
- `crypto\crypto_sha512_hmac_final`
- `crypto\crypto_sha512_hmac_init`
- `crypto\crypto_sha512_hmac_update`
- `crypto\crypto_sha512_init`
- `crypto\crypto_sha512_update`
- `crypto\crypto_x25519_to_eddsa`
- `crypto\mbedtls_lms_calculate_public_key`
- `crypto\mbedtls_lms_export_public_key` — This function exports an LMS public key from a LMS public context that already contains a public key.
- `crypto\mbedtls_lms_generate_private_key`
- `crypto\mbedtls_lms_import_public_key` — This function imports an LMS public key into a public LMS context.
- `crypto\mbedtls_lms_private_free`
- `crypto\mbedtls_lms_private_init`
- `crypto\mbedtls_lms_public_free` — This function uninitializes an LMS public context
- `crypto\mbedtls_lms_public_init` — This function initializes an LMS public context
- `crypto\mbedtls_lms_sign`
- `crypto\mbedtls_lms_verify` — This function verifies a LMS signature, using a LMS context that contains a public key.
- `crypto\mbedtls_mpi_safe_cond_assign` — Perform a safe conditional copy of MPI which doesn't reveal whether the condition was true or not.
- `crypto\mbedtls_pk_sign`
- `crypto\mbedtls_pk_sign_ext`
- `crypto\mbedtls_pk_sign_restartable`
- `crypto\mbedtls_pkcs7_signed_data_verify` — Verification of PKCS #7 signature against a caller-supplied certificate.
- `crypto\mbedtls_pkcs7_signed_hash_verify` — Verification of PKCS #7 signature against a caller-supplied certificate.
- `crypto\mbedtls_rsa_pkcs1_sign`
- `crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`
- `crypto\mbedtls_rsa_rsassa_pss_sign` — This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).
- `crypto\mbedtls_rsa_rsassa_pss_sign_ext` — This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).

### ECDSA signatures

An ECDSA context connects curve parameters, a key and the message hash.

- `crypto\mbedtls_ecdsa_can_do` — This function checks whether a given group can be used for ECDSA.
- `crypto\mbedtls_ecdsa_der_to_raw` — Convert an ECDSA signature from DER ASN.1 format to raw format.
- `crypto\mbedtls_ecdsa_free` — This function frees an ECDSA context.
- `crypto\mbedtls_ecdsa_from_keypair`
- `crypto\mbedtls_ecdsa_genkey` — This function generates an ECDSA keypair on the given curve.
- `crypto\mbedtls_ecdsa_init` — This function initializes an ECDSA context.
- `crypto\mbedtls_ecdsa_raw_to_der` — Convert an ECDSA signature from raw format to DER ASN.1 format.
- `crypto\mbedtls_ecdsa_read_signature` — This function reads and verifies an ECDSA signature.
- `crypto\mbedtls_ecdsa_read_signature_restartable` — This function reads and verifies an ECDSA signature, in a restartable way.
- `crypto\mbedtls_ecdsa_restart_free` — Free the components of a restart context.
- `crypto\mbedtls_ecdsa_restart_init` — Initialize a restart context.
- `crypto\mbedtls_ecdsa_sign` — This function computes the ECDSA signature of a previously-hashed message.
- `crypto\mbedtls_ecdsa_sign_det_ext` — This function computes the ECDSA signature of a previously-hashed message, deterministic version.
- `crypto\mbedtls_ecdsa_sign_det_restartable` — This function computes the ECDSA signature of a previously-hashed message, in a restartable way.
- `crypto\mbedtls_ecdsa_sign_restartable` — This function computes the ECDSA signature of a previously-hashed message, in a restartable way.
- `crypto\mbedtls_ecdsa_verify` — This function verifies the ECDSA signature of a previously-hashed message.
- `crypto\mbedtls_ecdsa_verify_restartable` — This function verifies the ECDSA signature of a previously-hashed message, in a restartable manner
- `crypto\mbedtls_ecdsa_write_signature` — This function computes the ECDSA signature and writes it to a buffer, serialized as defined in RFC-4492: Elliptic Curve Cryptography (ECC) Cipher Suites for Transport Layer Security (TLS).
- `crypto\mbedtls_ecdsa_write_signature_restartable`

### Signing messages and precomputed hashes

Different forms accept a whole message or a precomputed hash; the algorithm is explicit.

- `crypto\psa_mac_sign_finish` — Finish the calculation of the MAC of a message.
- `crypto\psa_mac_sign_setup` — Set up a multipart MAC calculation operation.
- `crypto\psa_sign_hash`
- `crypto\psa_sign_hash_abort` — Abort a sign hash operation.
- `crypto\psa_sign_hash_complete`
- `crypto\psa_sign_hash_get_num_ops` — Get the number of ops that a hash signing operation has taken so far.
- `crypto\psa_sign_hash_interruptible_operation_init`
- `crypto\psa_sign_hash_start`
- `crypto\psa_sign_message`
- `crypto\psa_verify_message` — Verify the signature of a message with a public key, using a hash-and-sign verification algorithm.
- `crypto\psa_verify_hash` — Verify the signature of a hash or short message using a public key.
- `crypto\psa_verify_hash_abort` — Abort a verify hash operation.
- `crypto\psa_verify_hash_complete`
- `crypto\psa_verify_hash_get_num_ops` — Get the number of ops that a hash verification operation has taken so far.
- `crypto\psa_verify_hash_interruptible_operation_init`
- `crypto\psa_verify_hash_start` — Start reading and verifying a hash or short message, in an interruptible manner.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
