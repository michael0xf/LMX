# Elliptic curves

Elliptic curves — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `p`, `q`, `r` | Encoded Ristretto255 points are 32 bytes; add/sub reads p/q and writes r, while is_valid_point checks p. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | A scalar is 32 bytes; reduce takes 64 bytes and writes 32. Arithmetic and unary scalar functions use a separate output buffer. |

- [`crypto\crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7630)
- [`crypto\crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4220)
- [`crypto\crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7657)
- [`crypto\crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4232)
- [`crypto\crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7669)
- [`crypto\crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7681)
- [`crypto\crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7695)
- [`crypto\crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7708)
- [`crypto\crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7721)
- [`crypto\crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7735)
- [`crypto\crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7748)
- [`crypto\crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7760)
- [`crypto\crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7773)
- [`crypto\crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4238)
- [`crypto\crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7787)
- [`crypto\crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7644)
- [`crypto\crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4226)

### Curve groups, points and keys

Load group parameters, prepare a point or key and use the matching representation.

| Arguments | Purpose and use |
| --- | --- |
| `grp`, `grp_id`, `grpid`, `curve`, `family`, `bits`, `id`, `name`, `tls_id` | A group defines curve parameters; select it by internal ID, name or TLS ID. Bits specifies the selected representation’s width. |
| `P`, `Q`, `R`, `G`, `x`, `y`, `m`, `n`, `d` | ECP operations read points and scalars and write result R. X/y are point coordinates, d is a private scalar, and m/n are multipliers. |
| `key`, `pub`, `prv`, `secret_key`, `seed` | A keypair holds private/public components; a seed selects reproducible Monocypher key-material generation. |
| `hidden`, `curve`, `tweak` | Elligator maps hidden bytes to curve or finds a hidden representation; tweak selects a reverse-mapping variant. |
| `buf`, `buflen`, `ilen`, `olen`, `format` | Read/write handles an encoded point or group through a byte buffer; format selects representation, and olen receives the written length. |
| `rs_ctx`, `ops`, `max_ops`, `f_rng`, `p_rng` | A restart context and operation limit retain work between calls; an RNG is passed with its state. |
| `pt`, `ctx`, `dst`, `src`, `radix`, `len`, `blen` | `pt` is the point to read, write, check or release; `ctx` is restart state. Group copying reads `src` and updates `dst`. `radix` selects the coordinate-string base; `len` bounds TLS input, and `blen` is output capacity, in bytes. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_elligator_key_pair`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1022)
- [`crypto\crypto_elligator_map`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1036)
- [`crypto\crypto_elligator_rev`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1049)
- [`crypto\mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12089)
- [`crypto\mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12102) — Convert an ECC curve identifier from the Mbed TLS encoding to PSA.
- [`crypto\mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12789)
- [`crypto\mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12803)
- [`crypto\mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12816)
- [`crypto\mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12831) — This function checks that a point is a valid public key on this curve.
- [`crypto\mbedtls_ecp_copy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12844) — This function copies the contents of point Q into point P.
- [`crypto\mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12857) — This function retrieves curve information from an internal group identifier.
- [`crypto\mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12869) — This function retrieves curve information from a human-readable name.
- [`crypto\mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12881) — This function retrieves curve information from a TLS NamedCurve value.
- [`crypto\mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12893) — This function retrieves the information defined in mbedtls_ecp_curve_info() for all supported curves.
- [`crypto\mbedtls_ecp_export`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12904)
- [`crypto\mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12919) — This function generates an ECP key.
- [`crypto\mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12934) — This function generates an ECP keypair.
- [`crypto\mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12950) — This function generates a keypair with a configurable base point.
- [`crypto\mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12967)
- [`crypto\mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12982)
- [`crypto\mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12994) — This function checks if domain parameter A of the curve is -3.
- [`crypto\mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13006) — This function copies the contents of group src into group dst.
- [`crypto\mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13019) — This function frees the components of an ECP group.
- [`crypto\mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13031) — This function initializes an ECP group context without loading any domain parameters.
- [`crypto\mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13043) — This function sets up an ECP group context from a standardized set of domain parameters.
- [`crypto\mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13056) — This function retrieves the list of internal group identifiers of all supported curves in the order of preference.
- [`crypto\mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13067) — This function checks if a point is the point at infinity.
- [`crypto\mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13079)
- [`crypto\mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13093) — This function frees the components of a key pair.
- [`crypto\mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13105) — Query the group that a key pair belongs to.
- [`crypto\mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13117) — This function initializes a key pair as an invalid one.
- [`crypto\mbedtls_ecp_mul`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13129) — This function performs a scalar multiplication of a point by an integer: R = m * P.
- [`crypto\mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13146) — This function performs multiplication of a point by an integer: R = m * P in a restartable way.
- [`crypto\mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13164) — This function performs multiplication and addition of two points by integers: R = m * P + n * Q
- [`crypto\mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13181) — This function performs multiplication and addition of two points by integers: R = m * P + n * Q in a restartable way.
- [`crypto\mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13199) — This function compares two points.
- [`crypto\mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13212) — This function frees the components of a point.
- [`crypto\mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13224) — This function initializes a point as zero.
- [`crypto\mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13236) — This function imports a point from unsigned binary data.
- [`crypto\mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13251) — This function imports a non-zero point from two ASCII strings.
- [`crypto\mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13266) — This function exports a point into unsigned binary data.
- [`crypto\mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13283)
- [`crypto\mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13298) — Free the components of a restart context.
- [`crypto\mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13310) — Initialize a restart context.
- [`crypto\mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9225) — Check if restart is enabled (max_ops != 0)
- [`crypto\mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9231) — The ECP checkup routine.
- [`crypto\mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9239) — Set the maximum number of basic operations done in a row.
- [`crypto\mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13322)
- [`crypto\mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13336) — This function sets a point to the point at infinity.
- [`crypto\mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13348) — This function sets up an ECP group context from a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13362) — This function extracts an elliptic curve group ID from a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13376) — This function imports a point from a TLS ECPoint record.
- [`crypto\mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13391) — This function exports an elliptic curve as a TLS ECParameters record as defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13406) — This function exports a point as a TLS ECPoint record defined in RFC 4492, Section 5.4.
- [`crypto\mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13423)
- [`crypto\mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13437)
- [`crypto\mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13452) — This function exports an elliptic curve public key.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
