# Elliptic curves

Elliptic curves — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

Elliptic-curve operations work with points, scalars and group parameters. Load the selected group and validate input points before computation; separate functions convert keys and points to and from their byte representations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-elliptic-curves"></a>
## Elliptic curves

### Ristretto255

Functions operate on encoded points and scalars of the Ristretto255 group.

- `crypto\crypto_core_ristretto255_add`
- `crypto\crypto_core_ristretto255_bytes`
- `crypto\crypto_core_ristretto255_is_valid_point`
- `crypto\crypto_core_ristretto255_nonreducedscalarbytes`
- `crypto\crypto_core_ristretto255_random`
- `crypto\crypto_core_ristretto255_scalar_add`
- `crypto\crypto_core_ristretto255_scalar_complement`
- `crypto\crypto_core_ristretto255_scalar_invert`
- `crypto\crypto_core_ristretto255_scalar_mul`
- `crypto\crypto_core_ristretto255_scalar_negate`
- `crypto\crypto_core_ristretto255_scalar_random`
- `crypto\crypto_core_ristretto255_scalar_reduce`
- `crypto\crypto_core_ristretto255_scalar_sub`
- `crypto\crypto_core_ristretto255_scalarbytes`
- `crypto\crypto_core_ristretto255_sub`
- `crypto\crypto_core_ristretto255_from_hash`
- `crypto\crypto_core_ristretto255_hashbytes`

### Curve groups, points and keys

Load group parameters, prepare a point or key and use the matching representation.

- `crypto\crypto_elligator_key_pair`
- `crypto\crypto_elligator_map`
- `crypto\crypto_elligator_rev`
- `crypto\mbedtls_ecc_group_from_psa`
- `crypto\mbedtls_ecc_group_to_psa` — Convert an ECC curve identifier from the Mbed TLS encoding to PSA.
- `crypto\mbedtls_ecp_check_budget`
- `crypto\mbedtls_ecp_check_privkey`
- `crypto\mbedtls_ecp_check_pub_priv`
- `crypto\mbedtls_ecp_check_pubkey` — This function checks that a point is a valid public key on this curve.
- `crypto\mbedtls_ecp_copy` — This function copies the contents of point Q into point P.
- `crypto\mbedtls_ecp_curve_info_from_grp_id` — This function retrieves curve information from an internal group identifier.
- `crypto\mbedtls_ecp_curve_info_from_name` — This function retrieves curve information from a human-readable name.
- `crypto\mbedtls_ecp_curve_info_from_tls_id` — This function retrieves curve information from a TLS NamedCurve value.
- `crypto\mbedtls_ecp_curve_list` — This function retrieves the information defined in mbedtls_ecp_curve_info() for all supported curves.
- `crypto\mbedtls_ecp_export`
- `crypto\mbedtls_ecp_gen_key` — This function generates an ECP key.
- `crypto\mbedtls_ecp_gen_keypair` — This function generates an ECP keypair.
- `crypto\mbedtls_ecp_gen_keypair_base` — This function generates a keypair with a configurable base point.
- `crypto\mbedtls_ecp_gen_privkey`
- `crypto\mbedtls_ecp_get_type`
- `crypto\mbedtls_ecp_group_a_is_minus_3` — This function checks if domain parameter A of the curve is -3.
- `crypto\mbedtls_ecp_group_copy` — This function copies the contents of group src into group dst.
- `crypto\mbedtls_ecp_group_free` — This function frees the components of an ECP group.
- `crypto\mbedtls_ecp_group_init` — This function initializes an ECP group context without loading any domain parameters.
- `crypto\mbedtls_ecp_group_load` — This function sets up an ECP group context from a standardized set of domain parameters.
- `crypto\mbedtls_ecp_grp_id_list` — This function retrieves the list of internal group identifiers of all supported curves in the order of preference.
- `crypto\mbedtls_ecp_is_zero` — This function checks if a point is the point at infinity.
- `crypto\mbedtls_ecp_keypair_calc_public`
- `crypto\mbedtls_ecp_keypair_free` — This function frees the components of a key pair.
- `crypto\mbedtls_ecp_keypair_get_group_id` — Query the group that a key pair belongs to.
- `crypto\mbedtls_ecp_keypair_init` — This function initializes a key pair as an invalid one.
- `crypto\mbedtls_ecp_mul` — This function performs a scalar multiplication of a point by an integer: R = m * P.
- `crypto\mbedtls_ecp_mul_restartable` — This function performs multiplication of a point by an integer: R = m * P in a restartable way.
- `crypto\mbedtls_ecp_muladd` — This function performs multiplication and addition of two points by integers: R = m * P + n * Q
- `crypto\mbedtls_ecp_muladd_restartable` — This function performs multiplication and addition of two points by integers: R = m * P + n * Q in a restartable way.
- `crypto\mbedtls_ecp_point_cmp` — This function compares two points.
- `crypto\mbedtls_ecp_point_free` — This function frees the components of a point.
- `crypto\mbedtls_ecp_point_init` — This function initializes a point as zero.
- `crypto\mbedtls_ecp_point_read_binary` — This function imports a point from unsigned binary data.
- `crypto\mbedtls_ecp_point_read_string` — This function imports a non-zero point from two ASCII strings.
- `crypto\mbedtls_ecp_point_write_binary` — This function exports a point into unsigned binary data.
- `crypto\mbedtls_ecp_read_key`
- `crypto\mbedtls_ecp_restart_free` — Free the components of a restart context.
- `crypto\mbedtls_ecp_restart_init` — Initialize a restart context.
- `crypto\mbedtls_ecp_restart_is_enabled` — Check if restart is enabled (max_ops != 0)
- `crypto\mbedtls_ecp_self_test` — The ECP checkup routine.
- `crypto\mbedtls_ecp_set_max_ops` — Set the maximum number of basic operations done in a row.
- `crypto\mbedtls_ecp_set_public_key`
- `crypto\mbedtls_ecp_set_zero` — This function sets a point to the point at infinity.
- `crypto\mbedtls_ecp_tls_read_group` — This function sets up an ECP group context from a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- `crypto\mbedtls_ecp_tls_read_group_id` — This function extracts an elliptic curve group ID from a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- `crypto\mbedtls_ecp_tls_read_point` — This function imports a point from a TLS ECPoint record.
- `crypto\mbedtls_ecp_tls_write_group` — This function exports an elliptic curve as a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- `crypto\mbedtls_ecp_tls_write_point` — This function exports a point as a TLS ECPoint record defined in RFC 4492, Section 5.4.
- `crypto\mbedtls_ecp_write_key`
- `crypto\mbedtls_ecp_write_key_ext`
- `crypto\mbedtls_ecp_write_public_key` — This function exports an elliptic curve public key.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
