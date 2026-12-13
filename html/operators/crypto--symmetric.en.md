# Symmetric ciphers

Symmetric ciphers — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Symmetric encryption uses a shared secret key. Select an algorithm and mode, prepare the key and IV or nonce, then process data. Streaming variants accept chunks; finalization completes the selected mode’s state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26165) | Encryption, hashing, key exchange and digital signatures. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L7) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-symmetric"></a>
## Symmetric ciphers

### ChaCha20 and key derivation

Variants differ in nonce and counter representation; HChaCha20 derives a subkey.

| Arguments | Purpose and use |
| --- | --- |
| `key`, `k` | The input key is 32 bytes. Keygen functions instead fill the supplied 32-byte buffer. |
| `nonce`, `n` | Monocypher: djb uses 8 bytes, ietf 12, and x 24. Libsodium ChaCha20/IETF/XChaCha20 uses the same sizes; Mbed TLS uses 12 bytes. |
| `ctr`, `ic`, `counter` | The starting 64-byte block number; 0 starts the stream. Monocypher ctr is 64-bit for djb/x and 32-bit for ietf. Libsodium ic follows the variant; Mbed TLS counter is 32-bit. |
| `plain_text`, `cipher_text`, `text_size` | Monocypher reads text_size bytes and writes the same amount. Plain_text = NULL produces the keystream. Input and output must be identical buffers or non-overlapping. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `size` | XOR/crypt/update transforms an input message into an output buffer of the same length; lengths are bytes. Stream without xor writes clen keystream bytes. In core_hchacha20, c instead supplies a constant. |
| HChaCha20: `in`, `out`, `key` / `k`, `c` | Crypto_chacha20_h takes in[16] and key[32], and writes out[32]; it has no counter. Crypto_core_hchacha20 uses the same sizes and additionally takes c[16], or NULL for the standard constant. |
| `ctx`, `verbose` | In Mbed TLS, one ctx goes through init → setkey → starts → update → free and retains the block remainder between updates. Input/output must be identical or non-overlapping; verbose controls self-test output. |
| `return` | Monocypher djb/ietf/x returns the next ctr: the initial ctr + ceil(text_size / 64). HChaCha20 writes its result through out. Keybytes/noncebytes queries return sizes without arguments. |

For a new message, use a new nonce with the same key. Monocypher continues from the returned ctr; to match a single call, all intermediate chunks must be multiples of 64 bytes. These stream functions encrypt without a MAC.

- [`crypto\crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L26666)

  ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 8-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

  **Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

  **Call shape [`crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L26666):**

  ```lm2
  crypto\monocypher\crypto_chacha20_djb(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

  </details>

  **C implementation:** [monocypher.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-220)

  Source: [monocypher.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-220) · [monocypher.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-256) · [LMX adapter: crypto.lm2:26645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26645)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_de3740ee022f0358).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:256 (monocypher: crypto_chacha20_djb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-256) · [LMX adapter: crypto.lm2:26645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26645)

- [`crypto\crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L26964)

  HChaCha20 derives a 32-byte output from a 32-byte key and 16-byte input. The XChaCha20 implementation uses it to obtain its subkey before calling ChaCha20.

  **Result:** No C return value; the result is written to out.

  **Call shape [`crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L26964):**

  ```lm2
  crypto\monocypher\crypto_chacha20_h(input_out input_key input_in)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a specialized construction, not a general-purpose hash. See the [official HChaCha20 usage section](https://monocypher.org/manual/chacha20) for its intended use.

  </details>

  **C implementation:** [monocypher.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-205)

  Source: [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-288) · [monocypher.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_3ad2ad99796abd31).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:250 (monocypher: crypto_chacha20_h)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-250) · [LMX adapter: crypto.lm2:26954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26954)

- [`crypto\crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L26640)

  ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 12-byte nonce and a 32-bit block counter. A null plain_text requests the raw stream.

  **Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

  **Call shape [`crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L26640):**

  ```lm2
  crypto\monocypher\crypto_chacha20_ietf(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

  </details>

  **C implementation:** [monocypher.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-279)

  Source: [monocypher.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-279) · [monocypher.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-262) · [LMX adapter: crypto.lm2:26619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26619)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_bfa8ba0694e99bdb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:262 (monocypher: crypto_chacha20_ietf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-262) · [LMX adapter: crypto.lm2:26619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26619)

- [`crypto\crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L26692)

  XChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 24-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

  **Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

  **Call shape [`crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L26692):**

  ```lm2
  crypto\monocypher\crypto_chacha20_x(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

  </details>

  **C implementation:** [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-288)

  Source: [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-288) · [monocypher.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-268) · [LMX adapter: crypto.lm2:26671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26671)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_013c815f79d9dcfb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:268 (monocypher: crypto_chacha20_x)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-268) · [LMX adapter: crypto.lm2:26671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26671)

- [`crypto\crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L4230)

  **Call shape [`crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L4230):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20(input_out input_in input_k input_c)
  ```

  **C implementation:** [core_hchacha20.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=en#line-17)

  Source: [crypto_core_hchacha20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=en#line-28) · [LMX adapter: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1f3b1bfa47d9649d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170)

  **Call shape [`crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_constbytes()
  ```

  **C implementation:** [core_hchacha20.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=en#line-90)

  Source: [crypto_core_hchacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_206212b173409fff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175)

  **Call shape [`crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_inputbytes()
  ```

  **C implementation:** [core_hchacha20.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=en#line-78)

  Source: [crypto_core_hchacha20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_549267bcd2933f29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180)

  **Call shape [`crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_keybytes()
  ```

  **C implementation:** [core_hchacha20.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=en#line-84)

  Source: [crypto_core_hchacha20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f0894491ba821875).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185)

  **Call shape [`crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_outputbytes()
  ```

  **C implementation:** [core_hchacha20.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=en#line-72)

  Source: [crypto_core_hchacha20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0d99c88e9a18b73a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6014)

  ChaCha20 with a 64-bit nonce and a 64-bit counter, as originally designed

  **Call shape [`crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6014):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20(input_c input_clen input_n input_k)
  ```

  **C implementation:** [stream_chacha20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-60)

  Source: [crypto_stream_chacha20.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-35) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993) · [crypto_stream_chacha20.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-38) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bc64b56d7f4d306c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L6024)

  **Call shape [`crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L6024):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf(input_c input_clen input_n input_k)
  ```

  **C implementation:** [stream_chacha20.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-126)

  Source: [crypto_stream_chacha20.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-75) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993) · [stream_chacha20.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d7242f529a0e2c55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8235)

  ChaCha20 with a 96-bit nonce and a 32-bit counter (IETF)

  **Call shape [`crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8235):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_keybytes()
  ```

  <a id="worked-capi_04fb3d65982a0ea6"></a>
  **LMX example · `crypto_stream_chacha20_ietf_keybytes`**

  How much space does a hexadecimal display of `crypto_stream_chacha20_ietf_keybytes()` bytes take?

  ```lm2
  size_t:
      bytes := crypto\libsodium\crypto_stream_chacha20_ietf_keybytes()
      hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [stream_chacha20.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-44)

  Source: [crypto_stream_chacha20.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-59) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789) · [crypto_stream_chacha20.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-63) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_04fb3d65982a0ea6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9003)

  **Call shape [`crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9003):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_keygen(input_k)
  ```

  **C implementation:** [stream_chacha20.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-160)

  Source: [crypto_stream_chacha20.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-93) · [LMX adapter: crypto.lm2:8998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8998) · [stream_chacha20.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f2bc6d32c93487a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8240)

  **Call shape [`crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8240):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_messagebytes_max()
  ```

  **C implementation:** [stream_chacha20.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-54)

  Source: [crypto_stream_chacha20.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-72) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c9e237a2e9300137).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8245)

  **Call shape [`crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8245):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_noncebytes()
  ```

  **C implementation:** [stream_chacha20.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-49)

  Source: [crypto_stream_chacha20.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-67) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_012e45976910afea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4737)

  **Call shape [`crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4737):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [stream_chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-149)

  Source: [crypto_stream_chacha20.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-80) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [stream_chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f2c83ecd18380a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4956)

  **Call shape [`crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4956):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **C implementation:** [stream_chacha20.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-136)

  Source: [crypto_stream_chacha20.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-86) · [LMX adapter: crypto.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4939) · [stream_chacha20.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6855d3d0f9239fd2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8250)

  **Call shape [`crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8250):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_keybytes()
  ```

  **C implementation:** [stream_chacha20.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-28)

  Source: [crypto_stream_chacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bdc39adb65838817).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8993)

  **Call shape [`crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8993):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_keygen(input_k)
  ```

  **C implementation:** [stream_chacha20.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-166)

  Source: [crypto_stream_chacha20.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-56) · [LMX adapter: crypto.lm2:8988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8988) · [stream_chacha20.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1c603cdfcc8b93a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8255)

  **Call shape [`crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8255):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_messagebytes_max()
  ```

  **C implementation:** [stream_chacha20.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-38)

  Source: [crypto_stream_chacha20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2f98c8ae0ce2057c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8260)

  **Call shape [`crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8260):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_noncebytes()
  ```

  **C implementation:** [stream_chacha20.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-33)

  Source: [crypto_stream_chacha20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e56f4f2b10b0379).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4748)

  **Call shape [`crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4748):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [stream_chacha20.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-82)

  Source: [crypto_stream_chacha20.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-43) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [stream_chacha20.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a6dce278186bbe7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4978)

  **Call shape [`crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4978):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **C implementation:** [stream_chacha20.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-70)

  Source: [crypto_stream_chacha20.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=en#line-49) · [LMX adapter: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4961) · [stream_chacha20.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_08cd364944ae1414).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6066)

  **Call shape [`crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6066):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20(input_c input_clen input_n input_k)
  ```

  **C implementation:** [stream_xchacha20.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-29)

  Source: [crypto_stream_xchacha20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=en#line-36) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993) · [stream_xchacha20.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8ebc10ecdff6a2d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8326)

  **Call shape [`crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8326):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_keybytes()
  ```

  **C implementation:** [stream_xchacha20.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-11)

  Source: [crypto_stream_xchacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f7b7e64153d553da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9043)

  **Call shape [`crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9043):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_keygen(input_k)
  ```

  **C implementation:** [stream_xchacha20.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-65)

  Source: [crypto_stream_xchacha20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=en#line-54) · [LMX adapter: crypto.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-9038) · [stream_xchacha20.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ceb4864399c58710).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8331)

  **Call shape [`crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8331):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_messagebytes_max()
  ```

  **C implementation:** [stream_xchacha20.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-23)

  Source: [crypto_stream_xchacha20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aea88c8a30be51ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336)

  **Call shape [`crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_noncebytes()
  ```

  **C implementation:** [stream_xchacha20.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-17)

  Source: [crypto_stream_xchacha20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9b679bdc788a652f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4792)

  **Call shape [`crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4792):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [stream_xchacha20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-57)

  Source: [crypto_stream_xchacha20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=en#line-41) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [stream_xchacha20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_819352fda1fcf165).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5002)

  **Call shape [`crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5002):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **C implementation:** [stream_xchacha20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-45)

  Source: [crypto_stream_xchacha20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=en#line-47) · [LMX adapter: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4961) · [stream_xchacha20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_20679c5c83c220a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L12001)

  This function encrypts or decrypts data with ChaCha20 and the given key and nonce.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `size` bytes would make the 32-bit block
  counter wrap.
  A negative error code on failure.

  **Call shape [`mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L12001):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_crypt(input_key input_nonce input_counter input_size input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Since ChaCha20 is a stream cipher, the same operation is
  used for encrypting and decrypting data.

  warning: You must never use the same (key, nonce) pair more than
  once. This would void any confidentiality guarantees for
  the messages encrypted with the same nonce and key.

  note: The `input` and `output` pointers must either be equal or
  point to non-overlapping buffers.

  </details>

  **C implementation:** [chacha20.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=en#line-311)

  Source: [chacha20.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-157) · [LMX adapter: crypto.lm2:11983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11983) · [chacha20.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-188) · [LMX adapter: crypto.lm2:11983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11983)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55e8cc6a33d71901).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L23623)

  This function releases and clears the specified ChaCha20 context.

  **Call shape [`mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L23623):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL, it must point to an initialized context.

  </details>

  **C implementation:** [chacha20.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=en#line-158)

  Source: [chacha20.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-67) · [LMX adapter: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23617) · [chacha20.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-76) · [LMX adapter: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cae57c2f3490572d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L23629)

  This function initializes the specified ChaCha20 context.

  **Call shape [`mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L23629):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It must be the first API called before using
  the context.

  It is usually followed by calls to
  mbedtls_chacha20_setkey() and
  mbedtls_chacha20_starts(), then one or more calls to
  to `mbedtls_chacha20_update`(), and finally to
  mbedtls_chacha20_free().

  </details>

  **C implementation:** [chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=en#line-149)

  Source: [chacha20.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-50) · [LMX adapter: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23617) · [chacha20.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-65) · [LMX adapter: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2344b8504c5fb14b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298)

  The ChaCha20 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_self_test(input_verbose)
  ```

  **C implementation:** [chacha20.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=en#line-526)

  Source: [chacha20.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-196) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263) · [chacha20.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-202) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1cd551f68f7031fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15793)

  This function sets the encryption/decryption key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA if ctx or key is NULL.

  **Call shape [`mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15793):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_setkey(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_chacha20_starts() to set a nonce before you
  start encrypting/decrypting data with
  mbedtls_chacha_update().

  note: After using this function, you must also call

  </details>

  **C implementation:** [chacha20.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=en#line-165)

  Source: [chacha20.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-78) · [LMX adapter: crypto.lm2:15783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15783) · [chacha20.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-94) · [LMX adapter: crypto.lm2:15783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15783)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a48325d93201f6e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15778)

  This function sets the nonce and initial counter value.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA if ctx or nonce is
  NULL.

  **Call shape [`mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15778):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_starts(input_ctx input_nonce input_counter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: A ChaCha20 context can be re-used with the same key by
  calling this function to change the nonce.

  warning: You must never use the same nonce twice with the same key.
  This would void any confidentiality guarantees for the
  messages encrypted with the same nonce and key.

  </details>

  **C implementation:** [chacha20.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=en#line-187)

  Source: [chacha20.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-97) · [LMX adapter: crypto.lm2:15766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15766) · [chacha20.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-116) · [LMX adapter: crypto.lm2:15766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15766)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7ab7013c4080ff2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L15814)

  This function encrypts or decrypts data.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `size` bytes would make the 32-bit block
  counter wrap.
  A negative error code on failure.

  **Call shape [`mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L15814):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_update(input_ctx input_size input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Since ChaCha20 is a stream cipher, the same operation is
  used for encrypting and decrypting data.

  mbedtls_chacha20_starts() must be called at least once
  to setup the context before this function can be called.

  note: The `input` and `output` pointers must either be equal or
  point to non-overlapping buffers.

  note: `mbedtls_chacha20_setkey`() and
  note: This function can be called multiple times in a row in
  order to encrypt of decrypt data piecewise with the same
  key and nonce.

  </details>

  **C implementation:** [chacha20.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=en#line-252)

  Source: [chacha20.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-120) · [LMX adapter: crypto.lm2:15798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15798) · [chacha20.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=en#line-152) · [LMX adapter: crypto.lm2:15798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15798)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d0e4fd6b3b33bb6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Salsa20 and XSalsa20

Stream operations produce keystream bytes or apply them to data with XOR.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `n`, `ic` | The key is 32 bytes. A Salsa20 nonce is 8 bytes and XSalsa20 is 24; ic is the initial 64-bit number of a 64-byte block. |
| `m`, `mlen`, `c`, `clen` | Xor reads m and writes the same number of bytes to c; stream without xor writes clen keystream bytes. |
| Core: `in`, `out`, `c` | Core takes in[16] and optional constant c[16]; out is 64 bytes for Salsa20 and 32 for HSalsa20. NULL c selects the standard constant. |

- [`crypto\crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4239)

  version 20080912 D. J. Bernstein Public domain.

  **Call shape [`crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4239):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20(input_out input_in input_k input_c)
  ```

  **C implementation:** [core_hsalsa20_ref2.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fref2%2Fcore_hsalsa20_ref2.c&lang=en#line-17)

  Source: [core_hsalsa20_ref2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fref2%2Fcore_hsalsa20_ref2.c&lang=en#line-1) · [crypto_core_hsalsa20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=en#line-28) · [LMX adapter: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1a9a5444b7022c9a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7190)

  **Call shape [`crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7190):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_constbytes()
  ```

  **C implementation:** [core_hsalsa20.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=en#line-19)

  Source: [crypto_core_hsalsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_82855fe6662d504e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195)

  **Call shape [`crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_inputbytes()
  ```

  **C implementation:** [core_hsalsa20.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=en#line-9)

  Source: [crypto_core_hsalsa20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e4f35127a90479e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200)

  **Call shape [`crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_keybytes()
  ```

  **C implementation:** [core_hsalsa20.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=en#line-14)

  Source: [crypto_core_hsalsa20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6192808ca2fd20fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205)

  **Call shape [`crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_outputbytes()
  ```

  **C implementation:** [core_hsalsa20.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=en#line-4)

  Source: [crypto_core_hsalsa20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7ae86fccd823f1a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4247)

  **Call shape [`crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4247):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20(input_out input_in input_k input_c)
  ```

  **C implementation:** [core_salsa_ref.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-98)

  Source: [crypto_core_salsa20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=en#line-28) · [LMX adapter: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_18a9331a30457c7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L4256)

  LCOV_EXCL_START

  **Call shape [`crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L4256):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012(input_out input_in input_k input_c)
  ```

  **C implementation:** [core_salsa_ref.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-132)

  Source: [core_salsa_ref.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-130) · [crypto_core_salsa2012.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=en#line-28) · [LMX adapter: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d136b21fcc90c73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7235)

  **Call shape [`crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7235):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_constbytes()
  ```

  **C implementation:** [core_salsa_ref.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-158)

  Source: [crypto_core_salsa2012.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cb8cb04330182cfd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7240)

  **Call shape [`crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7240):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_inputbytes()
  ```

  **C implementation:** [core_salsa_ref.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-146)

  Source: [crypto_core_salsa2012.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5090b3a6f7afc523).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7245)

  **Call shape [`crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7245):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_keybytes()
  ```

  **C implementation:** [core_salsa_ref.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-152)

  Source: [crypto_core_salsa2012.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_321ccd37d9081077).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7250)

  **Call shape [`crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7250):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_outputbytes()
  ```

  **C implementation:** [core_salsa_ref.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-140)

  Source: [crypto_core_salsa2012.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c1ea835dfeb86a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L4264)

  **Call shape [`crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L4264):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208(input_out input_in input_k input_c)
  ```

  **C implementation:** [core_salsa_ref.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-164)

  Source: [crypto_core_salsa208.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=en#line-32) · [LMX adapter: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0adbd05d22354684).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7255)

  **Call shape [`crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7255):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_constbytes()
  ```

  **C implementation:** [core_salsa_ref.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-190)

  Source: [crypto_core_salsa208.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=en#line-28) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_857ea85f2da72f06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260)

  **Call shape [`crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_inputbytes()
  ```

  **C implementation:** [core_salsa_ref.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-178)

  Source: [crypto_core_salsa208.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_67710e5f31e5a5ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7265)

  **Call shape [`crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7265):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_keybytes()
  ```

  **C implementation:** [core_salsa_ref.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-184)

  Source: [crypto_core_salsa208.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=en#line-23) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6247f1886a2a8bc9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7270)

  **Call shape [`crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7270):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_outputbytes()
  ```

  **C implementation:** [core_salsa_ref.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-172)

  Source: [crypto_core_salsa208.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e38b61f242bf06d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275)

  **Call shape [`crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_constbytes()
  ```

  **C implementation:** [core_salsa_ref.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-124)

  Source: [crypto_core_salsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0a3c0be5972a7087).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7280)

  **Call shape [`crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7280):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_inputbytes()
  ```

  **C implementation:** [core_salsa_ref.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-112)

  Source: [crypto_core_salsa20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4675867fa2bc66b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7285)

  **Call shape [`crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7285):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_keybytes()
  ```

  **C implementation:** [core_salsa_ref.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-118)

  Source: [crypto_core_salsa20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b9f86283934f5dd5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290)

  **Call shape [`crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_outputbytes()
  ```

  **C implementation:** [core_salsa_ref.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=en#line-106)

  Source: [crypto_core_salsa20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fd66b557a475f73f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6034)

  **Call shape [`crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6034):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20(input_c input_clen input_n input_k)
  ```

  **C implementation:** [stream_salsa20.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-53)

  Source: [crypto_stream_salsa20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=en#line-36) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993) · [stream_salsa20.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6c2e3e83075b992a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L6045)

  version 20140420 D. J. Bernstein Public domain.

  **Call shape [`crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L6045):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012(input_c input_clen input_n input_k)
  ```

  **C implementation:** [stream_salsa2012_ref.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=en#line-14)

  Source: [stream_salsa2012_ref.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=en#line-1) · [crypto_stream_salsa2012.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=en#line-35) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_72b7f4ea5564347c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8280)

  **Call shape [`crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8280):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_keybytes()
  ```

  **C implementation:** [stream_salsa2012.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=en#line-5)

  Source: [crypto_stream_salsa2012.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=en#line-24) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e9ce3af841caef74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9013)

  **Call shape [`crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9013):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_keygen(input_k)
  ```

  **C implementation:** [stream_salsa2012.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=en#line-23)

  Source: [crypto_stream_salsa2012.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=en#line-46) · [LMX adapter: crypto.lm2:9008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-9008) · [stream_salsa2012.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=en#line-22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b261ded5f138e606).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8285)

  **Call shape [`crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8285):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_messagebytes_max()
  ```

  **C implementation:** [stream_salsa2012.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=en#line-17)

  Source: [crypto_stream_salsa2012.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=en#line-32) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8e12a0172e22f536).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8290)

  **Call shape [`crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8290):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_noncebytes()
  ```

  **C implementation:** [stream_salsa2012.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=en#line-11)

  Source: [crypto_stream_salsa2012.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=en#line-28) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_eecabb60d1829637).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4759)

  **Call shape [`crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4759):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [stream_salsa2012_ref.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=en#line-59)

  Source: [crypto_stream_salsa2012.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=en#line-40) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [stream_salsa2012_ref.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=en#line-59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b157686558d233bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L6056)

  LCOV_EXCL_START

  **Call shape [`crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L6056):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208(input_c input_clen input_n input_k)
  ```

  **C implementation:** [stream_salsa208_ref.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=en#line-16)

  Source: [stream_salsa208_ref.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=en#line-13) · [crypto_stream_salsa208.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=en#line-38) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7906d9610e000348).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8296)

  LCOV_EXCL_START

  **Call shape [`crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8296):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_keybytes()
  ```

  <a id="worked-capi_47edd2f31d67d4c3"></a>
  **LMX example · `crypto_stream_salsa208_keybytes`**

  How much space does a hexadecimal display of `crypto_stream_salsa208_keybytes()` bytes take?

  ```lm2
  size_t:
      bytes := crypto\libsodium\crypto_stream_salsa208_keybytes()
      hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [stream_salsa208.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=en#line-7)

  Source: [stream_salsa208.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=en#line-4) · [crypto_stream_salsa208.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=en#line-24) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_47edd2f31d67d4c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9023)

  **Call shape [`crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9023):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_keygen(input_k)
  ```

  **C implementation:** [stream_salsa208.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=en#line-25)

  Source: [crypto_stream_salsa208.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=en#line-49) · [LMX adapter: crypto.lm2:9018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-9018) · [stream_salsa208.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4df8cba490295d0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8301)

  **Call shape [`crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8301):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_messagebytes_max()
  ```

  **C implementation:** [stream_salsa208.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=en#line-19)

  Source: [crypto_stream_salsa208.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a155bdcc4d6a7146).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8306)

  **Call shape [`crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8306):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_noncebytes()
  ```

  **C implementation:** [stream_salsa208.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=en#line-13)

  Source: [crypto_stream_salsa208.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_92d2beb187843869).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4770)

  **Call shape [`crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4770):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [stream_salsa208_ref.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=en#line-61)

  Source: [crypto_stream_salsa208.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=en#line-43) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [stream_salsa208_ref.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_99a03131d0fc3b0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8311)

  **Call shape [`crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8311):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_keybytes()
  ```

  **C implementation:** [stream_salsa20.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-35)

  Source: [crypto_stream_salsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_61814b008aef9b96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9033)

  **Call shape [`crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9033):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_keygen(input_k)
  ```

  **C implementation:** [stream_salsa20.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-77)

  Source: [crypto_stream_salsa20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=en#line-54) · [LMX adapter: crypto.lm2:9028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-9028) · [stream_salsa20.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fb35c69ad7695ce3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8316)

  **Call shape [`crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8316):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_messagebytes_max()
  ```

  **C implementation:** [stream_salsa20.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-47)

  Source: [crypto_stream_salsa20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_98d478dfe647e7f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8321)

  **Call shape [`crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8321):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_noncebytes()
  ```

  **C implementation:** [stream_salsa20.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-41)

  Source: [crypto_stream_salsa20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4bc12eb32e1860a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4781)

  **Call shape [`crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4781):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [stream_salsa20.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-69)

  Source: [crypto_stream_salsa20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=en#line-41) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [stream_salsa20.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a258c60c035ea761).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4990)

  **Call shape [`crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4990):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **C implementation:** [stream_salsa20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-60)

  Source: [crypto_stream_salsa20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=en#line-47) · [LMX adapter: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4961) · [stream_salsa20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aaf1bc3caad986ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6076)

  **Call shape [`crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6076):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20(input_c input_clen input_n input_k)
  ```

  **C implementation:** [stream_xsalsa20.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-8)

  Source: [crypto_stream_xsalsa20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=en#line-36) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993) · [stream_xsalsa20.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f66d96d5d562ffe9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341)

  **Call shape [`crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_keybytes()
  ```

  **C implementation:** [stream_xsalsa20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-45)

  Source: [crypto_stream_xsalsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e7e30a3b856fe0ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9053)

  **Call shape [`crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9053):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_keygen(input_k)
  ```

  **C implementation:** [stream_xsalsa20.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-63)

  Source: [crypto_stream_xsalsa20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=en#line-54) · [LMX adapter: crypto.lm2:9048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-9048) · [stream_xsalsa20.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_847fef1b6787e704).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8346)

  **Call shape [`crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8346):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_messagebytes_max()
  ```

  **C implementation:** [stream_xsalsa20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-57)

  Source: [crypto_stream_xsalsa20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e2c8a55e1e4e2557).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351)

  **Call shape [`crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_noncebytes()
  ```

  **C implementation:** [stream_xsalsa20.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-51)

  Source: [crypto_stream_xsalsa20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d9a5557eb144c791).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4812)

  **Call shape [`crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4812):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [stream_xsalsa20.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-37)

  Source: [crypto_stream_xsalsa20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=en#line-41) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [stream_xsalsa20.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4a347cd530edef59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5014)

  **Call shape [`crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5014):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **C implementation:** [stream_xsalsa20.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-22)

  Source: [crypto_stream_xsalsa20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=en#line-47) · [LMX adapter: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4961) · [stream_xsalsa20.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=en#line-22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0dbc69dc8e510604).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### IP-address encryption

This family transforms addresses with a selected key; variants differ in input format and additional parameters.

| Arguments | Purpose and use |
| --- | --- |
| `in`, `out` | In contains a binary IP address or ciphertext; out receives the transformed representation. Encrypt/decrypt selects the direction. |
| `k`, `t` | K is the selected IPcrypt variant’s key; ND/NDX encrypt also takes a tweak t. Corresponding size functions define key/input/output/tweak sizes. |

- [`crypto\crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7420)

  **Call shape [`crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7420):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_bytes()
  ```

  <a id="worked-capi_b591a47b11475341"></a>
  **LMX example · `crypto_ipcrypt_bytes`**

  How much space does a hexadecimal display of `crypto_ipcrypt_bytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_ipcrypt_bytes(), hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [crypto_ipcrypt.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-24)

  Source: [crypto_ipcrypt.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b591a47b11475341).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6221)

  **Call shape [`crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6221):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_decrypt(input_out input_in input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-128)

  Source: [crypto_ipcrypt.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-85) · [LMX adapter: crypto.lm2:6213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_180b17e032fbbb4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6229)

  **Call shape [`crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6229):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_encrypt(input_out input_in input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-120)

  Source: [crypto_ipcrypt.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-79) · [LMX adapter: crypto.lm2:6213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7725907f9c1986f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7425)

  **Call shape [`crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7425):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_keybytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-30)

  Source: [crypto_ipcrypt.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b3397bcf2995b478).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8858)

  **Call shape [`crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8858):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_keygen(input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-96)

  Source: [crypto_ipcrypt.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-64) · [LMX adapter: crypto.lm2:8854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9dbeffaef6d6af8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6273)

  **Call shape [`crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6273):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_decrypt(input_out input_in input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-145)

  Source: [crypto_ipcrypt.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-98) · [LMX adapter: crypto.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_908093c40f7c9ee1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6289)

  **Call shape [`crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6289):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_encrypt(input_out input_in input_t input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-136)

  Source: [crypto_ipcrypt.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-91) · [LMX adapter: crypto.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_79ae2369ce33cd86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7430)

  **Call shape [`crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7430):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_inputbytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-48)

  Source: [crypto_ipcrypt.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7b6cf59d14627927).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7435)

  **Call shape [`crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7435):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_keybytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-36)

  Source: [crypto_ipcrypt.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48090b2117914d19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8876)

  **Call shape [`crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8876):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_keygen(input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-102)

  Source: [crypto_ipcrypt.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-67) · [LMX adapter: crypto.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8872)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8cbc26f3cf5851d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7440)

  **Call shape [`crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7440):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_outputbytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-54)

  Source: [crypto_ipcrypt.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-37) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d306f5ff7a064a4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7445)

  **Call shape [`crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7445):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_tweakbytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-42)

  Source: [crypto_ipcrypt.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1056380849142d95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6243)

  **Call shape [`crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6243):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_decrypt(input_out input_in input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-162)

  Source: [crypto_ipcrypt.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-111) · [LMX adapter: crypto.lm2:6234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c078d34cbb36e4b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6259)

  **Call shape [`crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6259):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_encrypt(input_out input_in input_t input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-153)

  Source: [crypto_ipcrypt.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-104) · [LMX adapter: crypto.lm2:6248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5848ac0a9e01802c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7450)

  **Call shape [`crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7450):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_inputbytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-72)

  Source: [crypto_ipcrypt.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-49) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_531e3c5e9099bd8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7455)

  **Call shape [`crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7455):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_keybytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-60)

  Source: [crypto_ipcrypt.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-41) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a306db5f91d4c64b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8867)

  **Call shape [`crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8867):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_keygen(input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-108)

  Source: [crypto_ipcrypt.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-71) · [LMX adapter: crypto.lm2:8863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8863)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7816aec9fbf3eee4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7460)

  **Call shape [`crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7460):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_outputbytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-78)

  Source: [crypto_ipcrypt.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-53) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a77f84785069214a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7465)

  **Call shape [`crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7465):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_tweakbytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-66)

  Source: [crypto_ipcrypt.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-45) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_eff7ca2132b0c1fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7470)

  **Call shape [`crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7470):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_bytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-90)

  Source: [crypto_ipcrypt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-61) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ffb179dc66f4a731).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6303)

  **Call shape [`crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6303):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_decrypt(input_out input_in input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-178)

  Source: [crypto_ipcrypt.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-123) · [LMX adapter: crypto.lm2:6294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2858feb66334b31d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6312)

  **Call shape [`crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6312):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_encrypt(input_out input_in input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-170)

  Source: [crypto_ipcrypt.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-117) · [LMX adapter: crypto.lm2:6294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_836944de67556f55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7475)

  **Call shape [`crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7475):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_keybytes()
  ```

  **C implementation:** [crypto_ipcrypt.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-84)

  Source: [crypto_ipcrypt.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-57) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b78a2e4bbc6334bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8885)

  **Call shape [`crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8885):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_keygen(input_k)
  ```

  **C implementation:** [crypto_ipcrypt.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=en#line-114)

  Source: [crypto_ipcrypt.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=en#line-75) · [LMX adapter: crypto.lm2:8881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8881)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e8b665ff16308ba6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Keystream generation

Functions produce a byte stream or combine it with a message using XOR.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `n` | Key and nonce of the selected libsodium stream primitive; keybytes and noncebytes return their sizes. |
| `c`, `clen`, `m`, `mlen` | Crypto_stream writes clen keystream bytes to c; crypto_stream_xor reads m and writes mlen transformed bytes to c. |

- [`crypto\crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L6003)

  **Call shape [`crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L6003):**

  ```lm2
  crypto\libsodium\crypto_stream(input_c input_clen input_n input_k)
  ```

  **C implementation:** [crypto_stream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-30)

  Source: [crypto_stream.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=en#line-41) · [LMX adapter: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5993) · [crypto_stream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e96bfbf04d6e3d84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8265)

  **Call shape [`crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8265):**

  ```lm2
  crypto\libsodium\crypto_stream_keybytes()
  ```

  <a id="worked-capi_f293857cdcc5cce1"></a>
  **LMX example · `crypto_stream_keybytes`**

  How much space does a hexadecimal display of `crypto_stream_keybytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_stream_keybytes(), hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [crypto_stream.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-6)

  Source: [crypto_stream.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=en#line-26) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f293857cdcc5cce1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8983)

  **Call shape [`crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8983):**

  ```lm2
  crypto\libsodium\crypto_stream_keygen(input_k)
  ```

  **C implementation:** [crypto_stream.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-46)

  Source: [crypto_stream.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=en#line-52) · [LMX adapter: crypto.lm2:8978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8978) · [crypto_stream.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56570987913717a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8270)

  **Call shape [`crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8270):**

  ```lm2
  crypto\libsodium\crypto_stream_messagebytes_max()
  ```

  **C implementation:** [crypto_stream.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-18)

  Source: [crypto_stream.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d05b46461c71c201).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8275)

  **Call shape [`crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8275):**

  ```lm2
  crypto\libsodium\crypto_stream_noncebytes()
  ```

  **C implementation:** [crypto_stream.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-12)

  Source: [crypto_stream.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_03fe4c3df302fa53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6748)

  **Call shape [`crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6748):**

  ```lm2
  crypto\libsodium\crypto_stream_primitive()
  ```

  **C implementation:** [crypto_stream.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-24)

  Source: [crypto_stream.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=en#line-38) · [LMX adapter: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_758f32917bb28931).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4801)

  **Call shape [`crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4801):**

  ```lm2
  crypto\libsodium\crypto_stream_xor(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_stream.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-38)

  Source: [crypto_stream.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=en#line-46) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [crypto_stream.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a6d2bf04cf9b6cf2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### AES and block-cipher modes

The mode defines block processing, the IV and state between message chunks.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `keybits` | The AES context is prepared with a key: keybits is 128, 192 or 256 bits. For XTS, keybits is 256 or 512: two AES keys. |
| `mode`, `input`, `output`, `length` | Mode selects encrypt/decrypt. ECB reads and writes 16 bytes; CBC takes a length divisible by 16. Stream modes specify byte length. |
| `iv`, `iv_off` | IV contains 16 bytes; modes with iv_off retain its 0…15 position and updated IV between message chunks. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR uses two 16-byte working buffers and an offset from 0 to 15. Start the first call with nc_off = 0; retain all three values for continuation. |
| `data_unit` | XTS takes a 16-byte data-unit number and processes length from 16 to 2²⁴ bytes. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15056)

  This function performs an AES-CBC encryption or decryption operation on full blocks.

  **Result:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH
  on failure.

  **Call shape [`mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15056):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It performs the operation defined in the `mode`
  parameter (encrypt/decrypt), on the input data buffer defined in
  the `input` parameter.

  It can be called as many times as needed, until all the input
  data is processed. mbedtls_aes_init(), and either
  mbedtls_aes_setkey_enc() or mbedtls_aes_setkey_dec() must be called
  before the first call to this API with the same context.

  AES-CBC buffer encryption/decryption

  note: This function operates on full blocks, that is, the input size
  must be a multiple of the AES block size of `16` Bytes.

  note: Upon exit, the content of the IV is updated so that you can
  call the same function again on the next
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If you need to retain the contents of the IV, you should
  either save it manually or use the cipher module instead.

  </details>

  **C implementation:** [aes.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1072)

  Source: [aes.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1069) · [aes.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-253) · [LMX adapter: crypto.lm2:15035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15035)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_82f7693205ec1a29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15030)

  This function performs an AES-CFB128 encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15030):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It performs the operation defined in the `mode`
  parameter (encrypt or decrypt), on the input data buffer
  defined in the `input` parameter.

  For CFB, you must set up the context with mbedtls_aes_setkey_enc(),
  regardless of whether you are performing an encryption or decryption
  operation, that is, regardless of the `mode` parameter. This is
  because CFB mode uses the same key schedule for encryption and
  decryption.

  AES-CFB128 buffer encryption/decryption

  note: Upon exit, the content of the IV is updated so that you can
  call the same function again on the next
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If you need to retain the contents of the
  IV, you must either save it manually or use the cipher
  module instead.

  </details>

  **C implementation:** [aes.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1292)

  Source: [aes.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1289) · [aes.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-349) · [LMX adapter: crypto.lm2:15008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15008)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2cea451c30b00df4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L15071)

  This function performs an AES-CFB8 encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L15071):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cfb8(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It performs the operation defined in the `mode`
  parameter (encrypt/decrypt), on the input data buffer defined
  in the `input` parameter.

  Due to the nature of CFB, you must use the same key schedule for
  both encryption and decryption operations. Therefore, you must
  use the context initialized with mbedtls_aes_setkey_enc() for
  both #MBEDTLS_AES_ENCRYPT and #MBEDTLS_AES_DECRYPT.

  AES-CFB8 buffer encryption/decryption

  note: Upon exit, the content of the IV is updated so that you can
  call the same function again on the next
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If you need to retain the contents of the
  IV, you should either save it manually or use the cipher
  module instead.

  </details>

  **C implementation:** [aes.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1354)

  Source: [aes.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1351) · [aes.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-397) · [LMX adapter: crypto.lm2:15035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15035)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e769ee4d89ffbb02).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15099)

  This function performs an AES-CTR encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15099):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Due to the nature of CTR, you must use the same key schedule
  for both encryption and decryption operations. Therefore, you
  must use the context initialized with mbedtls_aes_setkey_enc()
  for both #MBEDTLS_AES_ENCRYPT and #MBEDTLS_AES_DECRYPT.

  AES-CTR buffer encryption/decryption

  warning: You must never reuse a nonce value with the same key. Doing so
  would void the encryption for the two messages encrypted with
  the same nonce and key.

  There are two common strategies for managing nonces with CTR:

  1. You can handle everything as a single message processed over
  successive calls to this function. In that case, you want to
  set `nonce_counter` and `nc_off` to 0 for the first call, and
  then preserve the values of `nonce_counter`, `nc_off` and \p
  stream_block across calls to this function as they will be
  updated by this function.

  With this strategy, you must not encrypt more than 2**128
  blocks of data with the same key.

  2. You can encrypt separate messages by dividing the \p
  nonce_counter buffer in two areas: the first one used for a
  per-message nonce, handled by yourself, and the second one
  updated by this function internally.

  For example, you might reserve the first 12 bytes for the
  per-message nonce, and the last 4 bytes for internal use. In that
  case, before calling this function on a new message you need to
  set the first 12 bytes of `nonce_counter` to your chosen nonce
  value, the last 4 to 0, and `nc_off` to 0 (which will cause \p
  stream_block to be ignored). That way, you can encrypt at most
  2**96 messages of up to 2**32 blocks each with the same key.

  The per-message nonce (or information sufficient to reconstruct
  it) needs to be communicated with the ciphertext and must be unique.
  The recommended way to ensure uniqueness is to use a message
  counter. An alternative is to generate random nonces, but this
  limits the number of messages that can be securely encrypted:
  for example, with 96-bit random nonces, you should not encrypt
  more than 2**32 messages with the same key.

  Note that for both strategies, sizes are measured in blocks and
  that an AES block is 16 bytes.

  warning: Upon return, `stream_block` contains sensitive data. Its
  content must not be written to insecure storage and should be
  securely discarded as soon as it's no longer needed.

  </details>

  **C implementation:** [aes.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1437)

  Source: [aes.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1434) · [aes.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-499) · [LMX adapter: crypto.lm2:15076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_461e675f1a073c66).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15003)

  This function performs an AES single-block encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15003):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ecb(input_ctx input_mode input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It performs the operation defined in the `mode` parameter
  (encrypt or decrypt), on the input data buffer defined in
  the `input` parameter.

  mbedtls_aes_init(), and either mbedtls_aes_setkey_enc() or
  mbedtls_aes_setkey_dec() must be called before the first
  call to this API with the same context.

  AES-ECB block encryption/decryption

  </details>

  **C implementation:** [aes.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1024)

  Source: [aes.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1021) · [aes.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-223) · [LMX adapter: crypto.lm2:14987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14987)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cafd740030aaebb8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L15124)

  This function performs an AES-OFB (Output Feedback Mode) encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L15124):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ofb(input_ctx input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For OFB, you must set up the context with
  mbedtls_aes_setkey_enc(), regardless of whether you are
  performing an encryption or decryption operation. This is
  because OFB mode uses the same key schedule for encryption and
  decryption.

  The OFB operation is identical for encryption or decryption,
  therefore no operation mode needs to be specified.

  AES-OFB (Output Feedback Mode) buffer encryption/decryption

  note: Upon exit, the content of iv, the Initialisation Vector, is
  updated so that you can call the same function again on the next
  block(s) of data and get the same result as if it was encrypted
  in one call. This allows a "streaming" usage, by initialising
  iv_off to 0 before the first call, and preserving its value
  between calls.

  For non-streaming use, the iv should be initialised on each call
  to a unique value, and iv_off set to 0 on each call.

  If you need to retain the contents of the initialisation vector,
  you must either save it manually or use the cipher module
  instead.

  warning: For the OFB mode, the initialisation vector must be unique
  every encryption operation. Reuse of an initialisation vector
  will compromise security.

  </details>

  **C implementation:** [aes.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1398)

  Source: [aes.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1395) · [aes.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-443) · [LMX adapter: crypto.lm2:15104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_271050a513a0e30f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L15182)

  This function performs an AES-XTS encryption or decryption operation for an entire XTS data unit.

  **Result:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH if `length` is
  smaller than an AES block in size (16 Bytes) or if \p
  length is larger than 2^20 blocks (16 MiB).

  **Call shape [`mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L15182):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_xts(input_ctx input_mode input_length input_data_unit input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  AES-XTS encrypts or decrypts blocks based on their location as
  defined by a data unit number. The data unit number must be
  provided by `data_unit.`

  NIST SP 800-38E limits the maximum size of a data unit to 2^20
  AES blocks. If the data unit is larger than this, this function
  returns #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH.

  AES-XTS buffer encryption/decryption

  Use of MBEDTLS_OPTIMIZE_FOR_PERFORMANCE here and for mbedtls_gf128mul_x_ble()
  is a 3x performance improvement for gcc -Os, if we have hardware AES support.

  </details>

  **C implementation:** [aes.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1189)

  Source: [aes.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1180) · [aes.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-304) · [LMX adapter: crypto.lm2:15158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc5f330f87ccbc3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L23504)

  This function releases and clears the specified AES context.

  **Call shape [`mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L23504):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_free(input_ctx)
  ```

  **C implementation:** [aes.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-497)

  Source: [aes.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-109) · [LMX adapter: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23498) · [aes.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-116) · [LMX adapter: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bea167a923487409).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L23510)

  This function initializes the specified AES context.

  **Call shape [`mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L23510):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It must be the first API called before using
  the context.

  </details>

  **C implementation:** [aes.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-492)

  Source: [aes.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-99) · [LMX adapter: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23498) · [aes.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-107) · [LMX adapter: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd78d54a4f68c9a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10463)

  Checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10463):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_self_test(input_verbose)
  ```

  <a id="worked-capi_6355911b98313bfc"></a>
  **LMX example · `mbedtls_aes_self_test`**

  Run the AES self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_aes_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  <details>
  <summary>Details from the library documentation</summary>

  Checkup routine

  </details>

  **C implementation:** [aes.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1817)

  Source: [aes.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-1814) · [aes.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-616) · [LMX adapter: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6355911b98313bfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L14972)

  This function sets the decryption key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Call shape [`mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L14972):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  AES key schedule (decryption)

  </details>

  **C implementation:** [aes.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-687)

  Source: [aes.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-683) · [aes.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-159) · [LMX adapter: crypto.lm2:14960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14960)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16c43cf0c1d82088).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14982)

  This function sets the encryption key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Call shape [`mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14982):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  AES key schedule (encryption)

  </details>

  **C implementation:** [aes.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-576)

  Source: [aes.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-572) · [aes.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-139) · [LMX adapter: crypto.lm2:14960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14960)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_98dcfbc9bcd87a88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L23521)

  This function releases and clears the specified AES XTS context.

  **Call shape [`mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L23521):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_free(input_ctx)
  ```

  **C implementation:** [aes.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-513)

  Source: [aes.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-129) · [LMX adapter: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23515) · [aes.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-136) · [LMX adapter: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4f991aaaa405d50f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L23527)

  This function initializes the specified AES XTS context.

  **Call shape [`mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L23527):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It must be the first API called before using
  the context.

  </details>

  **C implementation:** [aes.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-507)

  Source: [aes.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-119) · [LMX adapter: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23515) · [aes.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-127) · [LMX adapter: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93bd3240f9f178a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15142)

  This function prepares an XTS context for decryption and sets the decryption key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Call shape [`mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15142):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_setkey_dec(input_ctx input_key input_keybits)
  ```

  **C implementation:** [aes.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-806)

  Source: [aes.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-201) · [LMX adapter: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15129) · [aes.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-218) · [LMX adapter: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91b5a9f93a16c56f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15153)

  This function prepares an XTS context for encryption and sets the encryption key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH on failure.

  **Call shape [`mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15153):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_setkey_enc(input_ctx input_key input_keybits)
  ```

  **C implementation:** [aes.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-782)

  Source: [aes.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-180) · [LMX adapter: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15129) · [aes.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-197) · [LMX adapter: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_63b4be51f715be50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14945)

  Internal AES block decryption function. This is only exposed to allow overriding it using see MBEDTLS_AES_DECRYPT_ALT.

  **Result:** `0` on success.

  **Call shape [`mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14945):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_aes_decrypt(input_ctx input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  AES-ECB block decryption

  </details>

  **C implementation:** [aes.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-945)

  Source: [aes.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-941) · [aes.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-598) · [LMX adapter: crypto.lm2:14933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14933)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_439eb0c478ea8d86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14955)

  Internal AES block encryption function. This is only exposed to allow overriding it using MBEDTLS_AES_ENCRYPT_ALT.

  **Result:** `0` on success.

  **Call shape [`mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14955):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_aes_encrypt(input_ctx input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  AES-ECB block encryption

  </details>

  **C implementation:** [aes.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-883)

  Source: [aes.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=en#line-879) · [aes.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=en#line-581) · [LMX adapter: crypto.lm2:14933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14933)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2230c161b42b3d79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L6600)

  **Call shape [`sodium_runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L6600):**

  ```lm2
  crypto\libsodium\runtime_has_aesni()
  ```

  **C implementation:** [runtime.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-391)

  Source: [runtime.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-42) · [LMX adapter: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6595)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d3989f537c8a1c9a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### ARIA

The context retains an ARIA key; the mode chooses how blocks and an IV are processed.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `keybits` | The ARIA context is prepared with a key: keybits is 128, 192 or 256 bits.  |
| `mode`, `input`, `output`, `length` | Mode selects encrypt/decrypt. ECB reads and writes 16 bytes; CBC takes a length divisible by 16. Stream modes specify byte length. |
| `iv`, `iv_off` | IV contains 16 bytes; modes with iv_off retain its 0…15 position and updated IV between message chunks. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR uses two 16-byte working buffers and an offset from 0 to 15. Start the first call with nc_off = 0; retain all three values for continuation. |
| `info` | Cipher descriptor queried for variable IV-size or key-size support. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15282)

  This function performs an ARIA-CBC encryption or decryption operation on full blocks.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15282):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It performs the operation defined in the `mode`
  parameter (encrypt/decrypt), on the input data buffer defined in
  the `input` parameter.

  It can be called as many times as needed, until all the input
  data is processed. mbedtls_aria_init(), and either
  mbedtls_aria_setkey_enc() or mbedtls_aria_setkey_dec() must be called
  before the first call to this API with the same context.

  ARIA-CBC buffer encryption/decryption

  note: This function operates on aligned blocks, that is, the input size
  must be a multiple of the ARIA block size of 16 Bytes.

  note: Upon exit, the content of the IV is updated so that you can
  call the same function again on the next
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If you need to retain the contents of the IV, you should
  either save it manually or use the cipher module instead.

  </details>

  **C implementation:** [aria.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-512)

  Source: [aria.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-509) · [aria.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-147) · [LMX adapter: crypto.lm2:15260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6b01b7bf9726a40e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15255)

  This function performs an ARIA-CFB128 encryption or decryption operation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15255):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It performs the operation defined in the `mode`
  parameter (encrypt or decrypt), on the input data buffer
  defined in the `input` parameter.

  For CFB, you must set up the context with mbedtls_aria_setkey_enc(),
  regardless of whether you are performing an encryption or decryption
  operation, that is, regardless of the `mode` parameter. This is
  because CFB mode uses the same key schedule for encryption and
  decryption.

  ARIA-CFB128 buffer encryption/decryption

  note: Upon exit, the content of the IV is updated so that you can
  call the same function again on the next
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If you need to retain the contents of the
  IV, you must either save it manually or use the cipher
  module instead.

  </details>

  **C implementation:** [aria.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-563)

  Source: [aria.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-560) · [aria.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-197) · [LMX adapter: crypto.lm2:15231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15231)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9e5688e2f9083a9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15311)

  This function performs an ARIA-CTR encryption or decryption operation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15311):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Due to the nature of CTR, you must use the same key schedule
  for both encryption and decryption operations. Therefore, you
  must use the context initialized with mbedtls_aria_setkey_enc()
  for both #MBEDTLS_ARIA_ENCRYPT and #MBEDTLS_ARIA_DECRYPT.

  ARIA-CTR buffer encryption/decryption

  warning: You must never reuse a nonce value with the same key. Doing so
  would void the encryption for the two messages encrypted with
  the same nonce and key.

  There are two common strategies for managing nonces with CTR:

  1. You can handle everything as a single message processed over
  successive calls to this function. In that case, you want to
  set `nonce_counter` and `nc_off` to 0 for the first call, and
  then preserve the values of `nonce_counter`, `nc_off` and \p
  stream_block across calls to this function as they will be
  updated by this function.

  With this strategy, you must not encrypt more than 2**128
  blocks of data with the same key.

  2. You can encrypt separate messages by dividing the \p
  nonce_counter buffer in two areas: the first one used for a
  per-message nonce, handled by yourself, and the second one
  updated by this function internally.

  For example, you might reserve the first 12 bytes for the
  per-message nonce, and the last 4 bytes for internal use. In that
  case, before calling this function on a new message you need to
  set the first 12 bytes of `nonce_counter` to your chosen nonce
  value, the last 4 to 0, and `nc_off` to 0 (which will cause \p
  stream_block to be ignored). That way, you can encrypt at most
  2**96 messages of up to 2**32 blocks each with the same key.

  The per-message nonce (or information sufficient to reconstruct
  it) needs to be communicated with the ciphertext and must be unique.
  The recommended way to ensure uniqueness is to use a message
  counter. An alternative is to generate random nonces, but this
  limits the number of messages that can be securely encrypted:
  for example, with 96-bit random nonces, you should not encrypt
  more than 2**32 messages with the same key.

  Note that for both strategies, sizes are measured in blocks and
  that an ARIA block is 16 bytes.

  warning: Upon return, `stream_block` contains sensitive data. Its
  content must not be written to insecure storage and should be
  securely discarded as soon as it's no longer needed.

  </details>

  **C implementation:** [aria.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-620)

  Source: [aria.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-617) · [aria.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-248) · [LMX adapter: crypto.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3eb4d3122a8ba7ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15226)

  This function performs an ARIA single-block encryption or decryption operation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15226):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It performs encryption or decryption (depending on whether
  the key was set for encryption on decryption) on the input
  data buffer defined in the `input` parameter.

  mbedtls_aria_init(), and either mbedtls_aria_setkey_enc() or
  mbedtls_aria_setkey_dec() must be called before the first
  call to this API with the same context.

  Encrypt a block

  </details>

  **C implementation:** [aria.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-441)

  Source: [aria.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-438) · [aria.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-122) · [LMX adapter: crypto.lm2:15214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15214)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b712ef48deda7271).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L23538)

  This function releases and clears the specified ARIA context.

  **Call shape [`mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L23538):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Clear context

  </details>

  **C implementation:** [aria.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-499)

  Source: [aria.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-498) · [aria.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-73) · [LMX adapter: crypto.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23532)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bbd42e6898ed0924).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L23544)

  This function initializes the specified ARIA context.

  **Call shape [`mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L23544):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It must be the first API called before using
  the context.

  Initialize context

  </details>

  **C implementation:** [aria.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-493)

  Source: [aria.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-492) · [aria.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-63) · [LMX adapter: crypto.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23532)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8c0ec49dcc516ce2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10270)

  Checkup routine.

  **Result:** `0` on success, or `1` on failure.

  **Call shape [`mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10270):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_self_test(input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checkup routine

  </details>

  **C implementation:** [aria.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-811)

  Source: [aria.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-808) · [aria.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-331) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_427c6c5c832e5d24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15199)

  This function sets the decryption key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15199):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set decryption key

  </details>

  **C implementation:** [aria.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-409)

  Source: [aria.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-405) · [aria.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-102) · [LMX adapter: crypto.lm2:15187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f8ee665a1475546d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15209)

  This function sets the encryption key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15209):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set encryption key

  </details>

  **C implementation:** [aria.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-347)

  Source: [aria.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=en#line-344) · [aria.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=en#line-82) · [LMX adapter: crypto.lm2:15187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_af1c36bc1c3748bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22966)

  This function returns a non-zero value if the IV size for the given cipher is variable.

  **Result:** Non-zero if the IV size is variable, `0` otherwise.
  `0` if the given pointer is `NULL.`

  **Call shape [`mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22966):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_has_variable_iv_size(input_info)
  ```

  <a id="worked-capi_e628d2c2d29ecf36"></a>
  **LMX example · `mbedtls_cipher_info_has_variable_iv_size`**

  Compare the result of `mbedtls_cipher_info_has_variable_iv_size` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_cipher_info_has_variable_iv_size(info)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [cipher.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-583) · [LMX adapter: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22959)

  Source: [cipher.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-574) · [LMX adapter: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22959) · [cipher.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-583) · [LMX adapter: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e628d2c2d29ecf36).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22973)

  This function returns a non-zero value if the key length for the given cipher is variable.

  **Result:** Non-zero if the key length is variable, `0` otherwise.
  `0` if the given pointer is `NULL.`

  **Call shape [`mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22973):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_has_variable_key_bitlen(input_info)
  ```

  **Implementation in header:** [cipher.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-564) · [LMX adapter: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22959)

  Source: [cipher.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-555) · [LMX adapter: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22959) · [cipher.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-564) · [LMX adapter: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c23322176225eb9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Camellia

After key setup, the selected mode processes message blocks.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `keybits` | The Camellia context is prepared with a key: keybits is 128, 192 or 256 bits.  |
| `mode`, `input`, `output`, `length` | Mode selects encrypt/decrypt. ECB reads and writes 16 bytes; CBC takes a length divisible by 16. Stream modes specify byte length. |
| `iv`, `iv_off` | IV contains 16 bytes; modes with iv_off retain its 0…15 position and updated IV between message chunks. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR uses two 16-byte working buffers and an offset from 0 to 15. Start the first call with nc_off = 0; retain all three values for continuation. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15491)

  Perform a CAMELLIA-CBC buffer encryption/decryption operation.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15491):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Camellia-CBC buffer encryption/decryption

  note: Upon exit, the content of the IV is updated so that you can
  call the function same function again on the following
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If on the other hand you need to retain the contents of the
  IV, you should either save it manually or use the cipher
  module instead.

  </details>

  **C implementation:** [camellia.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-519)

  Source: [camellia.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-516) · [camellia.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-123) · [LMX adapter: crypto.lm2:15471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c299aef477e9f6dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15466)

  Perform a CAMELLIA-CFB128 buffer encryption/decryption operation.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15466):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Camellia-CFB128 buffer encryption/decryption

  note: Due to the nature of CFB mode, you should use the same
  key for both encryption and decryption. In particular, calls
  to this function should be preceded by a key-schedule via
  mbedtls_camellia_setkey_enc() regardless of whether `mode`
  is #MBEDTLS_CAMELLIA_ENCRYPT or #MBEDTLS_CAMELLIA_DECRYPT.

  note: Upon exit, the content of the IV is updated so that you can
  call the function same function again on the following
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If on the other hand you need to retain the contents of the
  IV, you should either save it manually or use the cipher
  module instead.

  </details>

  **C implementation:** [camellia.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-569)

  Source: [camellia.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-566) · [camellia.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-160) · [LMX adapter: crypto.lm2:15443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2c9cd82bd5d275f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15517)

  Perform a CAMELLIA-CTR buffer encryption/decryption operation.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15517):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  *note       Due to the nature of CTR mode, you should use the same
  key for both encryption and decryption. In particular, calls
  to this function should be preceded by a key-schedule via
  mbedtls_camellia_setkey_enc() regardless of whether the mode
  is #MBEDTLS_CAMELLIA_ENCRYPT or #MBEDTLS_CAMELLIA_DECRYPT.

  Camellia-CTR buffer encryption/decryption

  warning: You must never reuse a nonce value with the same key. Doing so
  would void the encryption for the two messages encrypted with
  the same nonce and key.

  There are two common strategies for managing nonces with CTR:

  1. You can handle everything as a single message processed over
  successive calls to this function. In that case, you want to
  set `nonce_counter` and `nc_off` to 0 for the first call, and
  then preserve the values of `nonce_counter`, `nc_off` and \p
  stream_block across calls to this function as they will be
  updated by this function.

  With this strategy, you must not encrypt more than 2**128
  blocks of data with the same key.

  2. You can encrypt separate messages by dividing the \p
  nonce_counter buffer in two areas: the first one used for a
  per-message nonce, handled by yourself, and the second one
  updated by this function internally.

  For example, you might reserve the first `12` Bytes for the
  per-message nonce, and the last `4` Bytes for internal use.
  In that case, before calling this function on a new message you
  need to set the first `12` Bytes of `nonce_counter` to your
  chosen nonce value, the last four to `0`, and `nc_off` to `0`
  (which will cause `stream_block` to be ignored). That way, you
  can encrypt at most `2**96` messages of up to `2**32` blocks
  each  with the same key.

  The per-message nonce (or information sufficient to reconstruct
  it) needs to be communicated with the ciphertext and must be
  unique. The recommended way to ensure uniqueness is to use a
  message counter. An alternative is to generate random nonces,
  but this limits the number of messages that can be securely
  encrypted: for example, with 96-bit random nonces, you should
  not encrypt more than 2**32 messages with the same key.

  Note that for both strategies, sizes are measured in blocks and
  that a CAMELLIA block is `16` Bytes.

  warning: Upon return, `stream_block` contains sensitive data. Its
  content must not be written to insecure storage and should be
  securely discarded as soon as it's no longer needed.

  </details>

  **C implementation:** [camellia.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-622)

  Source: [camellia.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-619) · [camellia.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-207) · [LMX adapter: crypto.lm2:15496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15496)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ae42bb16e1d543e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15438)

  Perform a CAMELLIA-ECB block encryption/decryption operation.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15438):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_ecb(input_ctx input_mode input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Camellia-ECB block encryption/decryption

  </details>

  **C implementation:** [camellia.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-453)

  Source: [camellia.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-450) · [camellia.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-102) · [LMX adapter: crypto.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd9a7eed8a22efbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L23588)

  Clear a CAMELLIA context.

  **Call shape [`mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L23588):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL, it must be initialized.

  </details>

  **C implementation:** [camellia.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-279)

  Source: [camellia.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-59) · [LMX adapter: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23582) · [camellia.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-66) · [LMX adapter: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0de4d686df882fe1).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L23594)

  Initialize a CAMELLIA context.

  **Call shape [`mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L23594):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_init(input_ctx)
  ```

  **C implementation:** [camellia.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-274)

  Source: [camellia.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-51) · [LMX adapter: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23582) · [camellia.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-57) · [LMX adapter: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_19cbd650ea8e6be6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_self_test(input_verbose)
  ```

  <a id="worked-capi_e27e9e53b0f35970"></a>
  **LMX example · `mbedtls_camellia_self_test`**

  Run the CAMELLIA self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_camellia_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation:** [camellia.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-862)

  Source: [camellia.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-859) · [camellia.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-292) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e27e9e53b0f35970).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15411)

  Perform a CAMELLIA key schedule operation for decryption.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15411):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  192 or `256.`

  Camellia key schedule (decryption)

  </details>

  **C implementation:** [camellia.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-403)

  Source: [camellia.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-399) · [camellia.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-85) · [LMX adapter: crypto.lm2:15400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1d45527e9f0e1351).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15420)

  Perform a CAMELLIA key schedule operation for encryption.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15420):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  192 or `256.`

  Camellia key schedule (encryption)

  </details>

  **C implementation:** [camellia.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-291)

  Source: [camellia.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=en#line-288) · [camellia.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=en#line-68) · [LMX adapter: crypto.lm2:15400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d26ca577c96e85bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Block ciphers and shared cipher contexts

A shared context selects a cipher and its parameters, then accepts data and completes processing.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `operation`, `p` | `ctx` is cipher state; PSA `operation` is mutable operation state, while the Mbed TLS parameter selects encryption/decryption. `p` is the APR pool for created objects. |
| `alg`, `cipher_alg`, `cipher_id`, `cipher_info`, `cipher_name`, `cipher_type`, `info`, `mode`, `key_bitlen`, `key_type` | Algorithm, mode and cipher descriptor; `key_bitlen` is in bits. `info` and `cipher_info` supply the selected cipher descriptor. |
| `key` | Key: input bytes in Mbed TLS, a key identifier in PSA, or a prepared APR key object. |
| `input`, `input_length`, `in`, `inlen`, `ilen`, `output`, `output_size`, `output_length`, `out`, `outlen`, `olen` | Input and byte length; output, capacity and actual length. APR `out = NULL` queries size; `*out = NULL` requests a pool-allocated buffer. `outlen` receives the result or required buffer size. |
| `iv`, `iv_len`, `iv_length`, `iv_size`, `blockSize` | IV and byte length. For APR encrypt-init, a nonnull `*iv` supplies the IV and `*iv = NULL` requests generation; decrypt-init reads an existing IV. `blockSize` receives the block size in bytes. |
| `ad`, `ad_len`, `tag`, `tag_len`, `taglen` | Additional authenticated data and tag, with byte lengths. Encryption produces the tag; decryption checks the supplied tag. |
| `invalid_padding` | Output of `finish_padded`: 0 for valid padding, all bits set for invalid padding. |

- [`crypto\mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16074)

  This function checks the tag for AEAD ciphers. Currently supported with GCM and ChaCha20+Poly1305. This must be called after mbedtls_cipher_finish() or mbedtls_cipher_finish_padded().

  **Result:** `0` on success.
  A specific error code on failure.

  **Call shape [`mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16074):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_check_tag(input_ctx input_tag input_tag_len)
  ```

  **C implementation:** [cipher.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1254)

  Source: [cipher.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1082) · [LMX adapter: crypto.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16061) · [cipher.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1096) · [LMX adapter: crypto.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16061)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c26a460c8e5182f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L16177)

  The generic all-in-one encryption/decryption function, for all ciphers except AEAD constructs.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED on decryption
  expecting a full block but not receiving one.
  #MBEDTLS_ERR_CIPHER_INVALID_PADDING on invalid padding
  while decrypting.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L16177):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_crypt(input_ctx input_iv input_iv_len input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL.

  Packet-oriented wrapper for non-AEAD modes

  note: Some ciphers do not use IVs nor nonce. For these
  ciphers, use `iv` = NULL and `iv_len` = 0.

  </details>

  **C implementation:** [cipher.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1335)

  Source: [cipher.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1332) · [cipher.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1100) · [LMX adapter: crypto.lm2:16150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d68df717b8acc142).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16293)

  The generic cipher finalization function. If data still needs to be flushed from an incomplete block, the data contained in it is padded to the size of the last block, and written to the `output` buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED on decryption
  expecting a full block but not receiving one.
  #MBEDTLS_ERR_CIPHER_INVALID_PADDING on invalid padding
  while decrypting. Note that invalid-padding errors
  should be handled carefully; see the warning above.
  A cipher-specific error code on failure.

  **Upstream usage excerpt:**

  ```c
  CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
  CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_finish(ctx, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
  p += tag_len;

  olen = p - out;
  print_buf("out", out, olen);

  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16293):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_finish(input_ctx input_output input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function reports invalid padding through an error
  code. Adversaries may be able to decrypt encrypted
  data if they can submit chosen ciphertexts and
  detect whether it has valid padding or not,
  either through direct observation or through a side
  channel such as timing. This is known as a
  padding oracle attack.
  Therefore applications that call this function for
  decryption with a cipher that involves padding
  should take care around error handling. Preferably,
  such applications should use
  mbedtls_cipher_finish_padded() instead of this function.

  </details>

  **C implementation:** [cipher.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1134)

  Source: [cipher.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-970) · [LMX adapter: crypto.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16275) · [cipher.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1011) · [LMX adapter: crypto.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16275)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12f978ee0e7dce9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L16317)

  The generic cipher finalization function. If data still needs to be flushed from an incomplete block, the data contained in it is padded to the size of the last block, and written to the `output` buffer.

  **Result:** `0` on success.
  Also `0` for decryption with invalid padding.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED on decryption
  expecting a full block but not receiving one.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L16317):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_finish_padded(input_ctx input_output input_olen input_invalid_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  *invalid_padding is `0` if the ciphertext was
  valid, and all-bits-one if the ciphertext had invalid
  padding.
  On encryption, or in a mode without padding (including
  all authenticated modes), `*invalid_padding` is `0`
  on success.
  The value in `*invalid_padding` is unspecified if
  this function returns a nonzero status.

  note: This function is similar to mbedtls_cipher_finish().
  The only difference is that it reports invalid padding
  decryption differently, through the `invalid_padding`
  parameter rather than an error code.
  For encryption, and in modes without padding (including
  all authenticated modes), this function is identical
  to mbedtls_cipher_finish().

  </details>

  **C implementation:** [cipher.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1025)

  Source: [cipher.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1014) · [LMX adapter: crypto.lm2:16298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16298) · [cipher.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1057) · [LMX adapter: crypto.lm2:16298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16298)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad00e3a4a288801b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L23676)

  This function frees and clears the cipher-specific context of `ctx.` Freeing `ctx` itself remains the responsibility of the caller.

  **Upstream usage excerpt:**

  ```c
                       iv2, sizeof(iv2), add_data2, sizeof(add_data2),
                       msg2_part1, sizeof(msg2_part1),
                       msg2_part2, sizeof(msg2_part2)));

  exit:
      mbedtls_cipher_free(&ctx);

      return ret;
  }


  /*
   * Main function
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L23676):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_free(input_ctx)
  ```

  **C implementation:** [cipher.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-207)

  Source: [cipher.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-600) · [LMX adapter: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23669) · [cipher.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-609) · [LMX adapter: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5f4f7a6546379d0d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L22942)

  This function returns the block size of the given cipher in bytes.

  **Result:** The block size of the underlying cipher.
  `1` if the cipher is a stream cipher.
  `0` if `ctx` has not been initialized.

  **Call shape [`mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L22942):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_block_size(input_ctx)
  ```

  **Implementation in header:** [cipher.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-685) · [LMX adapter: crypto.lm2:22934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22934)

  Source: [cipher.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-675) · [LMX adapter: crypto.lm2:22934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22934) · [cipher.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-685) · [LMX adapter: crypto.lm2:22934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22934)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_778debfdc02875d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22907)

  This function returns the mode of operation for the cipher. For example, MBEDTLS_MODE_CBC.

  **Result:** The mode of operation.
  #MBEDTLS_MODE_NONE if `ctx` has not been initialized.

  **Upstream usage excerpt:**

  ```c
  {
      mbedtls_cipher_type_t type = mbedtls_cipher_get_type(ctx);
      const mbedtls_cipher_info_t *info = mbedtls_cipher_info_from_type(type);
      const char *ciph = mbedtls_cipher_info_get_name(info);
      int key_bits = mbedtls_cipher_get_key_bitlen(ctx);
      mbedtls_cipher_mode_t mode = mbedtls_cipher_get_cipher_mode(ctx);

      const char *mode_str = mode == MBEDTLS_MODE_GCM ? "GCM"
                           : mode == MBEDTLS_MODE_CHACHAPOLY ? "ChachaPoly"
                           : "???";

      printf("%s, %d, %s, %u\n",
             ciph, key_bits, mode_str, (unsigned) tag_len);
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22907):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_cipher_mode(input_ctx)
  ```

  **Implementation in header:** [cipher.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-704) · [LMX adapter: crypto.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22900)

  Source: [cipher.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-695) · [LMX adapter: crypto.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22900) · [cipher.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-704) · [LMX adapter: crypto.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22900)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_49bcac531bfceebd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22889)

  This function returns the size of the IV or nonce of the cipher, in Bytes.

  **Result:** The recommended IV size if no IV has been set.
  `0` for ciphers not using an IV or a nonce.
  The actual size if an IV has been set.

  **Call shape [`mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22889):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_iv_size(input_ctx)
  ```

  <a id="worked-capi_3aa2417f793de706"></a>
  **LMX example · `mbedtls_cipher_get_iv_size`**

  Compare the result of `mbedtls_cipher_get_iv_size` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_cipher_get_iv_size(ctx)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [cipher.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-724) · [LMX adapter: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22881)

  Source: [cipher.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-714) · [LMX adapter: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22881) · [cipher.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-724) · [LMX adapter: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22881)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3aa2417f793de706).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22896)

  This function returns the key length of the cipher.

  **Result:** The key length of the cipher in bits.
  #MBEDTLS_KEY_LENGTH_NONE if `ctx` has not been
  initialized.

  **Upstream usage excerpt:**

  ```c
      /* Prepare context for the given type */
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
      return ret;
  }

  /*
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22896):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_key_bitlen(input_ctx)
  ```

  **Implementation in header:** [cipher.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-785) · [LMX adapter: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22881)

  Source: [cipher.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-776) · [LMX adapter: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22881) · [cipher.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-785) · [LMX adapter: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22881)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cdc0d9d0fb3c8982).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22877)

  This function returns the name of the given cipher as a string.

  **Result:** The name of the cipher.
  NULL if `ctx` has not been not initialized.

  **Call shape [`mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22877):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_name(input_ctx)
  ```

  **Implementation in header:** [cipher.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-766) · [LMX adapter: crypto.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22870)

  Source: [cipher.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-757) · [LMX adapter: crypto.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22870) · [cipher.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-766) · [LMX adapter: crypto.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22870)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4426f7d2807b17c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L22930)

  This function returns the operation of the given cipher.

  **Result:** The type of operation: #MBEDTLS_ENCRYPT or #MBEDTLS_DECRYPT.
  #MBEDTLS_OPERATION_NONE if `ctx` has not been initialized.

  **Call shape [`mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L22930):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_operation(input_ctx)
  ```

  **Implementation in header:** [cipher.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-804) · [LMX adapter: crypto.lm2:22922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22922)

  Source: [cipher.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-796) · [LMX adapter: crypto.lm2:22922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22922) · [cipher.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-804) · [LMX adapter: crypto.lm2:22922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22922)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e6a007ed0a52479).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22918)

  This function returns the type of the given cipher.

  **Result:** The type of the cipher.
  #MBEDTLS_CIPHER_NONE if `ctx` has not been initialized.

  **Upstream usage excerpt:**

  ```c
   * All of this information was present in the command line argument, but his
   * function demonstrates how each piece can be recovered from (ctx, tag_len).
   */
  static void aead_info(const mbedtls_cipher_context_t *ctx, size_t tag_len)
  {
      mbedtls_cipher_type_t type = mbedtls_cipher_get_type(ctx);
      const mbedtls_cipher_info_t *info = mbedtls_cipher_info_from_type(type);
      const char *ciph = mbedtls_cipher_info_get_name(info);
      int key_bits = mbedtls_cipher_get_key_bitlen(ctx);
      mbedtls_cipher_mode_t mode = mbedtls_cipher_get_cipher_mode(ctx);

      const char *mode_str = mode == MBEDTLS_MODE_GCM ? "GCM"
                           : mode == MBEDTLS_MODE_CHACHAPOLY ? "ChachaPoly"
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22918):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_type(input_ctx)
  ```

  **Implementation in header:** [cipher.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-747) · [LMX adapter: crypto.lm2:22911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22911)

  Source: [cipher.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-739) · [LMX adapter: crypto.lm2:22911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22911) · [cipher.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-747) · [LMX adapter: crypto.lm2:22911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22911)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b179796b1a2fc1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10136)

  This function retrieves the cipher-information structure associated with the given cipher name.

  **Result:** The cipher information structure associated with the
  given `cipher_name.`
  `NULL` if the associated cipher information is not found.

  **Call shape [`mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10136):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_string(input_cipher_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL.

  </details>

  **C implementation:** [cipher.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-100)

  Source: [cipher.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-392) · [LMX adapter: crypto.lm2:10128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10128) · [cipher.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-403) · [LMX adapter: crypto.lm2:10128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_82bd8495eadeb6ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10185)

  This function retrieves the cipher-information structure associated with the given cipher type.

  **Result:** The cipher information structure associated with the
  given `cipher_type.`
  `NULL` if the associated cipher information is not found.

  **Upstream usage excerpt:**

  ```c
          return MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA;
      }

      /* Prepare context for the given type */
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
      return ret;
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10185):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_type(input_cipher_type)
  ```

  **C implementation:** [cipher.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-86)

  Source: [cipher.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-405) · [LMX adapter: crypto.lm2:10177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10177) · [cipher.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-415) · [LMX adapter: crypto.lm2:10177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10177)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dcf590484b53af57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L11978)

  This function retrieves the cipher-information structure associated with the given cipher ID, key size and mode.

  **Result:** The cipher information structure associated with the
  given `cipher_id.`
  `NULL` if the associated cipher information is not found.

  **Call shape [`mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L11978):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_values(input_cipher_id input_key_bitlen input_mode)
  ```

  **C implementation:** [cipher.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-118)

  Source: [cipher.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-417) · [LMX adapter: crypto.lm2:11965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11965) · [cipher.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-431) · [LMX adapter: crypto.lm2:11965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11965)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_988219325a09d819).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L23006)

  This function returns the block size of the given cipher info structure in bytes.

  **Result:** The block size of the cipher.
  `1` if the cipher is a stream cipher.
  `0` if `info` is `NULL.`

  **Call shape [`mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L23006):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_block_size(input_info)
  ```

  **Implementation in header:** [cipher.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-545) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999)

  Source: [cipher.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-535) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999) · [cipher.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-545) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1357dd5b052c4a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L23013)

  This function returns the size of the IV or nonce for the cipher info structure, in bytes.

  **Result:** The recommended IV size.
  `0` for ciphers not using an IV or a nonce.
  `0` if `info` is `NULL.`

  **Call shape [`mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L23013):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_iv_size(input_info)
  ```

  **Implementation in header:** [cipher.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-525) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999)

  Source: [cipher.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-515) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999) · [cipher.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-525) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e7dab7c64b802dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23021)

  Retrieve the key size for a cipher info structure.

  **Result:** The key length in bits.
  For variable-sized ciphers, this is the default length.
  For DES, this includes the parity bits.
  `0` if `info` is `NULL.`

  **Call shape [`mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23021):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_key_bitlen(input_info)
  ```

  **Implementation in header:** [cipher.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-484) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999)

  Source: [cipher.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-473) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999) · [cipher.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-484) · [LMX adapter: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22999)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_016a51ae39592fb4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22984)

  Retrieve the operation mode for a cipher info structure.

  **Result:** The cipher mode (`MBEDTLS_MODE_xxx`).
  #MBEDTLS_MODE_NONE if `info` is `NULL.`

  **Call shape [`mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22984):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_mode(input_info)
  ```

  **Implementation in header:** [cipher.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-463) · [LMX adapter: crypto.lm2:22977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22977)

  Source: [cipher.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-454) · [LMX adapter: crypto.lm2:22977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22977) · [cipher.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-463) · [LMX adapter: crypto.lm2:22977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22977)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6379cbfd616f30cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22955)

  Retrieve the human-readable name for a cipher info structure.

  **Result:** The cipher name, which is a human readable string,
  with static storage duration.
  `NULL` if `info` is `NULL.`

  **Upstream usage excerpt:**

  ```c
   */
  static void aead_info(const mbedtls_cipher_context_t *ctx, size_t tag_len)
  {
      mbedtls_cipher_type_t type = mbedtls_cipher_get_type(ctx);
      const mbedtls_cipher_info_t *info = mbedtls_cipher_info_from_type(type);
      const char *ciph = mbedtls_cipher_info_get_name(info);
      int key_bits = mbedtls_cipher_get_key_bitlen(ctx);
      mbedtls_cipher_mode_t mode = mbedtls_cipher_get_cipher_mode(ctx);

      const char *mode_str = mode == MBEDTLS_MODE_GCM ? "GCM"
                           : mode == MBEDTLS_MODE_CHACHAPOLY ? "ChachaPoly"
                           : "???";

  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22955):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_name(input_info)
  ```

  **Implementation in header:** [cipher.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-505) · [LMX adapter: crypto.lm2:22947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22947)

  Source: [cipher.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-494) · [LMX adapter: crypto.lm2:22947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22947) · [cipher.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-505) · [LMX adapter: crypto.lm2:22947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22947)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2baa5c43db5e7dc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22995)

  Retrieve the identifier for a cipher info structure.

  **Result:** The full cipher identifier (`MBEDTLS_CIPHER_xxx`).
  #MBEDTLS_CIPHER_NONE if `info` is `NULL.`

  **Call shape [`mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22995):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_type(input_info)
  ```

  **Implementation in header:** [cipher.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-444) · [LMX adapter: crypto.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22988)

  Source: [cipher.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-435) · [LMX adapter: crypto.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22988) · [cipher.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-444) · [LMX adapter: crypto.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00ce75ae59fe2d2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L23682)

  This function initializes a `ctx` as NONE.

  **Upstream usage excerpt:**

  ```c
  int ret = 0;

  mbedtls_cipher_context_t ctx;
  size_t tag_len;

  mbedtls_cipher_init(&ctx);

  CHK(aead_prepare(info, &ctx, &tag_len));

  aead_info(&ctx, tag_len);

  CHK(aead_encrypt(&ctx, tag_len,
                   iv1, sizeof(iv1), add_data1, sizeof(add_data1),
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L23682):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_init(input_ctx)
  ```

  **C implementation:** [cipher.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-202)

  Source: [cipher.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-593) · [LMX adapter: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23669) · [cipher.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-598) · [LMX adapter: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5405aee85c4e6ff5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L22162)

  This function retrieves the list of ciphers supported by the generic cipher module.

  **Result:** A statically-allocated array of cipher identifiers
  of type cipher_type_t. The last entry is zero.

  **Call shape [`mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L22162):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_list()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For any cipher identifier in the returned list, you can
  obtain the corresponding generic cipher information structure
  via mbedtls_cipher_info_from_type(), which can then be used
  to prepare a cipher context via mbedtls_cipher_setup().

  </details>

  **C implementation:** [cipher.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-65)

  Source: [cipher.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-377) · [LMX adapter: crypto.lm2:22155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22155) · [cipher.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-390) · [LMX adapter: crypto.lm2:22155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22155)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d1ae7bfb2d41dbd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23665)

  This function resets the cipher state.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.

  **Upstream usage excerpt:**

  ```c
  #define MAX_TAG_LENGTH 16
      unsigned char out[MSG_MAX_SIZE + MAX_TAG_LENGTH];
      unsigned char *p = out;

      CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
      CHK(mbedtls_cipher_reset(ctx));
      CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
      CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_finish(ctx, p, &olen));
      p += olen;
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23665):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_reset(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: With non-AEAD ciphers, the order of calls for each message
  is as follows:
  1. mbedtls_cipher_set_iv() if the mode uses an IV/nonce;
  2. mbedtls_cipher_reset();
  3. mbedtls_cipher_update() zero, one or more times;
  4. mbedtls_cipher_finish_padded() (recommended for decryption
  if the mode uses padding) or mbedtls_cipher_finish().
  .
  This sequence can be repeated to encrypt or decrypt multiple
  messages with the same key.

  note: With AEAD ciphers, the order of calls for each message
  is as follows:
  1. mbedtls_cipher_set_iv() if the mode uses an IV/nonce;
  2. mbedtls_cipher_reset();
  3. mbedtls_cipher_update_ad();
  4. mbedtls_cipher_update() zero, one or more times;
  5. mbedtls_cipher_finish() (or mbedtls_cipher_finish_padded());
  6. mbedtls_cipher_check_tag() (for decryption) or
  mbedtls_cipher_write_tag() (for encryption).
  .
  This sequence can be repeated to encrypt or decrypt multiple
  messages with the same key.

  </details>

  **C implementation:** [cipher.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-512)

  Source: [cipher.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-883) · [LMX adapter: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23651) · [cipher.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-916) · [LMX adapter: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d501e3ac9f4d9ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L16039)

  This function sets the initialization vector (IV) or nonce.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.

  **Upstream usage excerpt:**

  ```c
      size_t olen;
  #define MAX_TAG_LENGTH 16
      unsigned char out[MSG_MAX_SIZE + MAX_TAG_LENGTH];
      unsigned char *p = out;

      CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
      CHK(mbedtls_cipher_reset(ctx));
      CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
      CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_finish(ctx, p, &olen));
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L16039):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_set_iv(input_ctx input_iv input_iv_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Some ciphers do not use IVs nor nonce. For these
  ciphers, this function has no effect.

  note: For #MBEDTLS_CIPHER_CHACHA20, the nonce length must
  be 12, and the initial counter value is 0.

  note: For #MBEDTLS_CIPHER_CHACHA20_POLY1305, the nonce length
  must be 12.

  </details>

  **C implementation:** [cipher.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-413)

  Source: [cipher.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-855) · [LMX adapter: crypto.lm2:16025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16025) · [cipher.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-879) · [LMX adapter: crypto.lm2:16025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_58779f49ed6ac044).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L16221)

  This function sets the padding mode, for cipher modes that use padding.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE
  if the selected padding mode is not supported.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA if the cipher mode
  does not support padding.

  **Call shape [`mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L16221):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_set_padding_mode(input_ctx input_mode)
  ```

  **C implementation:** [cipher.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1148)

  Source: [cipher.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-836) · [LMX adapter: crypto.lm2:16210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16210) · [cipher.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-851) · [LMX adapter: crypto.lm2:16210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0644fe4935f7f8e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15989)

  This function sets the key to use with the given context.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  A cipher-specific error code on failure.

  **Upstream usage excerpt:**

  ```c
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
      return ret;
  }

  /*
   * Print out some information.
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15989):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_setkey(input_ctx input_key input_key_bitlen input_operation)
  ```

  **C implementation:** [cipher.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-303)

  Source: [cipher.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-814) · [LMX adapter: crypto.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15973) · [cipher.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-830) · [LMX adapter: crypto.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c8ce7dbff99b5d37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16237)

  This function prepares a cipher context for use with the given cipher primitive.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_ALLOC_FAILED if allocation of the
  cipher-specific context fails.

  **Upstream usage excerpt:**

  ```c
          puts(usage);
          return MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA;
      }

      /* Prepare context for the given type */
      CHK(mbedtls_cipher_setup(ctx,
                               mbedtls_cipher_info_from_type(type)));

      /* Import key */
      int key_len = mbedtls_cipher_get_key_bitlen(ctx);
      CHK(mbedtls_cipher_setkey(ctx, key_bytes, key_len, MBEDTLS_ENCRYPT));

  exit:
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16237):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_setup(input_ctx input_cipher_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: After calling this function, you should call
  mbedtls_cipher_setkey() and, if the mode uses padding,
  mbedtls_cipher_set_padding_mode(), then for each
  message to encrypt or decrypt with this key, either:
  - mbedtls_cipher_crypt() for one-shot processing with
  non-AEAD modes;
  - mbedtls_cipher_auth_encrypt_ext() or
  mbedtls_cipher_auth_decrypt_ext() for one-shot
  processing with AEAD modes or NIST_KW;
  - for multi-part processing, see the documentation of
  mbedtls_cipher_reset().

  </details>

  **C implementation:** [cipher.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-246)

  Source: [cipher.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-612) · [LMX adapter: crypto.lm2:16226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16226) · [cipher.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-638) · [LMX adapter: crypto.lm2:16226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16226)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5afa9db0ac1f81d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L16256)

  This function initializes a cipher context for PSA-based use with the given cipher primitive.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_ALLOC_FAILED if allocation of the
  cipher-specific context fails.

  **Call shape [`mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L16256):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_setup_psa(input_ctx input_cipher_info input_taglen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated and will be removed in a
  future version of the library.
  Please use psa_aead_xxx() / psa_cipher_xxx() directly
  instead.

  note: See #MBEDTLS_USE_PSA_CRYPTO for information on PSA.

  </details>

  **C implementation:** [cipher.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-268)

  Source: [cipher.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-643) · [LMX adapter: crypto.lm2:16242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16242) · [cipher.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-669) · [LMX adapter: crypto.lm2:16242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_68cf3c1d31798689).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L16205)

  The generic cipher update function. It encrypts or decrypts using the given cipher context. Writes as many block-sized blocks of data as possible to output. Any data that cannot be written immediately is either added to the next block, or flushed when mbedtls_cipher_finish() or mbedtls_cipher_finish_padded() is called. Exception: For MBEDTLS_MODE_ECB, expects a single block in size. For example, 16 Bytes for AES.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE on an
  unsupported mode for a cipher.
  A cipher-specific error code on failure.

  **Upstream usage excerpt:**

  ```c
  unsigned char *p = out;

  CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
  CHK(mbedtls_cipher_reset(ctx));
  CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
  CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_finish(ctx, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
  p += tag_len;
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L16205):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_update(input_ctx input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL.

  </details>

  **C implementation:** [cipher.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-580)

  Source: [cipher.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-935) · [LMX adapter: crypto.lm2:16182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16182) · [cipher.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-965) · [LMX adapter: crypto.lm2:16182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16182)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_083dd5f2ce287d85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16006)

  This function adds additional data for AEAD ciphers. Currently supported with GCM and ChaCha20+Poly1305.

  **Result:** `0` on success.
  A specific error code on failure.

  **Upstream usage excerpt:**

  ```c
  unsigned char out[MSG_MAX_SIZE + MAX_TAG_LENGTH];
  unsigned char *p = out;

  CHK(mbedtls_cipher_set_iv(ctx, iv, iv_len));
  CHK(mbedtls_cipher_reset(ctx));
  CHK(mbedtls_cipher_update_ad(ctx, ad, ad_len));
  CHK(mbedtls_cipher_update(ctx, part1, part1_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_finish(ctx, p, &olen));
  p += olen;
  CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16006):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_update_ad(input_ctx input_ad input_ad_len)
  ```

  **C implementation:** [cipher.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-532)

  Source: [cipher.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-919) · [LMX adapter: crypto.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15994) · [cipher.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-931) · [LMX adapter: crypto.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15994)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d7b6f697badda5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16336)

  This function writes a tag for AEAD ciphers. Currently supported with GCM and ChaCha20+Poly1305. This must be called after mbedtls_cipher_finish() or mbedtls_cipher_finish_padded().

  **Result:** `0` on success.
  A specific error code on failure.

  **Upstream usage excerpt:**

  ```c
      p += olen;
      CHK(mbedtls_cipher_update(ctx, part2, part2_len, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_finish(ctx, p, &olen));
      p += olen;
      CHK(mbedtls_cipher_write_tag(ctx, p, tag_len));
      p += tag_len;

      olen = p - out;
      print_buf("out", out, olen);

  exit:
      return ret;
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16336):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_write_tag(input_ctx input_tag input_tag_len)
  ```

  **C implementation:** [cipher.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1208)

  Source: [cipher.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1062) · [LMX adapter: crypto.lm2:16322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16322) · [cipher.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1079) · [LMX adapter: crypto.lm2:16322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cb9f563a19685326).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L13242)

  Tell if PSA is ready for this cipher.

  **Result:** 1 if the PSA can handle `cipher_alg`, 0 otherwise.

  **Call shape [`psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L13242):**

  ```lm2
  crypto\mbedtls\psa_can_do_cipher(input_key_type input_cipher_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: When using the built-in version of the PSA core (i.e.
  #MBEDTLS_PSA_CRYPTO_C is set), for now, this function only checks
  the state of the driver subsystem, not the key type and algorithm.
  This might be improved in the future.

  </details>

  **C implementation:** [psa_crypto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-293)

  Source: [crypto_extra.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-782) · [LMX adapter: crypto.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13233) · [crypto_extra.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-795) · [LMX adapter: crypto.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e76845ff367ff0c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24373)

  Abort a cipher operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24373):**

  ```lm2
  crypto\mbedtls\psa_cipher_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Aborting an operation frees all associated resources except for the
  operation structure itself. Once aborted, the operation object
  can be reused for another operation by calling
  psa_cipher_encrypt_setup() or psa_cipher_decrypt_setup() again.

  You may call this function any time after the operation object has
  been initialized as described in #psa_cipher_operation_t.

  In particular, calling psa_cipher_abort() after the operation has been
  terminated by a call to psa_cipher_abort() or psa_cipher_finish()
  is safe and has no effect.

  </details>

  **C implementation:** [psa_crypto.c:4712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4712)

  Source: [crypto.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2027) · [LMX adapter: crypto.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24363) · [crypto.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2052) · [LMX adapter: crypto.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d8d43102a6a6bd0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12842)

  Decrypt a message using a symmetric cipher.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_BUFFER_TOO_SMALL \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12842):**

  ```lm2
  crypto\mbedtls\psa_cipher_decrypt(input_key input_alg input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function decrypts a message encrypted with a symmetric cipher.

  key is not compatible with `alg.`
  alg is not supported or is not a cipher algorithm.

  </details>

  **C implementation:** [psa_crypto.c:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4807)

  Source: [crypto.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1641) · [LMX adapter: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12814) · [crypto.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1680) · [LMX adapter: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12814)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d17218fc232a490).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20427)

  Set the key for a multipart symmetric decryption operation.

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
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20427):**

  ```lm2
  crypto\mbedtls\psa_cipher_decrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sequence of operations to decrypt a message with a symmetric cipher
  is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_cipher_operation_t, e.g.
  #PSA_CIPHER_OPERATION_INIT.
  -# Call psa_cipher_decrypt_setup() to specify the algorithm and key.
  -# Call psa_cipher_set_iv() with the IV (initialization vector) for the
  decryption. If the IV is prepended to the ciphertext, you can call
  psa_cipher_update() on a buffer containing the IV followed by the
  beginning of the message.
  -# Call psa_cipher_update() zero, one or more times, passing a fragment
  of the message each time.
  -# Call psa_cipher_finish().

  If an error occurs at any step after a call to psa_cipher_decrypt_setup(),
  the operation will need to be reset by a call to psa_cipher_abort(). The
  application may call psa_cipher_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_cipher_decrypt_setup(), the application must
  eventually terminate the operation. The following events terminate an
  operation:
  - A successful call to psa_cipher_finish().
  - A call to psa_cipher_abort().

  key is not compatible with `alg.`
  alg is not supported or is not a cipher algorithm.

  </details>

  **C implementation:** [psa_crypto.c:4511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4511)

  Source: [crypto.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1791) · [LMX adapter: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20407) · [crypto.h:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1850) · [LMX adapter: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_325aff741c88a7be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12864)

  Encrypt a message using a symmetric cipher.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_BUFFER_TOO_SMALL \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12864):**

  ```lm2
  crypto\mbedtls\psa_cipher_encrypt(input_key input_alg input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function encrypts a message with a random IV (initialization
  vector). Use the multipart operation interface with a
  #psa_cipher_operation_t object to provide other forms of IV.

  key is not compatible with `alg.`
  alg is not supported or is not a cipher algorithm.

  </details>

  **C implementation:** [psa_crypto.c:4730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4730)

  Source: [crypto.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1594) · [LMX adapter: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12814) · [crypto.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1633) · [LMX adapter: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12814)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6f2991f788df8c86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20445)

  Set the key for a multipart symmetric encryption operation.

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
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20445):**

  ```lm2
  crypto\mbedtls\psa_cipher_encrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sequence of operations to encrypt a message with a symmetric cipher
  is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_cipher_operation_t, e.g.
  #PSA_CIPHER_OPERATION_INIT.
  -# Call psa_cipher_encrypt_setup() to specify the algorithm and key.
  -# Call either psa_cipher_generate_iv() or psa_cipher_set_iv() to
  generate or set the IV (initialization vector). You should use
  psa_cipher_generate_iv() unless the protocol you are implementing
  requires a specific IV value.
  -# Call psa_cipher_update() zero, one or more times, passing a fragment
  of the message each time.
  -# Call psa_cipher_finish().

  If an error occurs at any step after a call to psa_cipher_encrypt_setup(),
  the operation will need to be reset by a call to psa_cipher_abort(). The
  application may call psa_cipher_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_cipher_encrypt_setup(), the application must
  eventually terminate the operation. The following events terminate an
  operation:
  - A successful call to psa_cipher_finish().
  - A call to psa_cipher_abort().

  key is not compatible with `alg.`
  alg is not supported or is not a cipher algorithm.

  </details>

  **C implementation:** [psa_crypto.c:4504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4504)

  Source: [crypto.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1728) · [LMX adapter: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20407) · [crypto.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1787) · [LMX adapter: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ed99954391c9975).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20494)

  Finish encrypting or decrypting a message in a cipher operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The total input size passed to this operation is not valid for
  this particular algorithm. For example, the algorithm is a based
  on block cipher and requires a whole number of blocks, but the
  total input size is not a multiple of the block size.
  #PSA_ERROR_INVALID_PADDING
  This is a decryption operation for an algorithm that includes
  padding, and the ciphertext does not contain valid padding.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with an IV set
  if required for the algorithm), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20494):**

  ```lm2
  crypto\mbedtls\psa_cipher_finish(input_operation input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must call psa_cipher_encrypt_setup() or
  psa_cipher_decrypt_setup() before calling this function. The choice
  of setup function determines whether this function encrypts or
  decrypts its input.

  This function finishes the encryption or decryption of the message
  formed by concatenating the inputs passed to preceding calls to
  psa_cipher_update().

  When this function returns successfully, the operation becomes inactive.
  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_cipher_abort().

  </details>

  **C implementation:** [psa_crypto.c:4659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4659)

  Source: [crypto.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1977) · [LMX adapter: crypto.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20472) · [crypto.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2022) · [LMX adapter: crypto.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20472)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0aa5a005dd92a45).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20468)

  Generate an IV for a symmetric encryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `iv` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with no IV set),
  or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20468):**

  ```lm2
  crypto\mbedtls\psa_cipher_generate_iv(input_operation input_iv input_iv_size input_iv_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a random IV (initialization vector), nonce
  or initial counter value for the encryption operation as appropriate
  for the chosen algorithm, key type and key size.

  The application must call psa_cipher_encrypt_setup() before
  calling this function.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_cipher_abort().

  </details>

  **C implementation:** [psa_crypto.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4518)

  Source: [crypto.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1854) · [LMX adapter: crypto.lm2:20450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20450) · [crypto.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1888) · [LMX adapter: crypto.lm2:20450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_98aeb11187970db1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22216)

  Return an initial value for a cipher operation object.

  **Call shape [`psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22216):**

  ```lm2
  crypto\mbedtls\psa_cipher_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-121) · [LMX adapter: crypto.lm2:22210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22210)

  Source: [crypto.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1724) · [LMX adapter: crypto.lm2:22210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22210) · [crypto.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1726) · [LMX adapter: crypto.lm2:22210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7a36fee4801cd2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20375)

  Set the IV for a symmetric encryption or decryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The size of `iv` is not acceptable for the chosen algorithm,
  or the chosen algorithm does not use an IV.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active cipher
  encrypt operation, with no IV set), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20375):**

  ```lm2
  crypto\mbedtls\psa_cipher_set_iv(input_operation input_iv input_iv_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the IV (initialization vector), nonce
  or initial counter value for the encryption or decryption operation.

  The application must call psa_cipher_encrypt_setup() before
  calling this function.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_cipher_abort().

  note: When encrypting, applications should use psa_cipher_generate_iv()
  instead of this function, unless implementing a protocol that requires
  a non-random IV.

  </details>

  **C implementation:** [psa_crypto.c:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4575)

  Source: [crypto.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1893) · [LMX adapter: crypto.lm2:20358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20358) · [crypto.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1929) · [LMX adapter: crypto.lm2:20358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_045e22e0f0cba5bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L20402)

  Encrypt or decrypt a message fragment in an active cipher operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with an IV set
  if required for the algorithm), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L20402):**

  ```lm2
  crypto\mbedtls\psa_cipher_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Before calling this function, you must:
  1. Call either psa_cipher_encrypt_setup() or psa_cipher_decrypt_setup().
  The choice of setup function determines whether this function
  encrypts or decrypts its input.
  2. If the algorithm requires an IV, call psa_cipher_generate_iv()
  (recommended when encrypting) or psa_cipher_set_iv().

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_cipher_abort().

  </details>

  **C implementation:** [psa_crypto.c:4616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4616)

  Source: [crypto.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1933) · [LMX adapter: crypto.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20380) · [crypto.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1970) · [LMX adapter: crypto.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20380)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_89610bd35ae5e94f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L456)

  Clean encryption / decryption context.

  **Result:** Returns APR_ENOTIMPL if not supported.

  **Call shape [`apr_crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L456):**

  ```lm2
  crypto\apr_util\crypto_block_cleanup(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: After cleanup, a context is free to be reused if necessary.

  </details>

  **C implementation:** [apr_crypto.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-635)

  Source: [apr_crypto.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-475) · [LMX adapter: crypto.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-449) · [apr_crypto.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-481) · [LMX adapter: crypto.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dc907dbef6cca061).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L404)

  Decrypt data provided by in, write it to out.

  **Result:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
  not implemented.

  **Call shape [`apr_crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L404):**

  ```lm2
  crypto\apr_util\crypto_block_decrypt(input_out input_outlen input_in input_inlen input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The number of bytes written will be written to outlen. If
  out is NULL, outlen will contain the maximum size of the
  buffer needed to hold the data, including any data
  generated by apr_crypto_block_decrypt_finish below. If *out points
  to NULL, a buffer sufficiently large will be created from
  the pool provided. If *out points to a not-NULL value, this
  value will be used as a buffer instead.

  </details>

  **C implementation:** [apr_crypto.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-598)

  Source: [apr_crypto.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-432) · [LMX adapter: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-389) · [apr_crypto.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-450) · [LMX adapter: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_569a026a2aa8cecc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L433)

  Decrypt final data block, write it to out.

  **Result:** APR_ECRYPT if an error occurred.
  APR_EPADDING if padding was enabled and the block was incorrectly
  formatted.
  APR_ENOTIMPL if not implemented.

  **Call shape [`apr_crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L433):**

  ```lm2
  crypto\apr_util\crypto_block_decrypt_finish(input_out input_outlen input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If necessary the final block will be written out after being
  padded. Typically the final block will be written to the
  same buffer used by apr_crypto_block_decrypt, offset by the
  number of bytes returned as actually written by the
  apr_crypto_block_decrypt() call. After this call, the context
  is cleaned and can be reused by apr_crypto_block_decrypt_init().

  </details>

  **C implementation:** [apr_crypto.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-623)

  Source: [apr_crypto.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-454) · [LMX adapter: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-420) · [apr_crypto.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-472) · [LMX adapter: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_468ea2c610d6aff7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L237)

  Initialise a context for decrypting arbitrary data using the given key.

  **Result:** Returns APR_ENOIV if an initialisation vector is required but not specified.
  Returns APR_EINIT if the backend failed to initialise the context. Returns
  APR_ENOTIMPL if not implemented.

  **Call shape [`apr_crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L237):**

  ```lm2
  crypto\apr_util\crypto_block_decrypt_init(input_ctx input_blockSize input_iv input_key input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If *ctx is NULL, a apr_crypto_block_t will be created from a pool. If
  *ctx is not NULL, *ctx must point at a previously created structure.

  </details>

  **C implementation:** [apr_crypto.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-573)

  Source: [apr_crypto.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-415) · [LMX adapter: crypto.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-221) · [apr_crypto.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-428) · [LMX adapter: crypto.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_35829cc15b231c92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L415)

  Encrypt data provided by in, write it to out.

  **Result:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
  not implemented.

  **Call shape [`apr_crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L415):**

  ```lm2
  crypto\apr_util\crypto_block_encrypt(input_out input_outlen input_in input_inlen input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The number of bytes written will be written to outlen. If
  out is NULL, outlen will contain the maximum size of the
  buffer needed to hold the data, including any data
  generated by apr_crypto_block_encrypt_finish below. If *out points
  to NULL, a buffer sufficiently large will be created from
  the pool provided. If *out points to a not-NULL value, this
  value will be used as a buffer instead.

  </details>

  **C implementation:** [apr_crypto.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-529)

  Source: [apr_crypto.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-372) · [LMX adapter: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-389) · [apr_crypto.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-390) · [LMX adapter: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_241950f06d7beae7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L444)

  Encrypt final data block, write it to out.

  **Result:** APR_ECRYPT if an error occurred.
  APR_EPADDING if padding was enabled and the block was incorrectly
  formatted.
  APR_ENOTIMPL if not implemented.

  **Call shape [`apr_crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L444):**

  ```lm2
  crypto\apr_util\crypto_block_encrypt_finish(input_out input_outlen input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If necessary the final block will be written out after being
  padded. Typically the final block will be written to the
  same buffer used by apr_crypto_block_encrypt, offset by the
  number of bytes returned as actually written by the
  apr_crypto_block_encrypt() call. After this call, the context
  is cleaned and can be reused by apr_crypto_block_encrypt_init().

  </details>

  **C implementation:** [apr_crypto.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-554)

  Source: [apr_crypto.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-394) · [LMX adapter: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-420) · [apr_crypto.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-412) · [LMX adapter: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_57b358449166ca40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L216)

  Initialise a context for encrypting arbitrary data using the given key.

  **Result:** Returns APR_ENOIV if an initialisation vector is required but not specified.
  Returns APR_EINIT if the backend failed to initialise the context. Returns
  APR_ENOTIMPL if not implemented.

  **Call shape [`apr_crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L216):**

  ```lm2
  crypto\apr_util\crypto_block_encrypt_init(input_ctx input_iv input_key input_blockSize input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If *ctx is NULL, a apr_crypto_block_t will be created from a pool. If
  *ctx is not NULL, *ctx must point at a previously created structure.

  </details>

  **C implementation:** [apr_crypto.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-504)

  Source: [apr_crypto.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-352) · [LMX adapter: crypto.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-198) · [apr_crypto.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-368) · [LMX adapter: crypto.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3786d98a675ecaa6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### DES and Triple DES

This family contains key setup, key-property checks and block processing.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key` | DES uses key[8], 2-key Triple DES uses key[16], and 3-key uses key[24]. Setkey prepares a context for encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB processes 8 bytes; CBC takes a length divisible by 8 and a mutable IV[8]. Mode selects the direction. |
| `SK`, `verbose` | Low-level setkey writes the schedule to SK; verbose enables detailed self-test output. |

- [`crypto\mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16555)

  3DES-CBC buffer encryption/decryption

  **Result:** 0 if successful, or MBEDTLS_ERR_DES_INVALID_INPUT_LENGTH

  **Call shape [`mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16555):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Upon exit, the content of the IV is updated so that you can
  call the function same function again on the following
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If on the other hand you need to retain the contents of the
  IV, you should either save it manually or use the cipher
  module instead.

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-724)

  Source: [des.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-321) · [LMX adapter: crypto.lm2:16538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16538) · [des.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-346) · [LMX adapter: crypto.lm2:16538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dd23677cfb29aefc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16489)

  3DES-ECB block encryption/decryption

  **Result:** 0 if successful

  **Call shape [`mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16489):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-682)

  Source: [des.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-302) · [LMX adapter: crypto.lm2:16478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16478) · [des.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-316) · [LMX adapter: crypto.lm2:16478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16478)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e7059e8ef9a328bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L23709)

  Clear Triple-DES context

  **Call shape [`mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L23709):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-284)

  Source: [des.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-102) · [LMX adapter: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23704) · [des.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-111) · [LMX adapter: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7dc90e8e7708e275).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L23715)

  Initialize Triple-DES context

  **Call shape [`mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L23715):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-279)

  Source: [des.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-91) · [LMX adapter: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23704) · [des.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-100) · [LMX adapter: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a2bce947d6edf41e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16503)

  Triple-DES key schedule (112-bit, decryption)

  **Result:** 0

  **Call shape [`mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16503):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set2key_dec(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-529)

  Source: [des.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-204) · [LMX adapter: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16494) · [des.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-217) · [LMX adapter: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_907770f0981a5656).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16511)

  Triple-DES key schedule (112-bit, encryption)

  **Result:** 0

  **Call shape [`mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16511):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set2key_enc(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-515)

  Source: [des.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-188) · [LMX adapter: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16494) · [des.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-201) · [LMX adapter: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_34586ce921fb7f56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16525)

  Triple-DES key schedule (168-bit, decryption)

  **Result:** 0

  **Call shape [`mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16525):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set3key_dec(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-579)

  Source: [des.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-236) · [LMX adapter: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16516) · [des.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-249) · [LMX adapter: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16516)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02c1e63c8fdb90f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16533)

  Triple-DES key schedule (168-bit, encryption)

  **Result:** 0

  **Call shape [`mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16533):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set3key_enc(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-565)

  Source: [des.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-220) · [LMX adapter: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16516) · [des.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-233) · [LMX adapter: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16516)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_229cbe434f3ec066).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16614)

  DES-CBC buffer encryption/decryption

  **Call shape [`mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16614):**

  ```lm2
  crypto\mbedtls\mbedtls_des_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Upon exit, the content of the IV is updated so that you can
  call the function same function again on the following
  block(s) of data and get the same result as if it was
  encrypted in one call. This allows a "streaming" usage.
  If on the other hand you need to retain the contents of the
  IV, you should either save it manually or use the cipher
  module instead.

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-626)

  Source: [des.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-271) · [LMX adapter: crypto.lm2:16598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16598) · [des.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-294) · [LMX adapter: crypto.lm2:16598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16598)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_009465f4070500e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16571)

  DES-ECB block encryption/decryption

  **Result:** 0 if successful

  **Call shape [`mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16571):**

  ```lm2
  crypto\mbedtls\mbedtls_des_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-594)

  Source: [des.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-252) · [LMX adapter: crypto.lm2:16560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16560) · [des.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-266) · [LMX adapter: crypto.lm2:16560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16560)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d81a5e1347a6a7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L23725)

  Clear DES context

  **Call shape [`mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L23725):**

  ```lm2
  crypto\mbedtls\mbedtls_des_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-270)

  Source: [des.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-80) · [LMX adapter: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23720) · [des.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-89) · [LMX adapter: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23720)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f4b3eb52fe7bb706).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731)

  Initialize DES context

  **Call shape [`mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731):**

  ```lm2
  crypto\mbedtls\mbedtls_des_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-265)

  Source: [des.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-69) · [LMX adapter: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23720) · [des.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-78) · [LMX adapter: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23720)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e29412e78e09478).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L10222)

  Check that key parity on the given key is odd.

  **Result:** 0 is parity was ok, 1 if parity was not correct.

  **Call shape [`mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L10222):**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_check_key_parity(input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DES keys are 56 bits long, but each byte is padded with
  a parity bit to allow verification.

  Check the given key's parity, returns 1 on failure, 0 on SUCCESS

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-324)

  Source: [des.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-321) · [des.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-127) · [LMX adapter: crypto.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6dab15e1dc48b479).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L10229)

  Check that key is not a weak or semi-weak DES key

  **Result:** 0 if no weak key was found, 1 if a weak key was identified.

  **Call shape [`mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L10229):**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_check_weak(input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-381)

  Source: [des.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-144) · [LMX adapter: crypto.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10215) · [des.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-156) · [LMX adapter: crypto.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bb7e243644fc8284).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L24671)

  Set key parity on the given key to odd.

  **Call shape [`mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L24671):**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_set_parity(input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DES keys are 56 bits long, but each byte is padded with
  a parity bit to allow verification.

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-312)

  Source: [des.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-113) · [LMX adapter: crypto.lm2:24666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24666) · [des.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-125) · [LMX adapter: crypto.lm2:24666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24666)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8645e35c3965a0e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10470)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10470):**

  ```lm2
  crypto\mbedtls\mbedtls_des_self_test(input_verbose)
  ```

  <a id="worked-capi_7e7511bfd0c09f6e"></a>
  **LMX example · `mbedtls_des_self_test`**

  Run the DES self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_des_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation:** [des.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-834)

  Source: [des.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-831) · [des.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-371) · [LMX adapter: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e7511bfd0c09f6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L22138)

  Internal function for key expansion. (Only exposed to allow overriding it, see MBEDTLS_DES_SETKEY_ALT)

  **Call shape [`mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L22138):**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey(input_SK input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-395)

  Source: [des.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-354) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22131) · [des.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-366) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac827f391b4c7af5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16585)

  DES key schedule (56-bit, decryption)

  **Result:** 0

  **Call shape [`mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16585):**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey_dec(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-474)

  Source: [des.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-173) · [LMX adapter: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16576) · [des.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-186) · [LMX adapter: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16576)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_89987a4d8ec29086).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16593)

  DES key schedule (56-bit, encryption)

  **Result:** 0

  **Call shape [`mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16593):**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey_enc(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: DES/3DES are considered weak ciphers and their use constitutes a
  security risk. We recommend considering stronger ciphers
  instead.

  </details>

  **C implementation:** [des.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=en#line-464)

  Source: [des.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-158) · [LMX adapter: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16576) · [des.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=en#line-171) · [LMX adapter: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16576)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a09e28d08e980d39).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`oid` is an ASN.1 object identifier; `cipher_alg` receives the corresponding mbedtls_cipher_type_t.

- [`crypto\mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13534)

  Translate encryption algorithm OID into cipher_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13534):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_cipher_alg(input_oid input_cipher_alg)
  ```

  <a id="worked-capi_13cf316e51bfea61"></a>
  **LMX example · `mbedtls_oid_get_cipher_alg`**

  Check whether `mbedtls_oid_get_cipher_alg` succeeded.

  ```lm2
  int:
      status := crypto\mbedtls\mbedtls_oid_get_cipher_alg(oid cipher_alg)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **Macro-generated implementation:** [oid.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-705) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-697) · [LMX adapter: crypto.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13525) · [oid.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-705) · [LMX adapter: crypto.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_13cf316e51bfea61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
