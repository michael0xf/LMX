# Elliptic curves

Elliptic curves — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-elliptic-curves"></a>
## Elliptic curves

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L297)
- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L298)
- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/catalog/base_libsodium.lmx#L299)
- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/catalog/base_libsodium.lmx#L300)
- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L301)
- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L302)
- [`crypto\crypto_core_ristretto255_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L303)
- [`crypto\crypto_core_ristretto255_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L304)
- [`crypto\crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/catalog/base_libsodium.lmx#L307)
- [`crypto\crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L308)
- [`crypto\crypto_core_ristretto255_random`](../../docs/core_catalog/catalog/base_libsodium.lmx#L309)
- [`crypto\crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L310)
- [`crypto\crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/catalog/base_libsodium.lmx#L311)
- [`crypto\crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/catalog/base_libsodium.lmx#L312)
- [`crypto\crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/catalog/base_libsodium.lmx#L313)
- [`crypto\crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/catalog/base_libsodium.lmx#L314)
- [`crypto\crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/catalog/base_libsodium.lmx#L315)
- [`crypto\crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/catalog/base_libsodium.lmx#L316)
- [`crypto\crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L317)
- [`crypto\crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L318)
- [`crypto\crypto_core_ristretto255_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L319)
- [`crypto\crypto_elligator_key_pair`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L78)
- [`crypto\crypto_elligator_map`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L79)
- [`crypto\crypto_elligator_rev`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L80)
- [`crypto\mbedtls_ecc_group_from_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L566)
- [`crypto\mbedtls_ecc_group_to_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L567) — Convert an ECC curve identifier from the Mbed TLS encoding to PSA.
- [`crypto\mbedtls_ecp_check_budget`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L613)
- [`crypto\mbedtls_ecp_check_privkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L614)
- [`crypto\mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L615)
- [`crypto\mbedtls_ecp_check_pubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L616) — This function checks that a point is a valid public key on this curve.
- [`crypto\mbedtls_ecp_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L617) — This function copies the contents of point Q into point P.
- [`crypto\mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L618) — This function retrieves curve information from an internal group identifier.
- [`crypto\mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L619) — This function retrieves curve information from a human-readable name.
- [`crypto\mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L620) — This function retrieves curve information from a TLS NamedCurve value.
- [`crypto\mbedtls_ecp_curve_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L621) — This function retrieves the information defined in mbedtls_ecp_curve_info() for all supported curves.
- [`crypto\mbedtls_ecp_export`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L622)
- [`crypto\mbedtls_ecp_gen_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L623) — This function generates an ECP key.
- [`crypto\mbedtls_ecp_gen_keypair`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L624) — This function generates an ECP keypair.
- [`crypto\mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L625) — This function generates a keypair with a configurable base point.
- [`crypto\mbedtls_ecp_gen_privkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L626)
- [`crypto\mbedtls_ecp_get_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L627)
- [`crypto\mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L628) — This function checks if domain parameter A of the curve is -3.
- [`crypto\mbedtls_ecp_group_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L629) — This function copies the contents of group src into group dst.
- [`crypto\mbedtls_ecp_group_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L630) — This function frees the components of an ECP group.
- [`crypto\mbedtls_ecp_group_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L631) — This function initializes an ECP group context without loading any domain parameters.
- [`crypto\mbedtls_ecp_group_load`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L632) — This function sets up an ECP group context from a standardized set of domain parameters.
- [`crypto\mbedtls_ecp_grp_id_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L633) — This function retrieves the list of internal group identifiers of all supported curves in the order of preference.
- [`crypto\mbedtls_ecp_is_zero`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L634) — This function checks if a point is the point at infinity.
- [`crypto\mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L635)
- [`crypto\mbedtls_ecp_keypair_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L636) — This function frees the components of a key pair.
- [`crypto\mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L637) — Query the group that a key pair belongs to.
- [`crypto\mbedtls_ecp_keypair_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L638) — This function initializes a key pair as an invalid one.
- [`crypto\mbedtls_ecp_mul`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L639) — This function performs a scalar multiplication of a point by an integer: R = m * P.
- [`crypto\mbedtls_ecp_mul_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L640) — This function performs multiplication of a point by an integer: R = m * P in a restartable way.
- [`crypto\mbedtls_ecp_muladd`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L641) — This function performs multiplication and addition of two points by integers: R = m * P + n * Q
- [`crypto\mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L642) — This function performs multiplication and addition of two points by integers: R = m * P + n * Q in a restartable way.
- [`crypto\mbedtls_ecp_point_cmp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L643) — This function compares two points.
- [`crypto\mbedtls_ecp_point_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L644) — This function frees the components of a point.
- [`crypto\mbedtls_ecp_point_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L645) — This function initializes a point as zero.
- [`crypto\mbedtls_ecp_point_read_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L646) — This function imports a point from unsigned binary data.
- [`crypto\mbedtls_ecp_point_read_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L647) — This function imports a non-zero point from two ASCII strings.
- [`crypto\mbedtls_ecp_point_write_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L648) — This function exports a point into unsigned binary data.
- [`crypto\mbedtls_ecp_read_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L649)
- [`crypto\mbedtls_ecp_restart_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L650) — Free the components of a restart context.
- [`crypto\mbedtls_ecp_restart_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L651) — Initialize a restart context.
- [`crypto\mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L652) — Check if restart is enabled (max_ops != 0)
- [`crypto\mbedtls_ecp_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L653) — The ECP checkup routine.
- [`crypto\mbedtls_ecp_set_max_ops`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L654) — Set the maximum number of basic operations done in a row.
- [`crypto\mbedtls_ecp_set_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L655)
- [`crypto\mbedtls_ecp_set_zero`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L656) — This function sets a point to the point at infinity.
- [`crypto\mbedtls_ecp_tls_read_group`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L657) — This function sets up an ECP group context from a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L658) — This function extracts an elliptic curve group ID from a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_tls_read_point`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L659) — This function imports a point from a TLS ECPoint record.
- [`crypto\mbedtls_ecp_tls_write_group`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L660) — This function exports an elliptic curve as a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_tls_write_point`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L661) — This function exports a point as a TLS ECPoint record defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_write_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L662)
- [`crypto\mbedtls_ecp_write_key_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L663)
- [`crypto\mbedtls_ecp_write_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L664) — This function exports an elliptic curve public key.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
