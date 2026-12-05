# Cryptography

Cryptography — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Cryptographic operations are grouped by task: protect contents, authenticate data, agree on a key or derive a key from a password. In each group, select an algorithm and its sizes before preparing keys and working state; clear sensitive buffers after use.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

## Related groups

- [Certificates](crypto-certificate.en.md) — `crypto\certificate`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Passwords and key derivation](crypto--passwords.en.md) | 191 |
| [Key agreement](crypto--key-exchange.en.md) | 93 |
| [Asymmetric encryption and keys](crypto--public-key.en.md) | 101 |
| [Symmetric ciphers](crypto--symmetric.en.md) | 223 |
| [Authenticated encryption](crypto--aead.en.md) | 166 |
| [Message authentication](crypto--mac.en.md) | 99 |
| [Cryptographic hashes](crypto--hashing.en.md) | 195 |
| [Digital signatures](crypto--signatures.en.md) | 143 |
| [Elliptic curves](crypto--elliptic-curves.en.md) | 74 |
| [Encoding and parsing](crypto--encoding.en.md) | 67 |
| [Memory and secret clearing](crypto--memory.en.md) | 47 |
| [Configuration and diagnostics](crypto--configuration.en.md) | 56 |

## Contents

- [Entropy and randomness](#purpose-randomness)
- [Key storage and attributes](#purpose-keys)
- [Key encapsulation](#purpose-encapsulation)
- [Key wrapping](#purpose-key-wrap)
- [Multiple-precision arithmetic](#purpose-big-integers)
- [Secure session identifiers](#purpose-session-identity)

<a id="purpose-randomness"></a>
## Entropy and randomness

An entropy source prepares a generator that produces random bytes or values in a requested range.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`ctx` is the CTR-DRBG context that free clears and releases.

- [`crypto\mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11482) — This function resets CTR_DRBG context to the state immediately after initial call of mbedtls_ctr_drbg_init().

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`ctx` is storage for a CTR-DRBG context; init prepares it for a subsequent seed call.

- [`crypto\mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11494) — This function initializes the CTR_DRBG context, and prepares it for mbedtls_ctr_drbg_seed() or mbedtls_ctr_drbg_free().

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `p_rng`, `f_entropy`, `p_entropy` | CTR-DRBG stores state in ctx; the entropy callback receives p_entropy. Random uses this context as p_rng. |
| `output`, `output_len`, `output_size`, `olen` | The output buffer receives random bytes. Length/capacity is in bytes; olen receives the amount actually obtained. |
| `additional`, `add_len`, `custom`, `len`, `seed`, `seed_size`, `perso`, `perso_size`, `data` | Additional input, seed and personalization use separate buffers and byte lengths. |
| `path`, `verbose` | Path selects the seed file; verbose enables detailed self-test output. |

- [`crypto\mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11506)
- [`crypto\mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11520) — This function updates a CTR_DRBG instance with additional data and uses it to generate random data.
- [`crypto\mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11536) — This function reseeds the CTR_DRBG context, that is extracts data from the entropy source.
- [`crypto\mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11550)
- [`crypto\mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9194) — The CTR_DRBG checkup routine.
- [`crypto\mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11618) — This function updates the state of the CTR_DRBG context.
- [`crypto\mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11632) — This function reads and updates a seed file.
- [`crypto\mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11645) — This function writes a seed file.
- [`crypto\mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16758) — Platform-specific entropy poll callback
- [`crypto\mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17109) — Inject an initial entropy seed for the random generator into secure storage.
- [`crypto\psa_generate_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22138)
- [`crypto\psa_random_deplete`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23092) — Force a reseed of the PSA random generator the next time it is used.
- [`crypto\psa_random_reseed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23103)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `len` | Context selects CTR-DRBG; len sets entropy or nonce length in bytes for the corresponding setter. |
| `resistance`, `enabled`, `interval` | Prediction resistance enables reseeding before generation; interval specifies requests between automatic reseeds. |

- [`crypto\mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11566) — This function sets the amount of entropy grabbed on each seed or reseed.
- [`crypto\mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11579) — This function sets the amount of entropy grabbed as a nonce for the initial seeding.
- [`crypto\mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11592) — This function turns prediction resistance on or off.
- [`crypto\mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11605) — This function sets the reseed interval.
- [`crypto\psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23116) — Enable or disable prediction resistance in the PSA random generator.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `context`, `p_rng` | Random-source state required by the corresponding PSA/Mbed TLS callback interface. |
| `output`, `output_size`, `output_length` | The random-byte output buffer, its capacity and an output pointer for actual written length. |

- [`crypto\mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17068) — External random generator function, implemented by the platform.
- [`crypto\mbedtls_psa_get_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17083)

<a id="purpose-keys"></a>
## Key storage and attributes

Key attributes specify algorithm, size, permitted uses and lifetime; import and export use its representation.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `attributes`, `key`, `key_id`, `handle` | Attributes holds key metadata; a key ID/handle selects the key whose properties are queried. |
| `data`, `data_size`, `data_length`, `lifetime`, `slot_number` | Outputs receive domain parameters or key-storage details. Data_size is byte capacity, and data_length is the written length. |
| `f`, `modes`, `types`, `oid`, `desc`, `stats` | APR crypto context f determines available modes/types; an OID is converted to desc. Stats receives PSA statistics. |

- [`crypto\apr_crypto_get_block_key_modes`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3919) — Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.
- [`crypto\apr_crypto_get_block_key_types`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3932) — Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.
- [`crypto\mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15706) — Translate Extended Key Usage OID into description
- [`crypto\mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17097) — Get statistics about resource consumption related to the PSA keystore.
- [`crypto\mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17122) — Platform function to obtain the location and slot number of a built-in key.
- [`crypto\mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20296) — Check whether a key identifier is null.
- [`crypto\psa_get_key_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22151) — Retrieve the algorithm policy from key attributes.
- [`crypto\psa_get_key_attributes`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22163) — Retrieve the attributes of a key.
- [`crypto\psa_get_key_bits`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22176) — Retrieve the key size from key attributes.
- [`crypto\psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22188)
- [`crypto\psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22203) — Retrieve the enrollment algorithm policy from key attributes.
- [`crypto\psa_get_key_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22215) — Retrieve the key identifier from key attributes.
- [`crypto\psa_get_key_lifetime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22227) — Retrieve the lifetime from key attributes.
- [`crypto\psa_get_key_slot_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22239) — Retrieve the slot number where a key is stored.
- [`crypto\psa_get_key_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22252) — Retrieve the key type from key attributes.
- [`crypto\psa_get_key_usage_flags`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22264) — Retrieve the usage flags from key attributes.
- [`crypto\psa_key_handle_is_null`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22659) — Check whether a handle is null.
- [`crypto\psa_key_id_is_builtin`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22671) — Test whether a key identifier belongs to the builtin key range.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `attributes`, `key`, `key_id`, `source_key`, `target_key`, `handle` | Attributes specifies a new or imported key. Source_key is the source ID; target_key/key/handle receives a created ID where declared as an output pointer. |
| `data`, `data_size`, `data_length` | Import reads key bytes; export fills a data_size-byte buffer and reports data_length. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Additional generation parameters use the selected algorithm’s format and a separate byte length. |
| `id1`, `id2`, `unused`, `usage_flags` | IDs are compared as key/owner identifiers; usage_flags specifies permitted operations. |
| APR: `key`, `rec`, `f`, `p` | Rec describes the key to create, f selects a crypto context and p a pool; key receives the APR key object. |

- [`crypto\apr_crypto_key`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3973) — Create a key from the provided secret or passphrase.
- [`crypto\mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14097) — Compare two key owner identifiers.
- [`crypto\mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17136) — Register a key that is already present in a secure element.
- [`crypto\mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20283) — Compare two key identifiers.
- [`crypto\mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20308) — Utility to initialize a key identifier at runtime.
- [`crypto\psa_clear_key_slot_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21894) — Remove the slot number attribute from a key attribute structure.
- [`crypto\psa_copy_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21918) — Make a copy of a key.
- [`crypto\psa_export_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22052) — Export a key in binary format.
- [`crypto\psa_export_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22067) — Export a public key or the public part of a key pair in binary format.
- [`crypto\psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22082)
- [`crypto\psa_generate_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22094) — Generate a key or key pair.
- [`crypto\psa_generate_key_custom`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22107) — Generate a key or key pair using custom production parameters.
- [`crypto\psa_generate_key_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22123)
- [`crypto\psa_import_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22401) — Import a key in binary format.
- [`crypto\psa_open_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22823) — Open a handle to an existing persistent key.
- [`crypto\psa_purge_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23080) — Remove non-essential copies of key material from memory.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `attributes`, `key`, `owner` | The attributes object receives PSA key properties; owner sets the service-key-ID owner. |
| `alg`, `alg2`, `bits`, `type`, `usage_flags` | Algorithms, key width in bits, type and permitted operations use the corresponding PSA constants. |
| `lifetime`, `slot_number`, `data`, `data_length` | Lifetime/slot selects storage; domain parameters use a buffer with a byte length. |

- [`crypto\mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17773) — Set the owner identifier of a key.
- [`crypto\psa_set_key_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23171) — Declare the permitted algorithm policy for a key.
- [`crypto\psa_set_key_bits`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23184) — Declare the size of a key.
- [`crypto\psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23197)
- [`crypto\psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23212) — Declare the enrollment algorithm for a key.
- [`crypto\psa_set_key_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23225) — Declare a key as persistent and set its key identifier.
- [`crypto\psa_set_key_lifetime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23238) — Set the location of a persistent key.
- [`crypto\psa_set_key_slot_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23251) — Choose the slot number where a key is stored.
- [`crypto\psa_set_key_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23264) — Declare the type of a key.
- [`crypto\psa_set_key_usage_flags`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23277) — Declare usage flags for a key.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`handle` is closed with psa_close_key; `key` is destroyed with psa_destroy_key. These are distinct operations on a handle and the key itself.

- [`crypto\psa_close_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21906) — Close a key handle.
- [`crypto\psa_destroy_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22040)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

Init functions take no arguments and return an empty attributes/policy value. In reset, `attributes` is the mutable object whose properties are cleared.

- [`crypto\psa_key_attributes_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22439)
- [`crypto\psa_key_policy_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22683)
- [`crypto\psa_reset_key_attributes`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23159) — Reset a key attribute structure to a freshly initialized state.

<a id="purpose-encapsulation"></a>
## Key encapsulation

Encapsulation produces a shared secret and a transmitted message; decapsulation recovers the secret from that message and a private key.

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk` | Keypair writes public/secret keys; encapsulate reads pk, and decapsulate reads sk. |
| `ct`, `ss` | Encapsulate writes ciphertext ct and shared secret ss; decapsulate reads ct and recovers ss. |
| `seed` | A seed selects deterministic pair creation or encapsulation; its size depends on the selected variant and operation. |
| publickeybytes / secretkeybytes / ciphertextbytes / sharedsecretbytes / seedbytes | These queries take no arguments and return byte sizes for their family. |

- [`crypto\crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4634)
- [`crypto\crypto_kem_dec`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8661)
- [`crypto\crypto_kem_enc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8675)
- [`crypto\crypto_kem_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8689)
- [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4640)
- [`crypto\crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8702)
- [`crypto\crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8716)
- [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8730)
- [`crypto\crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8745)
- [`crypto\crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4646)
- [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4652)
- [`crypto\crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8758)
- [`crypto\crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4658)
- [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4664)
- [`crypto\crypto_kem_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8772)
- [`crypto\crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4670)
- [`crypto\crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4676)
- [`crypto\crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8783)
- [`crypto\crypto_kem_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4682)
- [`crypto\crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4688)
- [`crypto\crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4694)
- [`crypto\crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8797)
- [`crypto\crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8811)
- [`crypto\crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8825)
- [`crypto\crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8840)
- [`crypto\crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4700)
- [`crypto\crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4706)
- [`crypto\crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8853)
- [`crypto\crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4712)
- [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4718)

<a id="purpose-key-wrap"></a>
## Key wrapping

Key wrapping protects key material for storage or transfer under another key.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `cipher`, `key`, `keybits`, `is_wrap` | A NIST-KW context is prepared with the wrapping key; keybits is bits, and is_wrap selects wrap or unwrap preparation. |
| `mode`, `input`, `in_len` | Mode selects KW or KWP; input contains bytes to wrap or unwrap, and in_len counts them. |
| `output`, `out_size`, `out_len` | The output buffer has out_size bytes; out_len receives the size of the recovered key material or wrapped result. |
| `verbose` | A nonzero value enables detailed self-test output. |

- [`crypto\mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15551) — This function releases and clears the specified key wrapping context and underlying cipher sub-context.
- [`crypto\mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15563) — This function initializes the specified key wrapping context to make references valid and prepare the context for mbedtls_nist_kw_setkey() or mbedtls_nist_kw_free().
- [`crypto\mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9330) — The key wrapping checkup routine.
- [`crypto\mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15575) — This function initializes the key wrapping context set in the ctx parameter and sets the encryption key.
- [`crypto\mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15591) — This function decrypts a buffer using key wrapping.
- [`crypto\mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15609) — This function encrypts a buffer using key wrapping.

<a id="purpose-big-integers"></a>
## Multiple-precision arithmetic

Large integers occupy several machine words; functions provide arithmetic, comparison and representation conversion.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `A`, `B`, `Y`, `b`, `z`, `G`, `min` | MPI objects and integer operands. X/G receives the relevant arithmetic result; copy uses distinct X and Y. |
| `Q`, `R`, `E`, `N`, `prec_RR` | Div writes quotient Q and remainder R; exp_mod takes exponent E, modulus N and optional cache prec_RR. |
| `buf`, `buflen`, `olen`, `s`, `radix`, `fin` | Binary representation uses bytes; string/file operations use radix 2…16. Olen receives the required/written string-result length. |
| `size`, `nblimbs`, `nbits`, `f_rng`, `p_rng`, `flags` | Size for binary/random is bytes, nbits is bits, and nblimbs counts internal limbs. Generation takes an RNG and its state. |
| `swap`, `r`, `ret`, `verbose` | Swap controls conditional swapping; r/ret receives specific check results, and verbose enables self-test output. |
| `count`, `p`, `fout` | `count` is the MPI shift distance in bits. For `write_file`, `p` is the prefix and `fout` the output stream; `fout = NULL` selects standard output. |

- [`crypto\mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14715) — Perform an unsigned addition of MPIs: X = \|A\| + \|B\|
- [`crypto\mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14729) — Perform a signed addition of an MPI and an integer: X = A + b
- [`crypto\mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14743) — Perform a signed addition of MPIs: X = A + B
- [`crypto\mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14757) — Return the number of bits up to and including the most significant bit of value 1.
- [`crypto\mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14769) — Compare the absolute values of two MPIs.
- [`crypto\mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14782) — Compare an MPI with an integer.
- [`crypto\mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14795)
- [`crypto\mbedtls_mpi_copy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14808) — Make a copy of an MPI.
- [`crypto\mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14821) — Perform a division with remainder of an MPI by an integer: A = Q * b + R
- [`crypto\mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14836) — Perform a division with remainder of two MPIs: A = Q * B + R
- [`crypto\mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14851) — Perform a modular exponentiation: X = A^E mod N
- [`crypto\mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14867) — Fill an MPI with a number of random bytes.
- [`crypto\mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14894) — Compute the greatest common divisor: G = gcd(A, B)
- [`crypto\mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14908) — Generate a prime number.
- [`crypto\mbedtls_mpi_grow`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14937) — Enlarge an MPI to the specified number of limbs.
- [`crypto\mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14962) — Compute the modular inverse: X = A^-1 mod N
- [`crypto\mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14991) — Return the number of bits of value 0 before the least significant bit of value 1.
- [`crypto\mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15016) — Check if an MPI is less than the other in constant time.
- [`crypto\mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15030) — Perform a modular reduction with respect to an integer. r = A mod b
- [`crypto\mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15044) — Perform a modular reduction.
- [`crypto\mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15058) — Perform a multiplication of an MPI with an unsigned integer: X = A * b
- [`crypto\mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15072) — Perform a multiplication of two MPIs: X = A * B
- [`crypto\mbedtls_mpi_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15086) — Generate a random number uniformly in a range.
- [`crypto\mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15102) — Import an MPI from unsigned big endian binary data.
- [`crypto\mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15116) — Import X from unsigned binary data, little endian
- [`crypto\mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15130) — Read an MPI from a line in an opened file.
- [`crypto\mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15144) — Import an MPI from an ASCII string.
- [`crypto\mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15172) — Perform a safe conditional swap which doesn't reveal whether the condition was true or not.
- [`crypto\mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9322)
- [`crypto\mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15200) — Perform a left-shift on an MPI: X <<= count
- [`crypto\mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15213) — Perform a right-shift on an MPI: X >>= count
- [`crypto\mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15226) — This function resizes an MPI downwards, keeping at least the specified number of limbs.
- [`crypto\mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15251) — Perform an unsigned subtraction of MPIs: X = \|A\| - \|B\|
- [`crypto\mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15265) — Perform a signed subtraction of an MPI and an integer: X = A - b
- [`crypto\mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15279) — Perform a signed subtraction of MPIs: X = A - B
- [`crypto\mbedtls_mpi_swap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15293) — Swap the contents of two MPIs.
- [`crypto\mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15306) — Export X into unsigned binary data, big endian.
- [`crypto\mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15320) — Export X into unsigned binary data, little endian.
- [`crypto\mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15334) — Export an MPI into an opened file.
- [`crypto\mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15349) — Export an MPI to an ASCII string.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`X` is the MPI object whose storage is released by mbedtls_mpi_free.

- [`crypto\mbedtls_mpi_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14882) — This function frees the components of an MPI context.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `pos` | X is the integer to inspect; get_bit returns the bit numbered pos, and size returns binary-representation size in bytes. |
| `rounds`, `f_rng`, `p_rng` | Primality testing uses the supplied round count and an RNG with its state. |

- [`crypto\mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14924) — Get a specific bit from an MPI.
- [`crypto\mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14976)
- [`crypto\mbedtls_mpi_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15239) — Return the total size of an MPI value in bytes.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`X` is storage for an MPI object; init prepares an empty integer.

- [`crypto\mbedtls_mpi_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14950) — Initialize an MPI context.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `z` | Lset writes integer value z to MPI X. |
| `pos`, `val` | Set_bit sets the bit of X numbered pos; val is 0 or 1. |

- [`crypto\mbedtls_mpi_lset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15003) — Store integer value in MPI.
- [`crypto\mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15186) — Modify a specific bit in an MPI.

<a id="purpose-session-identity"></a>
## Secure session identifiers

These operations associate identifiers and parameters with a particular protected exchange.

`session` is the mbedtls_ssl_session whose session-ID buffer is queried.

- [`crypto\char`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9436) — Get the session-id buffer.

[All operator groups](../operators.en.md)
