# Asymmetric encryption and keys

Asymmetric encryption and keys — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

These operations use public and private keys for key-pair preparation, encryption, decryption and related checks. For RSA, padding and hash parameters are part of the operation choice; box operations also take the peers’ keys and a nonce.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

<a id="purpose-public-key"></a>
## Asymmetric encryption and keys

### Protected messages between peers

Peer keys and a nonce define the message context; open verifies and decrypts the received result.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt takes the recipient public key and sender secret key; open takes the sender public key and local secret key. Keypair writes both keys; a seed reproduces the pair. |
| `m`, `mlen`, `c`, `clen` | M is plaintext and c ciphertext; encrypt reads m and writes c, while open reads c and writes m. Lengths are bytes. |
| `n`, `mac`, `k` | N is the nonce for the selected box primitive; detached stores the MAC separately. Beforenm writes shared key k, and afternm reads that prepared key. |

Key/nonce/MAC buffers use their family’s sizes. Low-level padded box/open uses a zero prefix according to ZEROBYTES/BOXZEROBYTES; easy and detached take a message without that prefix.

- [`crypto\crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L27497)
- [`crypto\crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L27498)
- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L27499)
- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27500)
- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L27501)
- [`crypto\crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L27539)
- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L27540)
- [`crypto\crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L27541)
- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L27542)
- [`crypto\crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L27543)
- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27544)
- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27545)
- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27546)
- [`crypto\crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L27547)
- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L27548)
- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L27549)
- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L27550)
- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L27551)
- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L27552)
- [`crypto\crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27553)
- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27554)
- [`crypto\crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L27555)
- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L27556)
- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27557)
- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27558)
- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L27559)
- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27560)
- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L27561)

### Public-key contexts

A context combines a key, its format and supported encryption and verification operations.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `pk`, `pub`, `prv`, `info`, `type`, `pk_type`, `key_id`, `attributes` | A PK context selects the type and key; pub/prv are pair contexts, and a PSA key ID connects PK to a PSA key. Attributes specify a created or imported key. |
| `key`, `keylen`, `pwd`, `pwdlen`, `path`, `password` | Parse takes key contents and a length or a file path; encrypted keys take a separate password. PEM keylen includes the terminating NUL. |
| `input`, `ilen`, `output`, `olen`, `osize`, `buf`, `size` | Encrypt/decrypt reads input and writes output with capacity osize; olen receives the written length. A writer takes its own buffer and size. |
| `md_alg`, `hash`, `hash_len`, `sig`, `sig_len`, `options`, `rs_ctx` | Verify takes a hash and signature; md_alg/options select the verification scheme, and a restart context retains intermediate work. |
| `f_rng`, `p_rng`, `usage`, `alg` | An RNG receives its state; usage/alg specify the permitted operation when creating a PSA-backed PK. |
| `p`, `end`, `start`, `items`, `pkcs7`, `buflen` | ASN.1 parsing advances `*p` toward `end`; public-key writing moves backward from `*p`, bounded by `start`. `items` receives key debug fields. `pkcs7` is a SignedData object and `buflen` its DER input length. |
| `input_length`, `output_size`, `output_length`, `salt`, `salt_length` | PSA takes `input_length` bytes and `output_size` bytes of capacity, then writes the output size to `output_length`. For RSA-OAEP, `salt` is the optional label of `salt_length` bytes; PKCS#1 v1.5 does not use it. |

- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L28629) — Tell if a context can do the operation given by type
- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28630) — Tell if context can do the operation given by PSA algorithm
- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L28631)
- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L28632) — Create a PK context starting from a key stored in PSA.
- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L28633) — Create a PK context for the public key of a PSA key.
- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L28634)
- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28635)
- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L28636) — Quick access to an EC context inside a PK context.
- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28637) — Encrypt message (including padding if relevant).
- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L28638) — Free the components of a #mbedtls_pk_context.
- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28639) — Get the size in bits of the underlying key
- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L28640) — Get the length in bytes of the underlying key
- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L28641) — Access the type name
- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L28642) — Determine valid PSA attributes that can be used to import a key into PSA.
- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28643) — Get the key type
- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L28644) — Import a key into the PSA key store.
- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28645) — Return information associated with the given PK type
- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L28646) — Initialize a #mbedtls_pk_context (as NONE).
- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L28647)
- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L28648)
- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L28649) — Parse a public key in PEM or DER format
- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L28650) — Load and parse a public key
- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L28651) — Parse a SubjectPublicKeyInfo DER structure
- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L28652) — Free the components of a restart context
- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L28653) — Initialize a restart context
- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28655) — Initialize a PK context with the information given and allocates the type-specific PK subcontext.
- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L28656) — Initialize a PK context to wrap a PSA key.
- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28661) — Verify signature (including padding if relevant).
- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28662) — Verify signature, with options. (Includes verification of the padding depending on type.)
- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L28663) — Restartable version of mbedtls_pk_verify()
- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L28664)
- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L28665)
- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L28666)
- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L28667)
- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L28668)
- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L28677) — Unallocate all PKCS #7 data and zeroize the memory.
- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L28678)
- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L28679) — Parse a single DER formatted PKCS #7 detached signature.
- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28828)
- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28829) — Encrypt a short message with a public key.

### RSA: keys, padding and operations

The context stores key components and selected parameters; operations use that prepared context.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `pub`, `prv`, `dst`, `src`, `key` | An RSA context holds key parameters; pair checking takes public/private contexts, and copy takes source and destination. |
| `N`, `P`, `Q`, `D`, `E`, `DP`, `DQ`, `QP` | RSA components are modulus N, primes P/Q, private/public exponents D/E and CRT parameters. Raw import/export uses separate byte lengths. |
| `nbits`, `exponent`, `f_rng`, `p_rng` | Generation takes modulus width in bits, public exponent and an RNG with its state. |
| `padding`, `hash_id`, `label`, `label_len`, `mgf1_hash_id`, `expected_salt_len` | Padding/hash select the PKCS#1 scheme; OAEP takes a separate label, and PSS takes an MGF1 hash and expected salt length. |
| `input`, `output`, `output_max_len`, `olen`, `hash`, `hashlen`, `sig` | RSA operations take input/hash/signature in the selected scheme’s format. Decrypt is limited by output_max_len and writes the length to olen. |
| `decrypt_func`, `sign_func`, `key_len_func` | Callbacks perform external RSA-key operations and report key size. |
| `N_len`, `P_len`, `Q_len`, `D_len`, `E_len`, `ilen`, `md_alg`, `pk` | `N_len`…`E_len` are raw-import input lengths or raw-export capacities. `ilen` is the encrypted message length in bytes; `md_alg` selects the verified hash algorithm. `pk` is the generic key container from which an RSA context is obtained. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L28654) — Quick access to an RSA context inside a PK context.
- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L28657) — Initialize an RSA-alt context
- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L28722)
- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L28723)
- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L28724) — This function checks if a context contains at least an RSA public key.
- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L28725)
- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L28726) — This function copies the components of an RSA context.
- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L28727) — This function exports the core parameters of an RSA key.
- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L28728)
- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L28729) — This function exports core parameters of an RSA key in raw big-endian binary format.
- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L28730) — This function frees the components of an RSA key.
- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L28731) — This function generates an RSA keypair.
- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28732) — This function retrieves the length of the RSA modulus in bits.
- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L28733) — This function retrieves the length of RSA modulus in Bytes.
- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28734) — This function retrieves hash identifier of mbedtls_md_type_t type.
- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L28735) — This function retrieves padding mode of initialized RSA context.
- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L28736)
- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L28737)
- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L28738) — This function initializes an RSA context.
- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28739) — This function performs an RSA operation, then removes the message padding.
- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28740) — This function adds the message padding, then performs an RSA operation.
- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28742) — This function performs a public RSA operation and checks the message digest.
- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L28743)
- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L28744) — This function performs an RSA public key operation.
- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28745) — This function performs a PKCS#1 v2.1 OAEP decryption operation (RSAES-OAEP-DECRYPT).
- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28746) — This function performs a PKCS#1 v2.1 OAEP encryption operation (RSAES-OAEP-ENCRYPT).
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28747) — This function performs a PKCS#1 v1.5 decryption operation (RSAES-PKCS1-v1_5-DECRYPT).
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28748) — This function performs a PKCS#1 v1.5 encryption operation (RSAES-PKCS1-v1_5-ENCRYPT).
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28750) — This function performs a PKCS#1 v1.5 verification operation (RSASSA-PKCS1-v1_5-VERIFY).
- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28753) — This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).
- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28754) — This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).
- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28755) — The RSA checkup routine.
- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L28756)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
