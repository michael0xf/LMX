# Digital signatures

Digital signatures — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-signatures"></a>
## Digital signatures

- [`crypto\crypto_core_ed25519_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L268)
- [`crypto\crypto_core_ed25519_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L269)
- [`crypto\crypto_core_ed25519_from_hash`](../../docs/core_catalog/catalog/base_libsodium.lmx#L270)
- [`crypto\crypto_core_ed25519_from_uniform`](../../docs/core_catalog/catalog/base_libsodium.lmx#L271)
- [`crypto\crypto_core_ed25519_hashbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L272)
- [`crypto\crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/catalog/base_libsodium.lmx#L273)
- [`crypto\crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L274)
- [`crypto\crypto_core_ed25519_random`](../../docs/core_catalog/catalog/base_libsodium.lmx#L275)
- [`crypto\crypto_core_ed25519_scalar_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L276)
- [`crypto\crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/catalog/base_libsodium.lmx#L277)
- [`crypto\crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/catalog/base_libsodium.lmx#L278)
- [`crypto\crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/catalog/base_libsodium.lmx#L279)
- [`crypto\crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/catalog/base_libsodium.lmx#L280)
- [`crypto\crypto_core_ed25519_scalar_random`](../../docs/core_catalog/catalog/base_libsodium.lmx#L281)
- [`crypto\crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/catalog/base_libsodium.lmx#L282)
- [`crypto\crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L283)
- [`crypto\crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L284)
- [`crypto\crypto_core_ed25519_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L285)
- [`crypto\crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L286)
- [`crypto\crypto_ed25519_check`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L62)
- [`crypto\crypto_ed25519_key_pair`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L63)
- [`crypto\crypto_ed25519_ph_check`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L65)
- [`crypto\crypto_ed25519_ph_sign`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L66)
- [`crypto\crypto_ed25519_sign`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L67)
- [`crypto\crypto_eddsa_check`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L68)
- [`crypto\crypto_eddsa_check_equation`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L69)
- [`crypto\crypto_eddsa_key_pair`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L70)
- [`crypto\crypto_eddsa_mul_add`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L71)
- [`crypto\crypto_eddsa_reduce`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L72)
- [`crypto\crypto_eddsa_scalarbase`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L73)
- [`crypto\crypto_eddsa_sign`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L74)
- [`crypto\crypto_eddsa_to_x25519`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L75)
- [`crypto\crypto_eddsa_trim_scalar`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L76)
- [`crypto\crypto_scalarmult_ed25519`](../../docs/core_catalog/catalog/base_libsodium.lmx#L602)
- [`crypto\crypto_scalarmult_ed25519_base`](../../docs/core_catalog/catalog/base_libsodium.lmx#L603)
- [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/catalog/base_libsodium.lmx#L604)
- [`crypto\crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L605)
- [`crypto\crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/catalog/base_libsodium.lmx#L606)
- [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L607)
- [`crypto\crypto_sha512`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L85)
- [`crypto\crypto_sha512_final`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L86)
- [`crypto\crypto_sha512_hmac`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L89)
- [`crypto\crypto_sha512_hmac_final`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L90)
- [`crypto\crypto_sha512_hmac_init`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L91)
- [`crypto\crypto_sha512_hmac_update`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L92)
- [`crypto\crypto_sha512_init`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L93)
- [`crypto\crypto_sha512_update`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L94)
- [`crypto\crypto_sign`](../../docs/core_catalog/catalog/base_libsodium.lmx#L671)
- [`crypto\crypto_sign_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L672)
- [`crypto\crypto_sign_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L673)
- [`crypto\crypto_sign_ed25519`](../../docs/core_catalog/catalog/base_libsodium.lmx#L674)
- [`crypto\crypto_sign_ed25519_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L675)
- [`crypto\crypto_sign_ed25519_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L676)
- [`crypto\crypto_sign_ed25519_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L677)
- [`crypto\crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L678)
- [`crypto\crypto_sign_ed25519_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L679)
- [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/catalog/base_libsodium.lmx#L680)
- [`crypto\crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L681)
- [`crypto\crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L682)
- [`crypto\crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L683)
- [`crypto\crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L684)
- [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/catalog/base_libsodium.lmx#L685)
- [`crypto\crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/catalog/base_libsodium.lmx#L686)
- [`crypto\crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/catalog/base_libsodium.lmx#L687)
- [`crypto\crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L688)
- [`crypto\crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/catalog/base_libsodium.lmx#L689)
- [`crypto\crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L690)
- [`crypto\crypto_sign_ed25519ph_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L691)
- [`crypto\crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L692)
- [`crypto\crypto_sign_ed25519ph_update`](../../docs/core_catalog/catalog/base_libsodium.lmx#L693)
- [`crypto\crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/catalog/base_libsodium.lmx#L694)
- [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L695)
- [`crypto\crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L696)
- [`crypto\crypto_sign_final_create`](../../docs/core_catalog/catalog/base_libsodium.lmx#L697)
- [`crypto\crypto_sign_final_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L698)
- [`crypto\crypto_sign_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L699)
- [`crypto\crypto_sign_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L700)
- [`crypto\crypto_sign_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L701)
- [`crypto\crypto_sign_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L702)
- [`crypto\crypto_sign_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L703)
- [`crypto\crypto_sign_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L704)
- [`crypto\crypto_sign_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L705)
- [`crypto\crypto_sign_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L706)
- [`crypto\crypto_sign_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L707)
- [`crypto\crypto_sign_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L708)
- [`crypto\crypto_sign_update`](../../docs/core_catalog/catalog/base_libsodium.lmx#L709)
- [`crypto\crypto_sign_verify_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L710)
- [`crypto\crypto_x25519_to_eddsa`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L104)
- [`crypto\mbedtls_ecdsa_can_do`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L582) — This function checks whether a given group can be used for ECDSA.
- [`crypto\mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L583) — Convert an ECDSA signature from DER ASN.1 format to raw format.
- [`crypto\mbedtls_ecdsa_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L584) — This function frees an ECDSA context.
- [`crypto\mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L585)
- [`crypto\mbedtls_ecdsa_genkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L586) — This function generates an ECDSA keypair on the given curve.
- [`crypto\mbedtls_ecdsa_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L587) — This function initializes an ECDSA context.
- [`crypto\mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L588) — Convert an ECDSA signature from raw format to DER ASN.1 format.
- [`crypto\mbedtls_ecdsa_read_signature`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L589) — This function reads and verifies an ECDSA signature.
- [`crypto\mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L590) — This function reads and verifies an ECDSA signature, in a restartable way.
- [`crypto\mbedtls_ecdsa_restart_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L591) — Free the components of a restart context.
- [`crypto\mbedtls_ecdsa_restart_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L592) — Initialize a restart context.
- [`crypto\mbedtls_ecdsa_sign`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L593) — This function computes the ECDSA signature of a previously-hashed message.
- [`crypto\mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L594) — This function computes the ECDSA signature of a previously-hashed message, deterministic version.
- [`crypto\mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L595) — This function computes the ECDSA signature of a previously-hashed message, in a restartable way.
- [`crypto\mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L596) — This function computes the ECDSA signature of a previously-hashed message, in a restartable way.
- [`crypto\mbedtls_ecdsa_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L597) — This function verifies the ECDSA signature of a previously-hashed message.
- [`crypto\mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L598) — This function verifies the ECDSA signature of a previously-hashed message, in a restartable manner
- [`crypto\mbedtls_ecdsa_write_signature`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L599) — This function computes the ECDSA signature and writes it to a buffer, serialized as defined in RFC-4492: Elliptic Curve Cryptography (ECC) Cipher Suites for Transport Layer Security (TLS).
- [`crypto\mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L600)
- [`crypto\mbedtls_lms_calculate_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L719)
- [`crypto\mbedtls_lms_export_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L720) — This function exports an LMS public key from a LMS public context that already contains a public key.
- [`crypto\mbedtls_lms_generate_private_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L721)
- [`crypto\mbedtls_lms_import_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L722) — This function imports an LMS public key into a public LMS context.
- [`crypto\mbedtls_lms_private_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L723)
- [`crypto\mbedtls_lms_private_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L724)
- [`crypto\mbedtls_lms_public_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L725) — This function uninitializes an LMS public context
- [`crypto\mbedtls_lms_public_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L726) — This function initializes an LMS public context
- [`crypto\mbedtls_lms_sign`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L727)
- [`crypto\mbedtls_lms_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L728) — This function verifies a LMS signature, using a LMS context that contains a public key.
- [`crypto\mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L808) — Perform a safe conditional copy of MPI which doesn't reveal whether the condition was true or not.
- [`crypto\mbedtls_pk_sign`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L909)
- [`crypto\mbedtls_pk_sign_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L910)
- [`crypto\mbedtls_pk_sign_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L911)
- [`crypto\mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L931) — Verification of PKCS #7 signature against a caller-supplied certificate.
- [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L932) — Verification of PKCS #7 signature against a caller-supplied certificate.
- [`crypto\mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L997)
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1005)
- [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1007) — This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).
- [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1008) — This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).
- [`crypto\psa_mac_sign_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1456) — Finish the calculation of the MAC of a message.
- [`crypto\psa_mac_sign_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1457) — Set up a multipart MAC calculation operation.
- [`crypto\psa_sign_hash`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1498)
- [`crypto\psa_sign_hash_abort`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1499) — Abort a sign hash operation.
- [`crypto\psa_sign_hash_complete`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1500)
- [`crypto\psa_sign_hash_get_num_ops`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1501) — Get the number of ops that a hash signing operation has taken so far.
- [`crypto\psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1502)
- [`crypto\psa_sign_hash_start`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1503)
- [`crypto\psa_sign_message`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1504)
- [`crypto\psa_verify_message`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1511) — Verify the signature of a message with a public key, using a hash-and-sign verification algorithm.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
