# Cryptography

Cryptography — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

## Related groups

- [Certificates](crypto-certificate.en.md) — `crypto\certificate`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Passwords and key derivation](crypto--passwords.en.md) | 191 |
| [Key agreement](crypto--key-exchange.en.md) | 93 |
| [Asymmetric encryption and keys](crypto--public-key.en.md) | 101 |
| [Symmetric ciphers](crypto--symmetric.en.md) | 216 |
| [Authenticated encryption](crypto--aead.en.md) | 166 |
| [Message authentication](crypto--mac.en.md) | 99 |
| [Cryptographic hashes](crypto--hashing.en.md) | 197 |
| [Digital signatures](crypto--signatures.en.md) | 137 |
| [Elliptic curves](crypto--elliptic-curves.en.md) | 78 |
| [Encoding and parsing](crypto--encoding.en.md) | 67 |
| [Memory and secret clearing](crypto--memory.en.md) | 54 |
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

- [`crypto\mbedtls_ctr_drbg_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L517) — This function resets CTR_DRBG context to the state immediately after initial call of mbedtls_ctr_drbg_init().
- [`crypto\mbedtls_ctr_drbg_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L518) — This function initializes the CTR_DRBG context, and prepares it for mbedtls_ctr_drbg_seed() or mbedtls_ctr_drbg_free().
- [`crypto\mbedtls_ctr_drbg_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L519)
- [`crypto\mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L520) — This function updates a CTR_DRBG instance with additional data and uses it to generate random data.
- [`crypto\mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L521) — This function reseeds the CTR_DRBG context, that is extracts data from the entropy source.
- [`crypto\mbedtls_ctr_drbg_seed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L522)
- [`crypto\mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L523) — The CTR_DRBG checkup routine.
- [`crypto\mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L524) — This function sets the amount of entropy grabbed on each seed or reseed.
- [`crypto\mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L525) — This function sets the amount of entropy grabbed as a nonce for the initial seeding.
- [`crypto\mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L526) — This function turns prediction resistance on or off.
- [`crypto\mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L527) — This function sets the reseed interval.
- [`crypto\mbedtls_ctr_drbg_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L528) — This function updates the state of the CTR_DRBG context.
- [`crypto\mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L530) — This function reads and updates a seed file.
- [`crypto\mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L531) — This function writes a seed file.
- [`crypto\mbedtls_platform_entropy_poll`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L933) — Platform-specific entropy poll callback
- [`crypto\mbedtls_psa_external_get_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L960) — External random generator function, implemented by the platform.
- [`crypto\mbedtls_psa_get_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L961)
- [`crypto\mbedtls_psa_inject_entropy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L963) — Inject an initial entropy seed for the random generator into secure storage.
- [`crypto\psa_generate_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1411)
- [`crypto\psa_random_deplete`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1483) — Force a reseed of the PSA random generator the next time it is used.
- [`crypto\psa_random_reseed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1484)
- [`crypto\psa_random_set_prediction_resistance`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1485) — Enable or disable prediction resistance in the PSA random generator.

<a id="purpose-keys"></a>
## Key storage and attributes

- [`crypto\apr_crypto_get_block_key_modes`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L230) — Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.
- [`crypto\apr_crypto_get_block_key_types`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L231) — Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.
- [`crypto\apr_crypto_key`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L234) — Create a key from the provided secret or passphrase.
- [`crypto\mbedtls_key_owner_id_equal`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L718) — Compare two key owner identifiers.
- [`crypto\mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L858) — Translate Extended Key Usage OID into description
- [`crypto\mbedtls_psa_get_stats`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L962) — Get statistics about resource consumption related to the PSA keystore.
- [`crypto\mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L964) — Platform function to obtain the location and slot number of a built-in key.
- [`crypto\mbedtls_psa_register_se_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L965) — Register a key that is already present in a secure element.
- [`crypto\mbedtls_set_key_owner_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1013) — Set the owner identifier of a key.
- [`crypto\mbedtls_svc_key_id_equal`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1240) — Compare two key identifiers.
- [`crypto\mbedtls_svc_key_id_is_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1241) — Check whether a key identifier is null.
- [`crypto\mbedtls_svc_key_id_make`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1242) — Utility to initialize a key identifier at runtime.
- [`crypto\psa_clear_key_slot_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1363) — Remove the slot number attribute from a key attribute structure.
- [`crypto\psa_close_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1364) — Close a key handle.
- [`crypto\psa_copy_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1365) — Make a copy of a key.
- [`crypto\psa_destroy_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1374)
- [`crypto\psa_export_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1405) — Export a key in binary format.
- [`crypto\psa_export_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1406) — Export a public key or the public part of a key pair in binary format.
- [`crypto\psa_extend_key_usage_flags`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1407)
- [`crypto\psa_generate_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1408) — Generate a key or key pair.
- [`crypto\psa_generate_key_custom`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1409) — Generate a key or key pair using custom production parameters.
- [`crypto\psa_generate_key_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1410)
- [`crypto\psa_get_key_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1412) — Retrieve the algorithm policy from key attributes.
- [`crypto\psa_get_key_attributes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1413) — Retrieve the attributes of a key.
- [`crypto\psa_get_key_bits`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1414) — Retrieve the key size from key attributes.
- [`crypto\psa_get_key_domain_parameters`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1415)
- [`crypto\psa_get_key_enrollment_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1416) — Retrieve the enrollment algorithm policy from key attributes.
- [`crypto\psa_get_key_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1417) — Retrieve the key identifier from key attributes.
- [`crypto\psa_get_key_lifetime`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1418) — Retrieve the lifetime from key attributes.
- [`crypto\psa_get_key_slot_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1419) — Retrieve the slot number where a key is stored.
- [`crypto\psa_get_key_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1420) — Retrieve the key type from key attributes.
- [`crypto\psa_get_key_usage_flags`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1421) — Retrieve the usage flags from key attributes.
- [`crypto\psa_import_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1431) — Import a key in binary format.
- [`crypto\psa_key_attributes_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1434)
- [`crypto\psa_key_handle_is_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1450) — Check whether a handle is null.
- [`crypto\psa_key_id_is_builtin`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1451) — Test whether a key identifier belongs to the builtin key range.
- [`crypto\psa_key_policy_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1452)
- [`crypto\psa_open_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1462) — Open a handle to an existing persistent key.
- [`crypto\psa_purge_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1482) — Remove non-essential copies of key material from memory.
- [`crypto\psa_reset_key_attributes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1488) — Reset a key attribute structure to a freshly initialized state.
- [`crypto\psa_set_key_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1489) — Declare the permitted algorithm policy for a key.
- [`crypto\psa_set_key_bits`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1490) — Declare the size of a key.
- [`crypto\psa_set_key_domain_parameters`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1491)
- [`crypto\psa_set_key_enrollment_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1492) — Declare the enrollment algorithm for a key.
- [`crypto\psa_set_key_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1493) — Declare a key as persistent and set its key identifier.
- [`crypto\psa_set_key_lifetime`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1494) — Set the location of a persistent key.
- [`crypto\psa_set_key_slot_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1495) — Choose the slot number where a key is stored.
- [`crypto\psa_set_key_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1496) — Declare the type of a key.
- [`crypto\psa_set_key_usage_flags`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1497) — Declare usage flags for a key.

<a id="purpose-encapsulation"></a>
## Key encapsulation

- [`crypto\crypto_kem_ciphertextbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L447)
- [`crypto\crypto_kem_dec`](../../docs/core_catalog/catalog/base_libsodium.lmx#L448)
- [`crypto\crypto_kem_enc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L449)
- [`crypto\crypto_kem_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L450)
- [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L451)
- [`crypto\crypto_kem_mlkem768_dec`](../../docs/core_catalog/catalog/base_libsodium.lmx#L452)
- [`crypto\crypto_kem_mlkem768_enc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L453)
- [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/catalog/base_libsodium.lmx#L454)
- [`crypto\crypto_kem_mlkem768_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L455)
- [`crypto\crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L456)
- [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L457)
- [`crypto\crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L458)
- [`crypto\crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L459)
- [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L460)
- [`crypto\crypto_kem_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L461)
- [`crypto\crypto_kem_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L462)
- [`crypto\crypto_kem_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L463)
- [`crypto\crypto_kem_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L464)
- [`crypto\crypto_kem_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L465)
- [`crypto\crypto_kem_sharedsecretbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L466)
- [`crypto\crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L467)
- [`crypto\crypto_kem_xwing_dec`](../../docs/core_catalog/catalog/base_libsodium.lmx#L468)
- [`crypto\crypto_kem_xwing_enc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L469)
- [`crypto\crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/catalog/base_libsodium.lmx#L470)
- [`crypto\crypto_kem_xwing_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L471)
- [`crypto\crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L472)
- [`crypto\crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L473)
- [`crypto\crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L474)
- [`crypto\crypto_kem_xwing_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L475)
- [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L476)

<a id="purpose-key-wrap"></a>
## Key wrapping

- [`crypto\mbedtls_nist_kw_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L842) — This function releases and clears the specified key wrapping context and underlying cipher sub-context.
- [`crypto\mbedtls_nist_kw_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L843) — This function initializes the specified key wrapping context to make references valid and prepare the context for mbedtls_nist_kw_setkey() or mbedtls_nist_kw_free().
- [`crypto\mbedtls_nist_kw_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L844) — The key wrapping checkup routine.
- [`crypto\mbedtls_nist_kw_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L845) — This function initializes the key wrapping context set in the ctx parameter and sets the encryption key.
- [`crypto\mbedtls_nist_kw_unwrap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L846) — This function decrypts a buffer using key wrapping.
- [`crypto\mbedtls_nist_kw_wrap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L847) — This function encrypts a buffer using key wrapping.

<a id="purpose-big-integers"></a>
## Multiple-precision arithmetic

- [`crypto\mbedtls_mpi_add_abs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L776) — Perform an unsigned addition of MPIs: X = \|A\| + \|B\|
- [`crypto\mbedtls_mpi_add_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L777) — Perform a signed addition of an MPI and an integer: X = A + b
- [`crypto\mbedtls_mpi_add_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L778) — Perform a signed addition of MPIs: X = A + B
- [`crypto\mbedtls_mpi_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L779) — Return the number of bits up to and including the most significant bit of value 1.
- [`crypto\mbedtls_mpi_cmp_abs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L780) — Compare the absolute values of two MPIs.
- [`crypto\mbedtls_mpi_cmp_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L781) — Compare an MPI with an integer.
- [`crypto\mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L782)
- [`crypto\mbedtls_mpi_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L783) — Make a copy of an MPI.
- [`crypto\mbedtls_mpi_div_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L784) — Perform a division with remainder of an MPI by an integer: A = Q * b + R
- [`crypto\mbedtls_mpi_div_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L785) — Perform a division with remainder of two MPIs: A = Q * B + R
- [`crypto\mbedtls_mpi_exp_mod`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L786) — Perform a modular exponentiation: X = A^E mod N
- [`crypto\mbedtls_mpi_fill_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L787) — Fill an MPI with a number of random bytes.
- [`crypto\mbedtls_mpi_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L788) — This function frees the components of an MPI context.
- [`crypto\mbedtls_mpi_gcd`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L789) — Compute the greatest common divisor: G = gcd(A, B)
- [`crypto\mbedtls_mpi_gen_prime`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L790) — Generate a prime number.
- [`crypto\mbedtls_mpi_get_bit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L791) — Get a specific bit from an MPI.
- [`crypto\mbedtls_mpi_grow`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L792) — Enlarge an MPI to the specified number of limbs.
- [`crypto\mbedtls_mpi_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L793) — Initialize an MPI context.
- [`crypto\mbedtls_mpi_inv_mod`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L794) — Compute the modular inverse: X = A^-1 mod N
- [`crypto\mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L795)
- [`crypto\mbedtls_mpi_lsb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L796) — Return the number of bits of value 0 before the least significant bit of value 1.
- [`crypto\mbedtls_mpi_lset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L797) — Store integer value in MPI.
- [`crypto\mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L798) — Check if an MPI is less than the other in constant time.
- [`crypto\mbedtls_mpi_mod_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L799) — Perform a modular reduction with respect to an integer. r = A mod b
- [`crypto\mbedtls_mpi_mod_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L800) — Perform a modular reduction.
- [`crypto\mbedtls_mpi_mul_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L801) — Perform a multiplication of an MPI with an unsigned integer: X = A * b
- [`crypto\mbedtls_mpi_mul_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L802) — Perform a multiplication of two MPIs: X = A * B
- [`crypto\mbedtls_mpi_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L803) — Generate a random number uniformly in a range.
- [`crypto\mbedtls_mpi_read_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L804) — Import an MPI from unsigned big endian binary data.
- [`crypto\mbedtls_mpi_read_binary_le`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L805) — Import X from unsigned binary data, little endian
- [`crypto\mbedtls_mpi_read_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L806) — Read an MPI from a line in an opened file.
- [`crypto\mbedtls_mpi_read_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L807) — Import an MPI from an ASCII string.
- [`crypto\mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L809) — Perform a safe conditional swap which doesn't reveal whether the condition was true or not.
- [`crypto\mbedtls_mpi_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L810)
- [`crypto\mbedtls_mpi_set_bit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L811) — Modify a specific bit in an MPI.
- [`crypto\mbedtls_mpi_shift_l`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L812) — Perform a left-shift on an MPI: X <<= count
- [`crypto\mbedtls_mpi_shift_r`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L813) — Perform a right-shift on an MPI: X >>= count
- [`crypto\mbedtls_mpi_shrink`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L814) — This function resizes an MPI downwards, keeping at least the specified number of limbs.
- [`crypto\mbedtls_mpi_size`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L815) — Return the total size of an MPI value in bytes.
- [`crypto\mbedtls_mpi_sub_abs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L816) — Perform an unsigned subtraction of MPIs: X = \|A\| - \|B\|
- [`crypto\mbedtls_mpi_sub_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L817) — Perform a signed subtraction of an MPI and an integer: X = A - b
- [`crypto\mbedtls_mpi_sub_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L818) — Perform a signed subtraction of MPIs: X = A - B
- [`crypto\mbedtls_mpi_swap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L819) — Swap the contents of two MPIs.
- [`crypto\mbedtls_mpi_write_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L820) — Export X into unsigned binary data, big endian.
- [`crypto\mbedtls_mpi_write_binary_le`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L821) — Export X into unsigned binary data, little endian.
- [`crypto\mbedtls_mpi_write_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L822) — Export an MPI into an opened file.
- [`crypto\mbedtls_mpi_write_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L823) — Export an MPI to an ASCII string.

<a id="purpose-session-identity"></a>
## Secure session identifiers

- [`crypto\char`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L368) — Get the session-id buffer.

[All operator groups](../operators.en.md)
