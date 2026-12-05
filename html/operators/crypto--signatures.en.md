# Digital signatures

Digital signatures — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `p`, `q`, `r`, `h` | Add/sub reads encoded points p/q and writes r; from_hash/from_uniform maps h to a point. Bytes/hashbytes/uniformbytes return the sizes. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Scalar operations use 32-byte scalars. Reduce reads 64 bytes and writes 32; random creates a scalar, while complement/invert/negate writes a separate result. |

- [`crypto\crypto_core_ed25519_add`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7350)
- [`crypto\crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4136)
- [`crypto\crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7364)
- [`crypto\crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7377)
- [`crypto\crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4142)
- [`crypto\crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7390)
- [`crypto\crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4148)
- [`crypto\crypto_core_ed25519_random`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7402)
- [`crypto\crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7414)
- [`crypto\crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7428)
- [`crypto\crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7441)
- [`crypto\crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7454)
- [`crypto\crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7468)
- [`crypto\crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7481)
- [`crypto\crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7493)
- [`crypto\crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7506)
- [`crypto\crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4154)
- [`crypto\crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7520)
- [`crypto\crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4160)

### Ed25519 and EdDSA signatures

Key preparation, signing and verification use a matching variant and message format.

| Arguments | Purpose and use |
| --- | --- |
| `secret_key`, `sk`, `public_key`, `pk`, `seed` | Keypair writes secret key[64] and public key[32] from seed[32]. Sign takes the secret key, while check/verify takes the public key. |
| `message`, `message_size`, `m`, `mlen`, `message_hash`, `state` | The ordinary form reads message bytes; Monocypher ph form takes a 64-byte prehash. Incremental libsodium ph form stores hashing in state. |
| `signature`, `sig`, `siglen_p`, `sm`, `smlen_p`, `smlen`, `mlen_p` | A detached signature is 64 bytes; signed-message form combines signature and message. Sign writes the result, while open recovers m and its length. |
| `h_ram`, `r`, `a`, `b`, `c`, `reduced`, `expanded`, `point`, `scalar`, `in`, `out` | Low-level EdDSA operations work with points and scalars. Reduce maps expanded[64] to reduced[32]; mul_add computes r = a × b + c for 32-byte scalars. |
| `x25519`, `eddsa`, `curve25519_pk`, `ed25519_pk`, `curve25519_sk`, `ed25519_sk` | Conversion takes a source-scheme key and writes the target representation; public/private forms use different functions. |

- [`crypto\crypto_ed25519_check`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L825)
- [`crypto\crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L840)
- [`crypto\crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L854)
- [`crypto\crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L868)
- [`crypto\crypto_ed25519_sign`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L882)
- [`crypto\crypto_eddsa_check`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L897)
- [`crypto\crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L912)
- [`crypto\crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L926)
- [`crypto\crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L940)
- [`crypto\crypto_eddsa_reduce`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L955)
- [`crypto\crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L968)
- [`crypto\crypto_eddsa_sign`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L981)
- [`crypto\crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L996)
- [`crypto\crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1009)
- [`crypto\crypto_sign`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10034)
- [`crypto\crypto_sign_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5396)
- [`crypto\crypto_sign_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10050)
- [`crypto\crypto_sign_ed25519`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10066)
- [`crypto\crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5402)
- [`crypto\crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10082)
- [`crypto\crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10098)
- [`crypto\crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5408)
- [`crypto\crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10111)
- [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10127)
- [`crypto\crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5414)
- [`crypto\crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5420)
- [`crypto\crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10140)
- [`crypto\crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5426)
- [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10154)
- [`crypto\crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10167)
- [`crypto\crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10180)
- [`crypto\crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10193)
- [`crypto\crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10208)
- [`crypto\crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10223)
- [`crypto\crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10237)
- [`crypto\crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5432)
- [`crypto\crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10249)
- [`crypto\crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10263)
- [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10279)
- [`crypto\crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10292)
- [`crypto\crypto_sign_final_create`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10308)
- [`crypto\crypto_sign_final_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10323)
- [`crypto\crypto_sign_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10337)
- [`crypto\crypto_sign_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10349)
- [`crypto\crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5438)
- [`crypto\crypto_sign_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10362)
- [`crypto\crypto_sign_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10378)
- [`crypto\crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5444)
- [`crypto\crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5450)
- [`crypto\crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10389)
- [`crypto\crypto_sign_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5456)
- [`crypto\crypto_sign_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5462)
- [`crypto\crypto_sign_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10403)
- [`crypto\crypto_sign_verify_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10417)

### Signing and verification

Select a key and message or hash format; verification reports whether the signature is valid.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `priv_ctx`, `key`, `pk_type`, `type`, `otstype`, `rs_ctx` | A PK/RSA/LMS context selects the key and signature scheme; LMS type/otstype selects tree and one-time-signature parameters, and a restart context retains work. |
| `message`, `message_size`, `msg`, `msg_size`, `hash`, `hash_len`, `hashlen`, `md_alg` | Message forms take input bytes; hash forms take a completed digest and its algorithm. Lengths are bytes. |
| `sig`, `sig_size`, `sig_len`, `saltlen` | Sign writes a signature into a buffer of capacity sig_size; sig_len receives its length. RSA-PSS saltlen selects salt length. |
| `seed`, `seed_size`, `f_rng`, `p_rng` | LMS generation takes a seed and its length; operations requiring randomness take an RNG with its state. |
| `n`, `p`, `q`, `eddsa`, `x25519`, `X`, `Y`, `assign` | Ed25519 scalarmult reads n/p and writes q; conversion writes an EdDSA key from X25519. MPI conditional assign copies Y to X when assign selects it. |
| `hmac`, `key_size`, `data`, `datalen`, `pkcs7`, `cert` | The SHA-512/HMAC helper takes key and data; PKCS#7 verification takes a signed-data object, certificate and external message or hash. |
| `key_len` | `lms_export_public_key` output: bytes written to the public-key buffer. |

- [`crypto\crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9509)
- [`crypto\crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9523)
- [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9536)
- [`crypto\crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5204)
- [`crypto\crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9549)
- [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5210)
- [`crypto\crypto_sha512`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1118)
- [`crypto\crypto_sha512_final`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1132)
- [`crypto\crypto_sha512_hmac`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1181)
- [`crypto\crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1197)
- [`crypto\crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1210)
- [`crypto\crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1224)
- [`crypto\crypto_sha512_init`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1238)
- [`crypto\crypto_sha512_update`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1250)
- [`crypto\crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1383)
- [`crypto\mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14110)
- [`crypto\mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14123) — This function exports an LMS public key from a LMS public context that already contains a public key.
- [`crypto\mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14138)
- [`crypto\mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14156) — This function imports an LMS public key into a public LMS context.
- [`crypto\mbedtls_lms_private_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14170)
- [`crypto\mbedtls_lms_private_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14182)
- [`crypto\mbedtls_lms_public_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14194) — This function uninitializes an LMS public context
- [`crypto\mbedtls_lms_public_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14206) — This function initializes an LMS public context
- [`crypto\mbedtls_lms_sign`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14218)
- [`crypto\mbedtls_lms_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14237) — This function verifies a LMS signature, using a LMS context that contains a public key.
- [`crypto\mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15158) — Perform a safe conditional copy of MPI which doesn't reveal whether the condition was true or not.
- [`crypto\mbedtls_pk_sign`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16366)
- [`crypto\mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16386)
- [`crypto\mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16407)
- [`crypto\mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16728) — Verification of PKCS #7 signature against a caller-supplied certificate.
- [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16743) — Verification of PKCS #7 signature against a caller-supplied certificate.
- [`crypto\mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17516)
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17654)
- [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17688) — This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).
- [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17706) — This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).

### ECDSA signatures

An ECDSA context connects curve parameters, a key and the message hash.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `grp`, `gid`, `bits`, `d`, `Q`, `rs_ctx` | The ECDSA context/group selects the curve; d is the private scalar for sign, and Q is the public point for verify. A restart context retains work between steps. |
| `hash`, `hlen`, `buf`, `blen`, `md_alg`, `f_rng`, `p_rng`, `f_rng_blind`, `p_rng_blind` | The signature is computed for a completed hash; md_alg selects hashing in the deterministic scheme. RNG and blinding RNG take their associated states. |
| `r`, `s`, `sig`, `slen`, `sig_size` | Low-level sign/verify uses an MPI r/s pair; read/write_signature uses an encoded signature with length/capacity. |
| `der`, `der_len`, `der_size`, `raw`, `raw_size`, `raw_len` | DER/raw conversion reads the source and writes the target, with separate input size, output capacity and actual length. |

- [`crypto\mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12314) — This function checks whether a given group can be used for ECDSA.
- [`crypto\mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12326) — Convert an ECDSA signature from DER ASN.1 format to raw format.
- [`crypto\mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12343) — This function frees an ECDSA context.
- [`crypto\mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12355)
- [`crypto\mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12368) — This function generates an ECDSA keypair on the given curve.
- [`crypto\mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12383) — This function initializes an ECDSA context.
- [`crypto\mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12395) — Convert an ECDSA signature from raw format to DER ASN.1 format.
- [`crypto\mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12412) — This function reads and verifies an ECDSA signature.
- [`crypto\mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12428) — This function reads and verifies an ECDSA signature, in a restartable way.
- [`crypto\mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12445) — Free the components of a restart context.
- [`crypto\mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12457) — Initialize a restart context.
- [`crypto\mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12469) — This function computes the ECDSA signature of a previously-hashed message.
- [`crypto\mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12488) — This function computes the ECDSA signature of a previously-hashed message, deterministic version.
- [`crypto\mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12508) — This function computes the ECDSA signature of a previously-hashed message, in a restartable way.
- [`crypto\mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12529) — This function computes the ECDSA signature of a previously-hashed message, in a restartable way.
- [`crypto\mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12551) — This function verifies the ECDSA signature of a previously-hashed message.
- [`crypto\mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12568) — This function verifies the ECDSA signature of a previously-hashed message, in a restartable manner
- [`crypto\mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12586) — This function computes the ECDSA signature and writes it to a buffer, serialized as defined in RFC-4492: Elliptic Curve Cryptography (ECC) Cipher Suites for Transport Layer Security (TLS).
- [`crypto\mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12606)

### Signing messages and precomputed hashes

Different forms accept a whole message or a precomputed hash; the algorithm is explicit.

| Arguments | Purpose and use |
| --- | --- |
| `key`, `alg`, `operation` | Key is a PSA key ID, and alg selects the scheme. Operation stores interruptible sign/verify or incremental MAC state in the corresponding functions. |
| `input`, `input_length`, `hash`, `hash_length` | Sign/verify_message takes message bytes; sign/verify_hash takes a completed digest. Lengths are bytes. |
| `signature`, `signature_size`, `signature_length`, `mac`, `mac_size`, `mac_length` | Sign/finish writes a result with explicit capacity; verify reads a signature. Output length pointers receive the actual size. |

- [`crypto\psa_mac_sign_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22735) — Finish the calculation of the MAC of a message.
- [`crypto\psa_mac_sign_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22750) — Set up a multipart MAC calculation operation.
- [`crypto\psa_sign_hash`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23290)
- [`crypto\psa_sign_hash_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23308) — Abort a sign hash operation.
- [`crypto\psa_sign_hash_complete`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23320)
- [`crypto\psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23335) — Get the number of ops that a hash signing operation has taken so far.
- [`crypto\psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23347)
- [`crypto\psa_sign_hash_start`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23358)
- [`crypto\psa_sign_message`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23374)
- [`crypto\psa_verify_message`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23474) — Verify the signature of a message with a public key, using a hash-and-sign verification algorithm.
- [`crypto\psa_verify_hash`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23392) — Verify the signature of a hash or short message using a public key.
- [`crypto\psa_verify_hash_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23409) — Abort a verify hash operation.
- [`crypto\psa_verify_hash_complete`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23421)
- [`crypto\psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23433) — Get the number of ops that a hash verification operation has taken so far.
- [`crypto\psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23445)
- [`crypto\psa_verify_hash_start`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23456) — Start reading and verifying a hash or short message, in an interruptible manner.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
