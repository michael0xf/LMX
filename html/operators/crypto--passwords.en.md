# Passwords and key derivation

Passwords and key derivation — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A password-based derivation uses a salt and explicit memory and time costs. Verify a stored password-hash representation with its matching verification function. A KDF from an existing key serves a separate purpose: deriving keys for distinct contexts.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L105) | Additional APR services: encoding, containers, XML and data access. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-passwords"></a>
## Passwords and key derivation

### Password hashing and verification

Choose a salt and computation costs; verify a stored string representation using the parameters it contains.

| Arguments | Purpose and use |
| --- | --- |
| `pass`, `passLen`, `passwd`, `passwdlen` | Password and its byte length; a terminating NUL is excluded from the length. |
| `salt`, `saltLen`, `iterations`, `opslimit`, `memlimit`, `alg` | Retain the salt and parameters to repeat the computation. Iterations/opslimit control work, memlimit is memory bytes, and alg selects a password-hash variant. |
| `out`, `outlen`, `str` | Out receives outlen derived-key bytes. Str receives an encoded hash or supplies a stored hash to verify/needs_rehash. |
| APR: `key`, `ivSize`, `type`, `mode`, `doPad`, `f`, `p` | Passphrase creates a key in pool p using crypto context f; type/mode/doPad select the cipher and padding. IvSize receives the required IV length. |

- [`crypto\crypto_passphrase`](../../docs/core_catalog/bindings/crypto.lm2#L27832) — Create a key from the given passphrase.
- [`crypto\crypto_pwhash`](../../docs/core_catalog/bindings/crypto.lm2#L27837)
- [`crypto\crypto_pwhash_alg_default`](../../docs/core_catalog/bindings/crypto.lm2#L27840)
- [`crypto\crypto_pwhash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27885)
- [`crypto\crypto_pwhash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27886)
- [`crypto\crypto_pwhash_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27887)
- [`crypto\crypto_pwhash_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27888)
- [`crypto\crypto_pwhash_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27889)
- [`crypto\crypto_pwhash_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27890)
- [`crypto\crypto_pwhash_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27891)
- [`crypto\crypto_pwhash_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27892)
- [`crypto\crypto_pwhash_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27893)
- [`crypto\crypto_pwhash_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27894)
- [`crypto\crypto_pwhash_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27895)
- [`crypto\crypto_pwhash_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27896)
- [`crypto\crypto_pwhash_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27897)
- [`crypto\crypto_pwhash_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27898)
- [`crypto\crypto_pwhash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27899)
- [`crypto\crypto_pwhash_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27900)
- [`crypto\crypto_pwhash_str`](../../docs/core_catalog/bindings/crypto.lm2#L27921)
- [`crypto\crypto_pwhash_str_alg`](../../docs/core_catalog/bindings/crypto.lm2#L27922)
- [`crypto\crypto_pwhash_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27923)
- [`crypto\crypto_pwhash_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27924)
- [`crypto\crypto_pwhash_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27925)
- [`crypto\crypto_pwhash_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27926)

### Argon2

Inputs include the password, salt, and memory and computation parameters of the selected Argon2 variant.

| Arguments | Purpose and use |
| --- | --- |
| Monocypher: `inputs`, `extras` | Inputs contains pass/salt and their sizes; extras contains an optional key and additional data with sizes. Crypto_argon2_no_extras supplies empty extras. |
| `config`, `work_area` | Config selects Argon2d/i/id, nb_blocks, nb_passes and nb_lanes. Nb_blocks ≥ 8 × nb_lanes and nb_passes ≥ 1; work_area holds nb_blocks blocks of 1024 bytes. |
| Libsodium: `passwd`, `passwdlen`, `salt`, `opslimit`, `memlimit`, `alg` | The password has a byte length; opslimit and memlimit set computational cost and memory bytes. Alg selects the Argon2 variant. |
| `hash`, `hash_size`, `out`, `outlen`, `str` | Hash/out receives a binary result of the specified length; str is used for an encoded password hash and verification. |

- [`crypto\crypto_argon2`](../../docs/core_catalog/bindings/crypto.lm2#L27450)
- [`crypto\crypto_pwhash_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L27838)
- [`crypto\crypto_pwhash_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L27839)
- [`crypto\crypto_pwhash_argon2i`](../../docs/core_catalog/bindings/crypto.lm2#L27841)
- [`crypto\crypto_pwhash_argon2i_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L27842)
- [`crypto\crypto_pwhash_argon2i_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27843)
- [`crypto\crypto_pwhash_argon2i_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27844)
- [`crypto\crypto_pwhash_argon2i_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27845)
- [`crypto\crypto_pwhash_argon2i_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27846)
- [`crypto\crypto_pwhash_argon2i_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27847)
- [`crypto\crypto_pwhash_argon2i_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27848)
- [`crypto\crypto_pwhash_argon2i_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27849)
- [`crypto\crypto_pwhash_argon2i_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27850)
- [`crypto\crypto_pwhash_argon2i_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27851)
- [`crypto\crypto_pwhash_argon2i_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27852)
- [`crypto\crypto_pwhash_argon2i_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27853)
- [`crypto\crypto_pwhash_argon2i_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27854)
- [`crypto\crypto_pwhash_argon2i_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27855)
- [`crypto\crypto_pwhash_argon2i_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27856)
- [`crypto\crypto_pwhash_argon2i_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27857)
- [`crypto\crypto_pwhash_argon2i_str`](../../docs/core_catalog/bindings/crypto.lm2#L27858)
- [`crypto\crypto_pwhash_argon2i_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27859)
- [`crypto\crypto_pwhash_argon2i_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27860)
- [`crypto\crypto_pwhash_argon2i_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27861)
- [`crypto\crypto_pwhash_argon2i_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27862)
- [`crypto\crypto_pwhash_argon2id`](../../docs/core_catalog/bindings/crypto.lm2#L27863)
- [`crypto\crypto_pwhash_argon2id_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L27864)
- [`crypto\crypto_pwhash_argon2id_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27865)
- [`crypto\crypto_pwhash_argon2id_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27866)
- [`crypto\crypto_pwhash_argon2id_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27867)
- [`crypto\crypto_pwhash_argon2id_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27868)
- [`crypto\crypto_pwhash_argon2id_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27869)
- [`crypto\crypto_pwhash_argon2id_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27870)
- [`crypto\crypto_pwhash_argon2id_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27871)
- [`crypto\crypto_pwhash_argon2id_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27872)
- [`crypto\crypto_pwhash_argon2id_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27873)
- [`crypto\crypto_pwhash_argon2id_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27874)
- [`crypto\crypto_pwhash_argon2id_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27875)
- [`crypto\crypto_pwhash_argon2id_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27876)
- [`crypto\crypto_pwhash_argon2id_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27877)
- [`crypto\crypto_pwhash_argon2id_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27878)
- [`crypto\crypto_pwhash_argon2id_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27879)
- [`crypto\crypto_pwhash_argon2id_str`](../../docs/core_catalog/bindings/crypto.lm2#L27880)
- [`crypto\crypto_pwhash_argon2id_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27881)
- [`crypto\crypto_pwhash_argon2id_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27882)
- [`crypto\crypto_pwhash_argon2id_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27883)
- [`crypto\crypto_pwhash_argon2id_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27884)

### Keys from existing key material

Deriving subkeys associates the source key with a context, identifier or additional input defined by the selected KDF.

| Arguments | Purpose and use |
| --- | --- |
| `key`, `k`, `subkey`, `subkey_len`, `subkey_id`, `ctx` | Libsodium KDF takes a master key, numeric subkey ID and fixed context; subkey receives subkey_len bytes. Keygen fills the master key. |
| PSA: `operation`, `alg`, `capacity`, `step` | Operation holds derivation state; alg selects the algorithm and step the next input’s role. Capacity limits output bytes. |
| `data`, `data_length`, `value`, `private_key`, `peer_key`, `peer_key_length` | The selected step takes bytes, an integer or key-agreement material. A private key is an ID, while a peer key is a buffer. |
| `output`, `output_length`, `attributes`, `expected`, `expected_length` | Output receives derived bytes; output_key creates a key using attributes. Verify compares derivation with expected bytes of the supplied length. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Additional production parameters for the derived key. The custom form reads `custom` and separate `custom_data` bytes; the ext form reads `params`, with `params_data_length` giving the byte length of `params->data`. |

- [`crypto\crypto_kdf_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27739)
- [`crypto\crypto_kdf_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27740)
- [`crypto\crypto_kdf_blake2b_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27741)
- [`crypto\crypto_kdf_blake2b_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L27742)
- [`crypto\crypto_kdf_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27743)
- [`crypto\crypto_kdf_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27744)
- [`crypto\crypto_kdf_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27745)
- [`crypto\crypto_kdf_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27746)
- [`crypto\crypto_kdf_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L27747)
- [`crypto\crypto_kdf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27768)
- [`crypto\crypto_kdf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27769)
- [`crypto\crypto_kdf_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27770)
- [`crypto\psa_key_derivation_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28884) — Abort a key derivation operation.
- [`crypto\psa_key_derivation_get_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L28885) — Retrieve the current capacity of a key derivation operation.
- [`crypto\psa_key_derivation_input_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28886) — Provide an input for key derivation or key agreement.
- [`crypto\psa_key_derivation_input_integer`](../../docs/core_catalog/bindings/crypto.lm2#L28887) — Provide a numeric input for key derivation or key agreement.
- [`crypto\psa_key_derivation_input_key`](../../docs/core_catalog/bindings/crypto.lm2#L28888) — Provide an input for key derivation in the form of a key.
- [`crypto\psa_key_derivation_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L28889)
- [`crypto\psa_key_derivation_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28890)
- [`crypto\psa_key_derivation_output_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28891) — Read some data from a key derivation operation.
- [`crypto\psa_key_derivation_output_key`](../../docs/core_catalog/bindings/crypto.lm2#L28892) — Derive a key from an ongoing key derivation operation.
- [`crypto\psa_key_derivation_output_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L28893) — Derive a key from an ongoing key derivation operation with custom production parameters.
- [`crypto\psa_key_derivation_output_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28894)
- [`crypto\psa_key_derivation_set_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L28895) — Set the maximum capacity of a key derivation operation.
- [`crypto\psa_key_derivation_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28896) — Set up a key derivation operation.
- [`crypto\psa_key_derivation_verify_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28897) — Compare output data from a key derivation operation to an expected value.
- [`crypto\psa_key_derivation_verify_key`](../../docs/core_catalog/bindings/crypto.lm2#L28898) — Compare output data from a key derivation operation to an expected value stored in a key object.

### HKDF: extract and expand

Extract obtains an intermediate key; expand produces the requested output length with the supplied info.

| Arguments | Purpose and use |
| --- | --- |
| `ikm`, `ikm_len`, `ikm_size`, `salt`, `salt_len`, `salt_size` | Extract takes input key material and a salt; sizes are bytes. |
| `prk`, `prk_len`, `prk_size` | PRK is extract output and expand input; its size must suit the selected hash. |
| `info`, `info_len`, `info_size`, `ctx`, `ctx_len` | Context/info separates derived-key purposes; it is a byte string with an explicit length. |
| `okm`, `okm_len`, `okm_size`, `out`, `out_len` | Output key material and requested length. Mbed TLS HKDF output does not exceed 255 × the hash size. |
| `md`, `state` | Md selects the Mbed TLS hash; state holds incremental extract state. |

- [`crypto\crypto_kdf_hkdf_sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27748)
- [`crypto\crypto_kdf_hkdf_sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27749)
- [`crypto\crypto_kdf_hkdf_sha256_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27750)
- [`crypto\crypto_kdf_hkdf_sha256_extract`](../../docs/core_catalog/bindings/crypto.lm2#L27751)
- [`crypto\crypto_kdf_hkdf_sha256_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L27752)
- [`crypto\crypto_kdf_hkdf_sha256_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L27753)
- [`crypto\crypto_kdf_hkdf_sha256_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L27754)
- [`crypto\crypto_kdf_hkdf_sha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27755)
- [`crypto\crypto_kdf_hkdf_sha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27756)
- [`crypto\crypto_kdf_hkdf_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27757)
- [`crypto\crypto_kdf_hkdf_sha512_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27758)
- [`crypto\crypto_kdf_hkdf_sha512_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27759)
- [`crypto\crypto_kdf_hkdf_sha512_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27760)
- [`crypto\crypto_kdf_hkdf_sha512_extract`](../../docs/core_catalog/bindings/crypto.lm2#L27761)
- [`crypto\crypto_kdf_hkdf_sha512_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L27762)
- [`crypto\crypto_kdf_hkdf_sha512_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L27763)
- [`crypto\crypto_kdf_hkdf_sha512_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L27764)
- [`crypto\crypto_kdf_hkdf_sha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27765)
- [`crypto\crypto_kdf_hkdf_sha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27766)
- [`crypto\crypto_kdf_hkdf_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27767)
- [`crypto\crypto_sha512_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L27994)
- [`crypto\crypto_sha512_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27995)
- [`crypto\mbedtls_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L28471) — This is the HMAC-based Extract-and-Expand Key Derivation Function (HKDF).
- [`crypto\mbedtls_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L28472) — Expand the supplied prk into several additional pseudorandom keys, which is the output of the HKDF.
- [`crypto\mbedtls_hkdf_extract`](../../docs/core_catalog/bindings/crypto.lm2#L28473) — Take the input keying material ikm and extract from it a fixed-length pseudorandom key prk.

### scrypt

Memory and computation parameters determine the cost of deriving a key from a password.

| Arguments | Purpose and use |
| --- | --- |
| `passwd`, `passwdlen`, `salt`, `saltlen` | Password and salt are byte buffers with separate explicit lengths. |
| `N`, `r`, `p`, `opslimit`, `memlimit` | Low-level scrypt takes cost N, block size r and parallelization p; the high-level API takes opslimit and a byte memlimit. |
| `out`, `outlen`, `buf`, `buflen`, `str` | Out/buf receives derived bytes; str holds an encoded password hash for verify/needs_rehash. |

- [`crypto\crypto_pwhash_scryptsalsa208sha256`](../../docs/core_catalog/bindings/crypto.lm2#L27901)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27902)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27903)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_ll`](../../docs/core_catalog/bindings/crypto.lm2#L27904)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27905)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27906)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27907)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27908)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27909)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27910)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27911)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27912)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27913)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27914)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27915)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_str`](../../docs/core_catalog/bindings/crypto.lm2#L27916)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27917)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27918)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27919)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27920)

### Password-authenticated key exchange

PAKE state connects the password, peer roles and the sequence of input and output messages.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `operation`, `inputs`, `cipher_suite`, `role` | A J-PAKE/PSA context holds exchange progress; the cipher suite and role select parameters and participant side. |
| `secret`, `password_len`, `user_id`, `user_id_len`, `user_id_size`, `peer_id`, `peer_id_len`, `peer_id_size` | The password and participant identities are buffers with byte lengths. |
| `buf`, `len`, `olen`, `buffer`, `buffer_size`, `buffer_length`, `step` | Read/input consumes an exchange step; write/output writes it to a buffer and reports its length. Step selects the PSA PAKE component type. |
| `hash`, `curve`, `point_format`, `algorithm`, `primitive`, `f_rng`, `p_rng` | Both parties use matching hash/curve and point format; an RNG is passed with its state. |
| `password`, `peer_id_length`, `peer_len`, `user_len`, `input_length`, `output_size`, `output_length` | `set_password_key` uses `password` as a password-key ID. `peer_len`/`user_len` and `peer_id_length` receive identity lengths. `input_length` is step input size, `output_size` its output-buffer capacity, and `output_length` the bytes written. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_ecjpake_check`](../../docs/core_catalog/bindings/crypto.lm2#L28394) — Check if an ECJPAKE context is ready for use.
- [`crypto\mbedtls_ecjpake_derive_secret`](../../docs/core_catalog/bindings/crypto.lm2#L28395) — Derive the shared secret (TLS: Pre-Master Secret).
- [`crypto\mbedtls_ecjpake_free`](../../docs/core_catalog/bindings/crypto.lm2#L28396) — This clears an ECJPAKE context and frees any embedded data structure.
- [`crypto\mbedtls_ecjpake_init`](../../docs/core_catalog/bindings/crypto.lm2#L28397) — Initialize an ECJPAKE context.
- [`crypto\mbedtls_ecjpake_read_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L28398) — Read and process the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).
- [`crypto\mbedtls_ecjpake_read_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L28399) — Read and process the second round message (TLS: contents of the Client/ServerKeyExchange).
- [`crypto\mbedtls_ecjpake_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28400)
- [`crypto\mbedtls_ecjpake_set_point_format`](../../docs/core_catalog/bindings/crypto.lm2#L28401) — Set the point format for future reads and writes.
- [`crypto\mbedtls_ecjpake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28402) — Set up an ECJPAKE context for use.
- [`crypto\mbedtls_ecjpake_write_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L28403) — Generate and write the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).
- [`crypto\mbedtls_ecjpake_write_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L28404) — Generate and write the second round message (TLS: contents of the Client/ServerKeyExchange).
- [`crypto\mbedtls_ecjpake_write_shared_key`](../../docs/core_catalog/bindings/crypto.lm2#L28405) — Write the shared key material to be passed to a Key Derivation Function as described in RFC8236.
- [`crypto\psa_crypto_driver_pake_get_cipher_suite`](../../docs/core_catalog/bindings/crypto.lm2#L28845) — Get the cipher suite from given inputs.
- [`crypto\psa_crypto_driver_pake_get_password`](../../docs/core_catalog/bindings/crypto.lm2#L28846) — Get the password from given inputs.
- [`crypto\psa_crypto_driver_pake_get_password_len`](../../docs/core_catalog/bindings/crypto.lm2#L28847) — Get the length of the password in bytes from given inputs.
- [`crypto\psa_crypto_driver_pake_get_peer`](../../docs/core_catalog/bindings/crypto.lm2#L28848) — Get the peer id from given inputs.
- [`crypto\psa_crypto_driver_pake_get_peer_len`](../../docs/core_catalog/bindings/crypto.lm2#L28849) — Get the length of the peer id in bytes from given inputs.
- [`crypto\psa_crypto_driver_pake_get_user`](../../docs/core_catalog/bindings/crypto.lm2#L28850) — Get the user id from given inputs.
- [`crypto\psa_crypto_driver_pake_get_user_len`](../../docs/core_catalog/bindings/crypto.lm2#L28851) — Get the length of the user id in bytes from given inputs.
- [`crypto\psa_pake_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28912) — Abort a PAKE operation.
- [`crypto\psa_pake_cipher_suite_init`](../../docs/core_catalog/bindings/crypto.lm2#L28913)
- [`crypto\psa_pake_cs_get_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L28914) — Retrieve the PAKE algorithm from a PAKE cipher suite.
- [`crypto\psa_pake_cs_get_bits`](../../docs/core_catalog/bindings/crypto.lm2#L28915) — Retrieve the PAKE primitive bit-size from a PAKE cipher suite.
- [`crypto\psa_pake_cs_get_family`](../../docs/core_catalog/bindings/crypto.lm2#L28916) — Retrieve the PAKE family from a PAKE cipher suite.
- [`crypto\psa_pake_cs_get_hash`](../../docs/core_catalog/bindings/crypto.lm2#L28917) — Retrieve the hash algorithm from a PAKE cipher suite.
- [`crypto\psa_pake_cs_get_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28918) — Retrieve the primitive from a PAKE cipher suite.
- [`crypto\psa_pake_cs_set_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L28919) — Declare the PAKE algorithm for the cipher suite.
- [`crypto\psa_pake_cs_set_hash`](../../docs/core_catalog/bindings/crypto.lm2#L28920) — Declare the hash algorithm for a PAKE cipher suite.
- [`crypto\psa_pake_cs_set_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28921) — Declare the primitive for a PAKE cipher suite.
- [`crypto\psa_pake_get_implicit_key`](../../docs/core_catalog/bindings/crypto.lm2#L28922) — Get implicitly confirmed shared secret from a PAKE.
- [`crypto\psa_pake_input`](../../docs/core_catalog/bindings/crypto.lm2#L28923) — Provide input for a step of a password-authenticated key exchange.
- [`crypto\psa_pake_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28924)
- [`crypto\psa_pake_output`](../../docs/core_catalog/bindings/crypto.lm2#L28925) — Get output for a step of a password-authenticated key exchange.
- [`crypto\psa_pake_set_password_key`](../../docs/core_catalog/bindings/crypto.lm2#L28926) — Set the password for a password-authenticated key exchange from key ID.
- [`crypto\psa_pake_set_peer`](../../docs/core_catalog/bindings/crypto.lm2#L28927) — Set the peer ID for a password-authenticated key exchange.
- [`crypto\psa_pake_set_role`](../../docs/core_catalog/bindings/crypto.lm2#L28928) — Set the application role for a password-authenticated key exchange.
- [`crypto\psa_pake_set_user`](../../docs/core_catalog/bindings/crypto.lm2#L28929) — Set the user ID for a password-authenticated key exchange.
- [`crypto\psa_pake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28930) — Set the session information for a password-authenticated key exchange.

### PKCS and PBKDF2

These families derive key material according to the parameters of their format and derivation function.

| Arguments | Purpose and use |
| --- | --- |
| `password`, `plen`, `pwd`, `pwdlen`, `salt`, `saltlen`, `slen` | Password and salt with byte lengths are used for PBKDF2 or PKCS derivation. |
| `iterations`, `iteration_count`, `key_length`, `id` | Iterations sets the repetition count, and key_length the output byte length; PKCS#12 id selects key, IV or MAC derivation. |
| `ctx`, `mbedtls_md`, `md_type`, `md_alg`, `cipher_alg`, `cipher_type`, `mode` | Hash/cipher descriptors and mode select PKCS/PBKDF algorithms; ctx holds an HMAC context where required by the function. |
| `oid`, `pbe_params`, `data`, `datalen`, `len`, `output`, `output_size`, `output_len` | PBE takes algorithm parameters and input bytes; output has an explicit capacity, and output_len receives the written length. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_oid_get_pkcs12_pbe_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28620) — Translate PKCS#12 PBE algorithm OID into md_type and cipher_type
- [`crypto\mbedtls_pkcs12_derivation`](../../docs/core_catalog/bindings/crypto.lm2#L28669) — The PKCS#12 derivation function uses a password and a salt to produce pseudo-random bits for a particular "purpose".
- [`crypto\mbedtls_pkcs12_pbe`](../../docs/core_catalog/bindings/crypto.lm2#L28670)
- [`crypto\mbedtls_pkcs12_pbe_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28671) — PKCS12 Password Based function (encryption / decryption) for cipher-based and mbedtls_md-based PBE's
- [`crypto\mbedtls_pkcs5_pbes2`](../../docs/core_catalog/bindings/crypto.lm2#L28672)
- [`crypto\mbedtls_pkcs5_pbes2_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28673) — PKCS#5 PBES2 function
- [`crypto\mbedtls_pkcs5_pbkdf2_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L28674)
- [`crypto\mbedtls_pkcs5_pbkdf2_hmac_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28675) — PKCS#5 PBKDF2 using HMAC without using the HMAC context
- [`crypto\mbedtls_pkcs5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28676)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
