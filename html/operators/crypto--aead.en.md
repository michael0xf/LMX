# Authenticated encryption

Authenticated encryption — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

AEAD encrypts a message and authenticates it. Additional data is authenticated while remaining visible. Detached variants keep the tag separate from the ciphertext; the corresponding combined variants store it with the encrypted message.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-aead"></a>
## Authenticated encryption

### AEGIS-128L

This family combines encrypt/decrypt, detached forms and key, nonce and tag size queries.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `npub`, `nsec` | Key k and nonce npub are 16 bytes each; pass NULL for nsec. A new message requires a new nonce for the same key. |
| `m`, `mlen`, `c`, `clen` | Encrypt reads m and writes c; decrypt reads c and writes m. Lengths are bytes. |
| `ad`, `adlen` | Additional data is authenticated and supplied unchanged for decrypt. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | The MAC is 32 bytes. Combined form appends it to ciphertext; detached writes it separately to mac. Output pointers report written lengths. |

- [`crypto\crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6234)

  **LMX example:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_abytes()
  ```

  Source-grounded example from the component help. Expected result: 32. Execution: NOT_RUN.

  Source: [crypto_aead_aegis128l.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4ef88f9e4de8749e).

- [`crypto\crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3776)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis128l.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bb2f9da6d4c0f428).

- [`crypto\crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4014)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis128l.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_234561cac11a3d0a).

- [`crypto\crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4290)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis128l.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6aaebc68b25450fb).

- [`crypto\crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4183)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis128l.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7255e8edc44b6748).

- [`crypto\crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6239)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis128l.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2154608646f83f89).

- [`crypto\crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1884)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis128l.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de6a1d52380ed173).

- [`crypto\crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6244)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis128l.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fef71fa88ace208b).

- [`crypto\crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6249)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_npubbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis128l.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_54ea105d344882e2).

- [`crypto\crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6254)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_nsecbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis128l.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c107613b09acc96d).

<a id="example-capi_4ef88f9e4de8749e"></a>
#### Example: `crypto\crypto_aead_aegis128l_abytes`

Query the authentication-tag length of the pinned AEGIS-128L API.

```lm2
Examples:
    usage:
        return: size_t
        run:
            return: crypto\crypto_aead_aegis128l_abytes()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_libsodium\Examples\usage\run()
```

The check expects the native result: `32`.

[LMX example](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L44) · [LMX test](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L56)

Test execution status: `NOT_RUN`.

### AEGIS-256

Family functions use the matching key, nonce and tag sizes of the selected algorithm.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `npub`, `nsec` | Key k and nonce npub are 32 bytes each; pass NULL for nsec. A new message requires a new nonce for the same key. |
| `m`, `mlen`, `c`, `clen` | Encrypt reads m and writes c; decrypt reads c and writes m. Lengths are bytes. |
| `ad`, `adlen` | Additional data is authenticated and supplied unchanged for decrypt. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | The MAC is 32 bytes. Combined form appends it to ciphertext; detached writes it separately to mac. Output pointers report written lengths. |

- [`crypto\crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6259)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_abytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dc13ee77f628a020).

- [`crypto\crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3789)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_814b28e26d3a9c7d).

- [`crypto\crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4027)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_117aacd77d669751).

- [`crypto\crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4303)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis256.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_08e00cdf68ae9da6).

- [`crypto\crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4197)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_020973d48fb59b38).

- [`crypto\crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6264)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1c0408165a18996b).

- [`crypto\crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1893)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aegis256.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_729726f8cfa5fa76).

- [`crypto\crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6269)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_50180cee47645ce1).

- [`crypto\crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6274)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_npubbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_51feb6f7f1474102).

- [`crypto\crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6279)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_nsecbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aegis256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9941f525f490b834).

### GCM and CCM

State associates the key, nonce and additional data with the encrypted message.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `ctx_`, `cipher`, `key`, `keybits`, `k` | The context holds the key and GCM/CCM state; keybits is bits. Libsodium AES256-GCM takes a 32-byte key k. |
| `iv`, `iv_len`, `npub`, `nsec` | IV/nonce has an explicit length; libsodium AES256-GCM uses npub[12] and nsec = NULL. CCM takes a nonce of 7…13 bytes. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length` | Libsodium distinguishes plaintext m and ciphertext c; Mbed TLS always reads input and writes output in the direction selected by mode. Lengths are bytes. |
| `ad`, `adlen`, `ad_len`, `add`, `add_len`, `total_ad_len`, `plaintext_len` | Additional data is authenticated. Incremental CCM takes total additional-data and message lengths before processing chunks. |
| `tag`, `tag_len`, `mac` | Detached form passes the tag/MAC separately. GCM takes a tag of 4…16 bytes; CCM takes 4, 6, 8, 10, 12, 14 or 16. |
| `output_size`, `output_length`, `output_len`, `mlen_p`, `clen_p`, `maclen_p` | Destination capacity limits writing; output pointers receive actual lengths. With incremental decrypt, finish tag verification before using plaintext. |
| `input_len`, `input_length` | Input byte count for the current CCM/GCM update call. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6284)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_abytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aes256gcm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_44903bc0a496862b).

- [`crypto\crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L5112)

  -- Precomputation interface --

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_beforenm(ctx_ := input_ctx_; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L115) · [crypto_aead_aes256gcm.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1a782b1d1592e1a).

- [`crypto\crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3802)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_452a85bc83404297).

- [`crypto\crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2599)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_afternm(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; ctx_ := input_ctx_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55449e33353daba1).

- [`crypto\crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4040)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7e54e538c7886dba).

- [`crypto\crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4105)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; ctx_ := input_ctx_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_350e1a52217d7469).

- [`crypto\crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4316)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d467006fe7aaf24).

- [`crypto\crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3368)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_afternm(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; ctx_ := input_ctx_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2750d89a355efd84).

- [`crypto\crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4211)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b464d8ca7acf549c).

- [`crypto\crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3396)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; ctx_ := input_ctx_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_34de0f0bf802107f).

- [`crypto\crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L6196)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_is_available()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aes256gcm.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d1efa0bec8bfba28).

- [`crypto\crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6289)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aes256gcm.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a5337de51a218b22).

- [`crypto\crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1902)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_aes256gcm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5add172d04cf8753).

- [`crypto\crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6294)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aes256gcm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_12161dbaef549de4).

- [`crypto\crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6299)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_npubbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aes256gcm.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b00bbf2c9a875b7).

- [`crypto\crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6304)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_nsecbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aes256gcm.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e5cf7986cad45b5).

- [`crypto\crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6309)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_aes256gcm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f87534e6d17b012).

- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14769)

  This function performs a CCM authenticated decryption of a buffer.

  **Result:** `0` on success. This indicates that the message is authentic.
  #MBEDTLS_ERR_CCM_AUTH_FAILED if the tag does not match.
  A cipher-specific error code on calculation failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_auth_decrypt(ctx := input_ctx; length := input_length; iv := input_iv; iv_len := input_iv_len; ad := input_ad; ad_len := input_ad_len; input := input_input; output := input_output; tag := input_tag; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L228) · [ccm.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c379d272b1dbe832).

- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14708)

  This function encrypts a buffer using CCM.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_encrypt_and_tag(ctx := input_ctx; length := input_length; iv := input_iv; iv_len := input_iv_len; ad := input_ad; ad_len := input_ad_len; input := input_input; output := input_output; tag := input_tag; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L137) · [ccm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5daeae7aa31bec4a).

- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14632)

  This function finishes the CCM operation and generates the authentication tag.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_finish(ctx := input_ctx; tag := input_tag; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L478) · [ccm.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_856a34175481d6ea).

- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L20976)

  This function releases and clears the specified CCM context and underlying cipher sub-context.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L97) · [ccm.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_826438a1c0b8076c).

- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L20983)

  This function initializes the specified CCM context, to make references valid, and prepare the context for mbedtls_ccm_setkey() or mbedtls_ccm_free().

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L44) · [ccm.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b4fe0f6b5c9a82b6).

- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10133)

  The CCM checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L513) · [ccm.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f830c39cb741946).

- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L14814)

  This function declares the lengths of the message and additional data for a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_set_lengths(ctx := input_ctx; total_ad_len := input_total_ad_len; plaintext_len := input_plaintext_len; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L344) · [ccm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cfa8cb4694051493).

- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14650)

  This function initializes the CCM context set in the ctx parameter and sets the encryption key.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_setkey(ctx := input_ctx; cipher := input_cipher; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L110) · [ccm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_71af5f67150fa318).

- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14793)

  This function performs a CCM* authenticated decryption of a buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_AUTH_FAILED if the tag does not match.
  A cipher-specific error code on calculation failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_auth_decrypt(ctx := input_ctx; length := input_length; iv := input_iv; iv_len := input_iv_len; ad := input_ad; ad_len := input_ad_len; input := input_input; output := input_output; tag := input_tag; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L265) · [ccm.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_851434f41b570862).

- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14731)

  This function encrypts a buffer using CCM*.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_encrypt_and_tag(ctx := input_ctx; length := input_length; iv := input_iv; iv_len := input_iv_len; ad := input_ad; ad_len := input_ad_len; input := input_input; output := input_output; tag := input_tag; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.c:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L559) · [ccm.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ecfd0bf9d5951bd4).

- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14671)

  This function starts a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_starts(ctx := input_ctx; mode := input_mode; iv := input_iv; iv_len := input_iv_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L311) · [ccm.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d05edd02ef10b834).

- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L14613)

  This function feeds an input buffer into an ongoing CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update(ctx := input_ctx; input := input_input; input_len := input_input_len; output := input_output; output_size := input_output_size; output_len := input_output_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L410) · [ccm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7036f913bdf43220).

- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14586)

  This function feeds an input buffer as associated data (authenticated but not encrypted data) in a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update_ad(ctx := input_ctx; ad := input_ad; ad_len := input_ad_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ccm.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L376) · [ccm.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b79ba3582d6c43b4).

- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16969)

  This function performs a GCM authenticated decryption of a buffer.

  **Result:** `0` if successful and authenticated.
  #MBEDTLS_ERR_GCM_AUTH_FAILED if the tag does not match.
  #MBEDTLS_ERR_GCM_BAD_INPUT if the lengths or pointers are
  not valid or a cipher-specific error code if the decryption
  failed.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_auth_decrypt(ctx := input_ctx; length := input_length; iv := input_iv; iv_len := input_iv_len; add := input_add; add_len := input_add_len; tag := input_tag; tag_len := input_tag_len; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L177) · [gcm.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4303ee9c141970c4).

- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16932)

  This function performs GCM encryption or decryption of a buffer.

  **Result:** `0` if the encryption or decryption was performed
  successfully. Note that in #MBEDTLS_GCM_DECRYPT mode,
  this does not indicate that the data is authentic.
  #MBEDTLS_ERR_GCM_BAD_INPUT if the lengths or pointers are
  not valid or a cipher-specific error code if the encryption
  or decryption failed.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_crypt_and_tag(ctx := input_ctx; mode := input_mode; length := input_length; iv := input_iv; iv_len := input_iv_len; add := input_add; add_len := input_add_len; input := input_input; output := input_output; tag_len := input_tag_len; tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L115) · [gcm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ed280348cacf334).

- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16851)

  This function finishes the GCM operation and generates the authentication tag.

  **Result:** `0` on success.
  #MBEDTLS_ERR_GCM_BAD_INPUT on failure:
  invalid value of `tag_len`,
  or `output_size` too small.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_finish(ctx := input_ctx; output := input_output; output_size := input_output_size; output_length := input_output_length; tag := input_tag; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L323) · [gcm.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cddac87033a31018).

- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21301)

  This function clears a GCM context and the underlying cipher sub-context.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L361) · [gcm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_47c86a9f37bfd538).

- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21308)

  This function initializes the specified GCM context, to make references valid, and prepares the context for mbedtls_gcm_setkey() or mbedtls_gcm_free().

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L50) · [gcm.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_874d116791a59263).

- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10189)

  The GCM checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L372) · [gcm.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f0ce30c2fc301d50).

- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16870)

  This function associates a GCM context with a cipher algorithm and a key.

  **Result:** `0` on success.
  A cipher-specific error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_setkey(ctx := input_ctx; cipher := input_cipher; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L94) · [gcm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93a2e4d9f1081363).

- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16889)

  This function starts a GCM encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_starts(ctx := input_ctx; mode := input_mode; iv := input_iv; iv_len := input_iv_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L223) · [gcm.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2f0a323bc9ba28e6).

- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16822)

  This function feeds an input buffer into an ongoing GCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_GCM_BAD_INPUT on failure:
  total input length too long,
  unsupported input/output buffer overlap detected,
  or `output_size` too small.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update(ctx := input_ctx; input := input_input; input_length := input_input_length; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L265) · [gcm.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91f74ad023313bd7).

- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16795)

  This function feeds an input buffer as associated data (authenticated but not encrypted data) in a GCM encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update_ad(ctx := input_ctx; add := input_add; add_len := input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gcm.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L450) · [gcm.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b97311855f4c5ba).

### ChaCha20-Poly1305 and XChaCha20-Poly1305

Encryption and tag verification use the same selected variant and nonce format.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `key`, `npub`, `n`, `nonce`, `nsec` | The key is 32 bytes. Nonces are 8 bytes for ChaCha20-Poly1305, 12 for IETF and 24 for XChaCha20; Mbed TLS uses 12. In libsodium, nsec = NULL. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length`, `len` | Encrypt transforms plaintext m into c; decrypt reverses it. Mbed TLS reads input and writes output according to mode. All lengths are bytes. |
| `ad`, `adlen`, `aad`, `aad_len` | Additional data is authenticated with the message; decrypt requires the same bytes. |
| `mac`, `tag`, `maclen_p`, `mlen_p`, `clen_p` | The tag/MAC is 16 bytes. Combined stores it with ciphertext, while detached passes it separately; length pointers receive result sizes. |
| `ctx`, `mode` | The Mbed TLS context goes through setkey → starts → update_aad → update → finish. Use decrypt output after tag verification. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6314)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_abytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec6b500cab4b0b8c).

- [`crypto\crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3815)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4b7373d84e33805e).

- [`crypto\crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4053)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_00a8cb4abd18f3be).

- [`crypto\crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4329)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ceba091c0f8ab8aa).

- [`crypto\crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4225)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7ca1f5f2c43f85f2).

- [`crypto\crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6319)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e07036557a8bbd2).

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3828)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cd0e8b1931f5a43c).

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4066)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c57a7db260736bf5).

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4342)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0cedb5d10010128c).

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4239)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3f177981f2947abb).

- [`crypto\crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6325)

  -- IETF ChaCha20-Poly1305 construction with a 96-bit nonce and a 32-bit internal counter --

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L14) · [crypto_aead_chacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4760d4992a0c11b3).

- [`crypto\crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1920)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ef5575b85e0ed58f).

- [`crypto\crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6330)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0acf9f8bb81a184e).

- [`crypto\crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6335)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_npubbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e5b66c71123bc8d6).

- [`crypto\crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6340)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_nsecbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_52eb74c033f5628e).

- [`crypto\crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6346)

  -- Original ChaCha20-Poly1305 construction with a 64-bit nonce and a 64-bit internal counter --

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L92) · [crypto_aead_chacha20poly1305.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aba3d3ddede0c026).

- [`crypto\crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1911)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_chacha20poly1305.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8c3d884aa974354e).

- [`crypto\crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6351)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32a4e02e87c4643f).

- [`crypto\crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6356)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_npubbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5ebb345bc12dc41d).

- [`crypto\crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6361)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_nsecbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_chacha20poly1305.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5016d86443e6d096).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6366)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_xchacha20poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7806ee22f48ef193).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3841)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e1ebe79f80a49c2d).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4079)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_xchacha20poly1305.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6696d433f10c6184).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4355)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_428380fd298fb245).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4253)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_xchacha20poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_43e86c805b324b8c).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6371)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_xchacha20poly1305.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_736ce6f9652cffca).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1929)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_aead_xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_163470819bd10f6a).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6376)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7476a5909975ffaf).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6381)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_npubbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_xchacha20poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c997018cc8004543).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6386)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_aead_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9e9751b53d527f68).

- [`crypto\crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4155)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_detached(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox_xchacha20poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_90adee2b03990c5b).

- [`crypto\crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2671)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_easy(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_acbaf4d945e6004a).

- [`crypto\crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7500)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xchacha20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec2818a1186acc56).

- [`crypto\crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7505)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_macbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6f81f4e6582f5ed2).

- [`crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7510)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_05d0d678723038d0).

- [`crypto\crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7515)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xchacha20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2da6d858905c496d).

- [`crypto\crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3174)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_detached(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox_xchacha20poly1305.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c378a6708ba4044e).

- [`crypto\crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2823)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_easy(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox_xchacha20poly1305.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b91931ceab6b49a).

- [`crypto\crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L2680)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox_xsalsa20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_04f9902e451073bc).

- [`crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7521)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_boxzerobytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xsalsa20poly1305.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L53) · [crypto_secretbox_xsalsa20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a00a65d01672793).

- [`crypto\crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7526)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xsalsa20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30b06352fbb6d978).

- [`crypto\crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2082)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox_xsalsa20poly1305.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7d1155d5b06310e4).

- [`crypto\crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7531)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_macbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xsalsa20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6290ff64d5d84300).

- [`crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7536)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xsalsa20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de64e3701bbda3a1).

- [`crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7541)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xsalsa20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ffb4bf0d877aebc).

- [`crypto\crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L2832)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_open(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox_xsalsa20poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_df53f2eedb95e476).

- [`crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7546)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_zerobytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox_xsalsa20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_21db877a58a73f53).

- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L15021)

  This function performs a complete ChaCha20-Poly1305 authenticated decryption with the previously-set key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_AUTH_FAILED
  if the data was not authentic.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `length` bytes would make the 32-bit block
  counter wrap.
  Another negative error code on other kinds of failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_auth_decrypt(ctx := input_ctx; length := input_length; nonce := input_nonce; aad := input_aad; aad_len := input_aad_len; tag := input_tag; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L300) · [chachapoly.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c1bb3fc667f9c8c7).

- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14989)

  This function performs a complete ChaCha20-Poly1305 authenticated encryption with the previously-set key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `length` bytes would make the 32-bit block
  counter wrap.
  A negative error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_encrypt_and_tag(ctx := input_ctx; length := input_length; nonce := input_nonce; aad := input_aad; aad_len := input_aad_len; input := input_input; output := input_output; tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L259) · [chachapoly.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bca474ceb7b98998).

- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14935)

  This function finished the ChaCha20-Poly1305 operation and generates the MAC (authentication tag).

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operation has not been started or has been
  finished.
  Another negative error code on other kinds of failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_finish(ctx := input_ctx; mac := input_mac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L240) · [chachapoly.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c33ca3b1bc59eabc).

- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L21011)

  This function releases and clears the specified ChaCha20-Poly1305 context.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L106) · [chachapoly.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e1d6ef8e16f58108).

- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L21017)

  This function initializes the specified ChaCha20-Poly1305 context.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L62) · [chachapoly.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0df41f23fb91b4ef).

- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10147)

  The ChaCha20-Poly1305 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L338) · [chachapoly.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7fbceb1925cdd5a).

- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14882)

  This function sets the ChaCha20-Poly1305 symmetric encryption key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_setkey(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L115) · [chachapoly.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fc8ba7588a1e548d).

- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14920)

  This function starts a ChaCha20-Poly1305 encryption or decryption operation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_starts(ctx := input_ctx; nonce := input_nonce; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L129) · [chachapoly.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90086349242cccab).

- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L14957)

  Thus function feeds data to be encrypted or decrypted into an on-going ChaCha20-Poly1305 operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operation has not been started or has been
  finished.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `len` bytes would make the 32-bit block
  counter wrap.
  Another negative error code on other kinds of failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update(ctx := input_ctx; len := input_len; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L201) · [chachapoly.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_62921816204578c9).

- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L14901)

  This function feeds additional data to be authenticated into an ongoing ChaCha20-Poly1305 operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_POLY1305_BAD_INPUT_DATA
  if `ctx` or `aad` are NULL.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operations has not been started or has been
  finished, or if the AAD has been finished.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update_aad(ctx := input_ctx; aad := input_aad; aad_len := input_aad_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [chachapoly.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L158) · [chachapoly.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ba54ff7fcc024c7a).

### Shared AEAD context

Set the key, nonce and lengths, then provide additional data and message chunks and finish with tag verification.

| Arguments | Purpose and use |
| --- | --- |
| Monocypher: `ctx`, `key`, `nonce` | Key is 32 bytes; init_djb/init_ietf/init_x takes an 8/12/24-byte nonce. Lock/unlock uses a 24-byte nonce; ctx retains state between write/read calls. |
| `plain_text`, `cipher_text`, `text_size`, `mac` | Lock/write reads plaintext, writes the same number of ciphertext bytes and MAC[16]; unlock/read checks the MAC and recovers plaintext. |
| `ad`, `ad_size`, `additional_data`, `additional_data_length` | Additional data is authenticated without encryption; its length is bytes. |
| PSA: `operation`, `alg`, `key`, `nonce`, `nonce_length` | Operation holds incremental AEAD state; alg selects the scheme, and key is a PSA key ID. Nonce has a byte length. |
| `plaintext`, `ciphertext`, `input`, `output`, `plaintext_size`, `ciphertext_size`, `output_size` | PSA encrypt/decrypt takes data and destination capacity; update reads input and writes output. Separate lengths report consumed or produced bytes. |
| `tag`, `tag_size`, `tag_length`, `m`, `mlen`, `c`, `clen`, `n`, `k` | PSA finish/verify passes a separate tag. Libsodium secretbox uses plaintext m, ciphertext c, nonce n and key k; its size functions specify buffer sizes. |
| `ad_length`, `plaintext_length`, `ciphertext_length`, `input_length`, `output_length`, `nonce_size` | `set_lengths` takes total additional-data and message lengths. `input_length` is the next chunk length; output `*_length` pointers receive bytes written. In one-shot calls, the input length is a value and the output length is a pointer. `nonce_size` is the capacity of the generated-nonce buffer. |

- [`crypto\crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L23785)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_aead_init_djb(ctx := input_ctx; key := input_key; nonce := input_nonce)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:105](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_65d0083669bd7a23).

- [`crypto\crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L23798)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_aead_init_ietf(ctx := input_ctx; key := input_key; nonce := input_nonce)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:107](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9d25129663d315e5).

- [`crypto\crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L23811)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_aead_init_x(ctx := input_ctx; key := input_key; nonce := input_nonce)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:103](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9651e5e3be7c7a79).

- [`crypto\crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L24127)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_aead_lock(cipher_text := input_cipher_text; mac := input_mac; key := input_key; nonce := input_nonce; ad := input_ad; ad_size := input_ad_size; plain_text := input_plain_text; text_size := input_text_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:82](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_227491c20a823ef3).

- [`crypto\crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L23833)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_aead_read(ctx := input_ctx; plain_text := input_plain_text; mac := input_mac; ad := input_ad; ad_size := input_ad_size; cipher_text := input_cipher_text; text_size := input_text_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:115](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_0316a740b1025af2).

- [`crypto\crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L24023)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_aead_unlock(plain_text := input_plain_text; mac := input_mac; key := input_key; nonce := input_nonce; ad := input_ad; ad_size := input_ad_size; cipher_text := input_cipher_text; text_size := input_text_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:88](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_7adfb907ea5532f1).

- [`crypto\crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L23854)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_aead_write(ctx := input_ctx; cipher_text := input_cipher_text; mac := input_mac; ad := input_ad; ad_size := input_ad_size; plain_text := input_plain_text; text_size := input_text_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:110](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_8a83be9eb1a02676).

- [`crypto\crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L2653)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f10e1bec0a0c406).

- [`crypto\crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7475)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_boxzerobytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1c42a2e6bfe928e).

- [`crypto\crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4145)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_detached(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f76ba4d2ebabf72a).

- [`crypto\crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2662)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_easy(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec4583545c41e0fe).

- [`crypto\crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7480)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e3c943d64ee5de6).

- [`crypto\crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2073)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e5f28845d38ea58).

- [`crypto\crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7485)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_macbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_892145b3988c65f1).

- [`crypto\crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7490)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_adf7766535931a6c).

- [`crypto\crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7495)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a932b334201e64dd).

- [`crypto\crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L2805)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_open(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1889b68b0fbca317).

- [`crypto\crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3164)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_detached(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9f91ce49971552f1).

- [`crypto\crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2814)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_easy(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretbox.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac9f204d57e340d5).

- [`crypto\crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6130)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_443ecbd2bfb9e203).

- [`crypto\crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7552)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretbox_zerobytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretbox.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L68) · [crypto_secretbox.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dee361a7066b698f).

- [`crypto\psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21727)

  Abort an AEAD operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c

      olen = p - out;
      print_buf("out", out, olen);

  exit:
      psa_aead_abort(&op);   // required on errors, harmless on success
      return status;
  }

  /*
   * AEAD demo: set up key/alg, print out info, encrypt messages.
   */
  static psa_status_t aead_demo(const char *info)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [psa_crypto.c:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5633) · [crypto.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2821)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5714df27aa61bc07).

- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13172)

  Process an authenticated decryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The ciphertext is not authentic.
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt(key := input_key; alg := input_alg; nonce := input_nonce; nonce_length := input_nonce_length; additional_data := input_additional_data; additional_data_length := input_additional_data_length; ciphertext := input_ciphertext; ciphertext_length := input_ciphertext_length; plaintext := input_plaintext; plaintext_size := input_plaintext_size; plaintext_length := input_plaintext_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2136) · [crypto.h:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1ed3d0bde58cbc46).

- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19302)

  Set the key for a multipart authenticated decryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or the
  library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt_setup(operation := input_operation; key := input_key; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_crypto.c:5194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5194) · [crypto.h:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2324)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9a804508be282d55).

- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13215)

  Process an authenticated encryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_aead_encrypt(key := input_key; alg := input_alg; nonce := input_nonce; nonce_length := input_nonce_length; additional_data := input_additional_data; additional_data_length := input_additional_data_length; plaintext := input_plaintext; plaintext_length := input_plaintext_length; ciphertext := input_ciphertext; ciphertext_size := input_ciphertext_size; ciphertext_length := input_ciphertext_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2060) · [crypto.h:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ab6a32337b55d92d).

- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19320)

  Set the key for a multipart authenticated encryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  unsigned char out[PSA_AEAD_ENCRYPT_OUTPUT_MAX_SIZE(MSG_MAX_SIZE)];
  unsigned char *p = out, *end = out + sizeof(out);
  unsigned char tag[PSA_AEAD_TAG_MAX_SIZE];

  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [psa_crypto.c:5186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5186) · [crypto.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c4e9f06ddd23307).

- [`crypto\psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19414)

  Finish encrypting a message in an AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `ciphertext` or `tag` buffer is too small.
  #PSA_AEAD_FINISH_OUTPUT_SIZE(`key_type`, `alg`) or
  #PSA_AEAD_FINISH_OUTPUT_MAX_SIZE can be used to determine the
  required `ciphertext` buffer size. #PSA_AEAD_TAG_LENGTH(`key_type`,
  #PSA_ERROR_INVALID_ARGUMENT
  The total length of input to psa_aead_update_ad() so far is
  less than the additional data length that was previously
  specified with psa_aead_set_lengths(), or
  the total length of input to psa_aead_update() so far is
  less than the plaintext length that was previously
  specified with psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active encryption
  operation with a nonce set), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  p += olen;
  memcpy(p, tag, olen_tag);
  p += olen_tag;

  olen = p - out;
  print_buf("out", out, olen);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [psa_crypto.c:5537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5537) · [crypto.h:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a478072b569e31b1).

- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L19343)

  Generate a random nonce for an authenticated encryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `nonce` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active aead encrypt
  operation, with no nonce set), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_aead_generate_nonce(operation := input_operation; nonce := input_nonce; nonce_size := input_nonce_size; nonce_length := input_nonce_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_crypto.c:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5237) · [crypto.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_85ead072fec7edea).

- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20683)

  Return an initial value for an AEAD operation object.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_aead_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2250) · [crypto.h:2252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_88e4c4dc89cdedee).

- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L19435)

  Declare the lengths of the message and additional data for AEAD.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  At least one of the lengths is not acceptable for the chosen
  algorithm.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, and
  psa_aead_update_ad() and psa_aead_update() must not have been
  called yet), or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_aead_set_lengths(operation := input_operation; ad_length := input_ad_length; plaintext_length := input_plaintext_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_crypto.c:5322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5322) · [crypto.h:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2469)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1f24662b2c8e3974).

- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L19243)

  Set the nonce for an authenticated encryption or decryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The size of `nonce` is not acceptable for the chosen algorithm.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with no nonce
  set), or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  unsigned char tag[PSA_AEAD_TAG_MAX_SIZE];

  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [psa_crypto.c:5299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5299) · [crypto.h:2430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c72fe519f0a209c).

- [`crypto\psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L19277)

  Encrypt or decrypt a message fragment in an active AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_AEAD_UPDATE_OUTPUT_SIZE(`key_type`, `alg`, `input_length`) or
  #PSA_AEAD_UPDATE_OUTPUT_MAX_SIZE(`input_length`) can be used to
  determine the required buffer size.
  #PSA_ERROR_INVALID_ARGUMENT
  The total length of input to psa_aead_update_ad() so far is
  less than the additional data length that was previously
  specified with psa_aead_set_lengths(), or
  the total input length overflows the plaintext length that
  was previously specified with psa_aead_set_lengths(), or
  the total message length is not acceptable for the algorithm.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, have a nonce
  set, and have lengths set if required by the algorithm), or the
  library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  p += olen;
  memcpy(p, tag, olen_tag);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [psa_crypto.c:5449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5449) · [crypto.h:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2564)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ffb3c0ccbbbd0dc5).

- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L19223)

  Pass additional data to an active AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The total input length overflows the additional data length that
  was previously specified with psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, have a nonce
  set, have lengths set if required by the algorithm, and
  psa_aead_update() must not have been called yet), or the library
  has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c

  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  p += olen;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [psa_crypto.c:5393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5393) · [crypto.h:2516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2516)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eaee7d69ca8c9502).

- [`crypto\psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19378)

  Finish authenticating and decrypting a message in an AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_SIGNATURE
  The calculations were successful, but the authentication tag is
  not correct.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `plaintext` buffer is too small.
  #PSA_AEAD_VERIFY_OUTPUT_SIZE(`key_type`, `alg`) or
  #PSA_AEAD_VERIFY_OUTPUT_MAX_SIZE can be used to determine the
  required buffer size.
  #PSA_ERROR_INVALID_ARGUMENT
  The total length of input to psa_aead_update_ad() so far is
  less than the additional data length that was previously
  specified with psa_aead_set_lengths(), or
  the total length of input to psa_aead_update() so far is
  less than the plaintext length that was previously
  specified with psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active decryption
  operation with a nonce set), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_aead_verify(operation := input_operation; plaintext := input_plaintext; plaintext_size := input_plaintext_size; plaintext_length := input_plaintext_length; tag := input_tag; tag_length := input_tag_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_crypto.c:5590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5590) · [crypto.h:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2739)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_42cd6bb114231ebc).

### Protected message streams

Stream state links successive messages; push and pull handle sending and receiving.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `k`, `header` | The key is 32 bytes. Init_push creates state and header[24]; the receiver passes that header to init_pull with the same key. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push reads a message and adds 17 bytes to ciphertext; pull recovers plaintext. Lengths are bytes, and *_p pointers receive written sizes. |
| `ad`, `adlen` | Additional data is authenticated for an individual message; pull receives the same bytes. |
| `tag`, `tag_p` | This is a message-type tag: MESSAGE, PUSH, REKEY or FINAL. Push takes tag and pull writes tag_p; the MAC is handled within ciphertext. |

- [`crypto\crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7557)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_abytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_129ebac4408885bd).

- [`crypto\crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7562)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2626b7d5dec43b92).

- [`crypto\crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L5665)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_pull(state := input_state; header := input_header; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretstream_xchacha20poly1305.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_53d0f60891f050ae).

- [`crypto\crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L5627)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_push(state := input_state; header := input_header; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretstream_xchacha20poly1305.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b64db7543d27a40d).

- [`crypto\crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7567)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_94231f0d2a95bb91).

- [`crypto\crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2091)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretstream_xchacha20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e7e41a104bdb9b2b).

- [`crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7572)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a015ac5d27bc007).

- [`crypto\crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L5689)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_pull(state := input_state; m := input_m; mlen_p := input_mlen_p; tag_p := input_tag_p; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretstream_xchacha20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_152e09fea7aeacef).

- [`crypto\crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L5651)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_push(state := input_state; c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretstream_xchacha20poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b24ee97ff44b32cc).

- [`crypto\crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L7949)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_rekey(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_secretstream_xchacha20poly1305.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ca372a9e9888eb6f).

- [`crypto\crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7577)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9803c6142137e14e).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L6153)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_final()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9df39aa25ba84d7d).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L6158)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_message()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_922c8d4c5faac1d5).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L6163)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_push()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8c73247af09ee71).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L6168)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_secretstream_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac611aa1cc7f12b6).

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
