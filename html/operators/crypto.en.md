# Cryptography

Cryptography — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md)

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

- `crypto\mbedtls_ctr_drbg_free` — This function resets CTR_DRBG context to the state immediately after initial call of mbedtls_ctr_drbg_init().

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `crypto\mbedtls_ctr_drbg_init` — This function initializes the CTR_DRBG context, and prepares it for mbedtls_ctr_drbg_seed() or mbedtls_ctr_drbg_free().

### Operations on working state

The following methods operate on the selected family’s state and data.

- `crypto\mbedtls_ctr_drbg_random`
- `crypto\mbedtls_ctr_drbg_random_with_add` — This function updates a CTR_DRBG instance with additional data and uses it to generate random data.
- `crypto\mbedtls_ctr_drbg_reseed` — This function reseeds the CTR_DRBG context, that is extracts data from the entropy source.
- `crypto\mbedtls_ctr_drbg_seed`
- `crypto\mbedtls_ctr_drbg_self_test` — The CTR_DRBG checkup routine.
- `crypto\mbedtls_ctr_drbg_update` — This function updates the state of the CTR_DRBG context.
- `crypto\mbedtls_ctr_drbg_update_seed_file` — This function reads and updates a seed file.
- `crypto\mbedtls_ctr_drbg_write_seed_file` — This function writes a seed file.
- `crypto\mbedtls_platform_entropy_poll` — Platform-specific entropy poll callback
- `crypto\mbedtls_psa_inject_entropy` — Inject an initial entropy seed for the random generator into secure storage.
- `crypto\psa_generate_random`
- `crypto\psa_random_deplete` — Force a reseed of the PSA random generator the next time it is used.
- `crypto\psa_random_reseed`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `crypto\mbedtls_ctr_drbg_set_entropy_len` — This function sets the amount of entropy grabbed on each seed or reseed.
- `crypto\mbedtls_ctr_drbg_set_nonce_len` — This function sets the amount of entropy grabbed as a nonce for the initial seeding.
- `crypto\mbedtls_ctr_drbg_set_prediction_resistance` — This function turns prediction resistance on or off.
- `crypto\mbedtls_ctr_drbg_set_reseed_interval` — This function sets the reseed interval.
- `crypto\psa_random_set_prediction_resistance` — Enable or disable prediction resistance in the PSA random generator.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `crypto\mbedtls_psa_external_get_random` — External random generator function, implemented by the platform.
- `crypto\mbedtls_psa_get_random`

<a id="purpose-keys"></a>
## Key storage and attributes

Key attributes specify algorithm, size, permitted uses and lifetime; import and export use its representation.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `crypto\apr_crypto_get_block_key_modes` — Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.
- `crypto\apr_crypto_get_block_key_types` — Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.
- `crypto\mbedtls_oid_get_extended_key_usage` — Translate Extended Key Usage OID into description
- `crypto\mbedtls_psa_get_stats` — Get statistics about resource consumption related to the PSA keystore.
- `crypto\mbedtls_psa_platform_get_builtin_key` — Platform function to obtain the location and slot number of a built-in key.
- `crypto\mbedtls_svc_key_id_is_null` — Check whether a key identifier is null.
- `crypto\psa_get_key_algorithm` — Retrieve the algorithm policy from key attributes.
- `crypto\psa_get_key_attributes` — Retrieve the attributes of a key.
- `crypto\psa_get_key_bits` — Retrieve the key size from key attributes.
- `crypto\psa_get_key_domain_parameters`
- `crypto\psa_get_key_enrollment_algorithm` — Retrieve the enrollment algorithm policy from key attributes.
- `crypto\psa_get_key_id` — Retrieve the key identifier from key attributes.
- `crypto\psa_get_key_lifetime` — Retrieve the lifetime from key attributes.
- `crypto\psa_get_key_slot_number` — Retrieve the slot number where a key is stored.
- `crypto\psa_get_key_type` — Retrieve the key type from key attributes.
- `crypto\psa_get_key_usage_flags` — Retrieve the usage flags from key attributes.
- `crypto\psa_key_handle_is_null` — Check whether a handle is null.
- `crypto\psa_key_id_is_builtin` — Test whether a key identifier belongs to the builtin key range.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `crypto\apr_crypto_key` — Create a key from the provided secret or passphrase.
- `crypto\mbedtls_key_owner_id_equal` — Compare two key owner identifiers.
- `crypto\mbedtls_psa_register_se_key` — Register a key that is already present in a secure element.
- `crypto\mbedtls_svc_key_id_equal` — Compare two key identifiers.
- `crypto\mbedtls_svc_key_id_make` — Utility to initialize a key identifier at runtime.
- `crypto\psa_clear_key_slot_number` — Remove the slot number attribute from a key attribute structure.
- `crypto\psa_copy_key` — Make a copy of a key.
- `crypto\psa_export_key` — Export a key in binary format.
- `crypto\psa_export_public_key` — Export a public key or the public part of a key pair in binary format.
- `crypto\psa_extend_key_usage_flags`
- `crypto\psa_generate_key` — Generate a key or key pair.
- `crypto\psa_generate_key_custom` — Generate a key or key pair using custom production parameters.
- `crypto\psa_generate_key_ext`
- `crypto\psa_import_key` — Import a key in binary format.
- `crypto\psa_open_key` — Open a handle to an existing persistent key.
- `crypto\psa_purge_key` — Remove non-essential copies of key material from memory.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `crypto\mbedtls_set_key_owner_id` — Set the owner identifier of a key.
- `crypto\psa_set_key_algorithm` — Declare the permitted algorithm policy for a key.
- `crypto\psa_set_key_bits` — Declare the size of a key.
- `crypto\psa_set_key_domain_parameters`
- `crypto\psa_set_key_enrollment_algorithm` — Declare the enrollment algorithm for a key.
- `crypto\psa_set_key_id` — Declare a key as persistent and set its key identifier.
- `crypto\psa_set_key_lifetime` — Set the location of a persistent key.
- `crypto\psa_set_key_slot_number` — Choose the slot number where a key is stored.
- `crypto\psa_set_key_type` — Declare the type of a key.
- `crypto\psa_set_key_usage_flags` — Declare usage flags for a key.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `crypto\psa_close_key` — Close a key handle.
- `crypto\psa_destroy_key`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `crypto\psa_key_attributes_init`
- `crypto\psa_key_policy_init`
- `crypto\psa_reset_key_attributes` — Reset a key attribute structure to a freshly initialized state.

<a id="purpose-encapsulation"></a>
## Key encapsulation

Encapsulation produces a shared secret and a transmitted message; decapsulation recovers the secret from that message and a private key.

The following methods operate on the selected family’s state and data.

- `crypto\crypto_kem_ciphertextbytes`
- `crypto\crypto_kem_dec`
- `crypto\crypto_kem_enc`
- `crypto\crypto_kem_keypair`
- `crypto\crypto_kem_mlkem768_ciphertextbytes`
- `crypto\crypto_kem_mlkem768_dec`
- `crypto\crypto_kem_mlkem768_enc`
- `crypto\crypto_kem_mlkem768_enc_deterministic`
- `crypto\crypto_kem_mlkem768_keypair`
- `crypto\crypto_kem_mlkem768_publickeybytes`
- `crypto\crypto_kem_mlkem768_secretkeybytes`
- `crypto\crypto_kem_mlkem768_seed_keypair`
- `crypto\crypto_kem_mlkem768_seedbytes`
- `crypto\crypto_kem_mlkem768_sharedsecretbytes`
- `crypto\crypto_kem_primitive`
- `crypto\crypto_kem_publickeybytes`
- `crypto\crypto_kem_secretkeybytes`
- `crypto\crypto_kem_seed_keypair`
- `crypto\crypto_kem_seedbytes`
- `crypto\crypto_kem_sharedsecretbytes`
- `crypto\crypto_kem_xwing_ciphertextbytes`
- `crypto\crypto_kem_xwing_dec`
- `crypto\crypto_kem_xwing_enc`
- `crypto\crypto_kem_xwing_enc_deterministic`
- `crypto\crypto_kem_xwing_keypair`
- `crypto\crypto_kem_xwing_publickeybytes`
- `crypto\crypto_kem_xwing_secretkeybytes`
- `crypto\crypto_kem_xwing_seed_keypair`
- `crypto\crypto_kem_xwing_seedbytes`
- `crypto\crypto_kem_xwing_sharedsecretbytes`

<a id="purpose-key-wrap"></a>
## Key wrapping

Key wrapping protects key material for storage or transfer under another key.

- `crypto\mbedtls_nist_kw_free` — This function releases and clears the specified key wrapping context and underlying cipher sub-context.
- `crypto\mbedtls_nist_kw_init` — This function initializes the specified key wrapping context to make references valid and prepare the context for mbedtls_nist_kw_setkey() or mbedtls_nist_kw_free().
- `crypto\mbedtls_nist_kw_self_test` — The key wrapping checkup routine.
- `crypto\mbedtls_nist_kw_setkey` — This function initializes the key wrapping context set in the ctx parameter and sets the encryption key.
- `crypto\mbedtls_nist_kw_unwrap` — This function decrypts a buffer using key wrapping.
- `crypto\mbedtls_nist_kw_wrap` — This function encrypts a buffer using key wrapping.

<a id="purpose-big-integers"></a>
## Multiple-precision arithmetic

Large integers occupy several machine words; functions provide arithmetic, comparison and representation conversion.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `crypto\mbedtls_mpi_add_abs` — Perform an unsigned addition of MPIs: X = \|A\| + \|B\|
- `crypto\mbedtls_mpi_add_int` — Perform a signed addition of an MPI and an integer: X = A + b
- `crypto\mbedtls_mpi_add_mpi` — Perform a signed addition of MPIs: X = A + B
- `crypto\mbedtls_mpi_bitlen` — Return the number of bits up to and including the most significant bit of value 1.
- `crypto\mbedtls_mpi_cmp_abs` — Compare the absolute values of two MPIs.
- `crypto\mbedtls_mpi_cmp_int` — Compare an MPI with an integer.
- `crypto\mbedtls_mpi_cmp_mpi`
- `crypto\mbedtls_mpi_copy` — Make a copy of an MPI.
- `crypto\mbedtls_mpi_div_int` — Perform a division with remainder of an MPI by an integer: A = Q * b + R
- `crypto\mbedtls_mpi_div_mpi` — Perform a division with remainder of two MPIs: A = Q * B + R
- `crypto\mbedtls_mpi_exp_mod` — Perform a modular exponentiation: X = A^E mod N
- `crypto\mbedtls_mpi_fill_random` — Fill an MPI with a number of random bytes.
- `crypto\mbedtls_mpi_gcd` — Compute the greatest common divisor: G = gcd(A, B)
- `crypto\mbedtls_mpi_gen_prime` — Generate a prime number.
- `crypto\mbedtls_mpi_grow` — Enlarge an MPI to the specified number of limbs.
- `crypto\mbedtls_mpi_inv_mod` — Compute the modular inverse: X = A^-1 mod N
- `crypto\mbedtls_mpi_lsb` — Return the number of bits of value 0 before the least significant bit of value 1.
- `crypto\mbedtls_mpi_lt_mpi_ct` — Check if an MPI is less than the other in constant time.
- `crypto\mbedtls_mpi_mod_int` — Perform a modular reduction with respect to an integer. r = A mod b
- `crypto\mbedtls_mpi_mod_mpi` — Perform a modular reduction.
- `crypto\mbedtls_mpi_mul_int` — Perform a multiplication of an MPI with an unsigned integer: X = A * b
- `crypto\mbedtls_mpi_mul_mpi` — Perform a multiplication of two MPIs: X = A * B
- `crypto\mbedtls_mpi_random` — Generate a random number uniformly in a range.
- `crypto\mbedtls_mpi_read_binary` — Import an MPI from unsigned big endian binary data.
- `crypto\mbedtls_mpi_read_binary_le` — Import X from unsigned binary data, little endian
- `crypto\mbedtls_mpi_read_file` — Read an MPI from a line in an opened file.
- `crypto\mbedtls_mpi_read_string` — Import an MPI from an ASCII string.
- `crypto\mbedtls_mpi_safe_cond_swap` — Perform a safe conditional swap which doesn't reveal whether the condition was true or not.
- `crypto\mbedtls_mpi_self_test`
- `crypto\mbedtls_mpi_shift_l` — Perform a left-shift on an MPI: X <<= count
- `crypto\mbedtls_mpi_shift_r` — Perform a right-shift on an MPI: X >>= count
- `crypto\mbedtls_mpi_shrink` — This function resizes an MPI downwards, keeping at least the specified number of limbs.
- `crypto\mbedtls_mpi_sub_abs` — Perform an unsigned subtraction of MPIs: X = \|A\| - \|B\|
- `crypto\mbedtls_mpi_sub_int` — Perform a signed subtraction of an MPI and an integer: X = A - b
- `crypto\mbedtls_mpi_sub_mpi` — Perform a signed subtraction of MPIs: X = A - B
- `crypto\mbedtls_mpi_swap` — Swap the contents of two MPIs.
- `crypto\mbedtls_mpi_write_binary` — Export X into unsigned binary data, big endian.
- `crypto\mbedtls_mpi_write_binary_le` — Export X into unsigned binary data, little endian.
- `crypto\mbedtls_mpi_write_file` — Export an MPI into an opened file.
- `crypto\mbedtls_mpi_write_string` — Export an MPI to an ASCII string.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `crypto\mbedtls_mpi_free` — This function frees the components of an MPI context.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `crypto\mbedtls_mpi_get_bit` — Get a specific bit from an MPI.
- `crypto\mbedtls_mpi_is_prime_ext`
- `crypto\mbedtls_mpi_size` — Return the total size of an MPI value in bytes.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `crypto\mbedtls_mpi_init` — Initialize an MPI context.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `crypto\mbedtls_mpi_lset` — Store integer value in MPI.
- `crypto\mbedtls_mpi_set_bit` — Modify a specific bit in an MPI.

<a id="purpose-session-identity"></a>
## Secure session identifiers

These operations associate identifiers and parameters with a particular protected exchange.

- `crypto\char` — Get the session-id buffer.

[All operator groups](../operators.en.md)
