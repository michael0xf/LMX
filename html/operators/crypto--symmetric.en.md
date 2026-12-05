# Symmetric ciphers

Symmetric ciphers — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Symmetric encryption uses a shared secret key. Select an algorithm and mode, prepare the key and IV or nonce, then process data. Streaming variants accept chunks; finalization completes the selected mode’s state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Encryption, hashing, key exchange and digital signatures. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L105) | Additional APR services: encoding, containers, XML and data access. |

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

- [`crypto\crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L27562)
- [`crypto\crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L27563)
- [`crypto\crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L27564)
- [`crypto\crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L27565)
- [`crypto\crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L27587)
- [`crypto\crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27588)
- [`crypto\crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27589)
- [`crypto\crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27590)
- [`crypto\crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27591)
- [`crypto\crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L28055)
- [`crypto\crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L28056)
- [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28057)
- [`crypto\crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28058)
- [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28059)
- [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28060)
- [`crypto\crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28061)
- [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28062)
- [`crypto\crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28063)
- [`crypto\crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28064)
- [`crypto\crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28065)
- [`crypto\crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28066)
- [`crypto\crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28067)
- [`crypto\crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28068)
- [`crypto\crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L28093)
- [`crypto\crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28094)
- [`crypto\crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28095)
- [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28096)
- [`crypto\crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28097)
- [`crypto\crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28098)
- [`crypto\crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28099)
- [`crypto\mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L28251) — This function encrypts or decrypts data with ChaCha20 and the given key and nonce.
- [`crypto\mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L28252) — This function releases and clears the specified ChaCha20 context.
- [`crypto\mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L28253) — This function initializes the specified ChaCha20 context.
- [`crypto\mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28254) — The ChaCha20 checkup routine.
- [`crypto\mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L28255) — This function sets the encryption/decryption key.
- [`crypto\mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28256) — This function sets the nonce and initial counter value.
- [`crypto\mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L28257) — This function encrypts or decrypts data.

### Salsa20 and XSalsa20

Stream operations produce keystream bytes or apply them to data with XOR.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `n`, `ic` | The key is 32 bytes. A Salsa20 nonce is 8 bytes and XSalsa20 is 24; ic is the initial 64-bit number of a 64-byte block. |
| `m`, `mlen`, `c`, `clen` | Xor reads m and writes the same number of bytes to c; stream without xor writes clen keystream bytes. |
| Core: `in`, `out`, `c` | Core takes in[16] and optional constant c[16]; out is 64 bytes for Salsa20 and 32 for HSalsa20. NULL c selects the standard constant. |

- [`crypto\crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L27592)
- [`crypto\crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27593)
- [`crypto\crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27594)
- [`crypto\crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27595)
- [`crypto\crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27596)
- [`crypto\crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L27620)
- [`crypto\crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L27621)
- [`crypto\crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27622)
- [`crypto\crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27623)
- [`crypto\crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27624)
- [`crypto\crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27625)
- [`crypto\crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L27626)
- [`crypto\crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27627)
- [`crypto\crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27628)
- [`crypto\crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27629)
- [`crypto\crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27630)
- [`crypto\crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27631)
- [`crypto\crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27632)
- [`crypto\crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27633)
- [`crypto\crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27634)
- [`crypto\crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L28074)
- [`crypto\crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L28075)
- [`crypto\crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28076)
- [`crypto\crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28077)
- [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28078)
- [`crypto\crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28079)
- [`crypto\crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28080)
- [`crypto\crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L28081)
- [`crypto\crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28082)
- [`crypto\crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28083)
- [`crypto\crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28084)
- [`crypto\crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28085)
- [`crypto\crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28086)
- [`crypto\crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28087)
- [`crypto\crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28088)
- [`crypto\crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28089)
- [`crypto\crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28090)
- [`crypto\crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28091)
- [`crypto\crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28092)
- [`crypto\crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L28101)
- [`crypto\crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28102)
- [`crypto\crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28103)
- [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28104)
- [`crypto\crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28105)
- [`crypto\crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28106)
- [`crypto\crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28107)

### IP-address encryption

This family transforms addresses with a selected key; variants differ in input format and additional parameters.

| Arguments | Purpose and use |
| --- | --- |
| `in`, `out` | In contains a binary IP address or ciphertext; out receives the transformed representation. Encrypt/decrypt selects the direction. |
| `k`, `t` | K is the selected IPcrypt variant’s key; ND/NDX encrypt also takes a tweak t. Corresponding size functions define key/input/output/tweak sizes. |

- [`crypto\crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27715)
- [`crypto\crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27716)
- [`crypto\crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27717)
- [`crypto\crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27718)
- [`crypto\crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27719)
- [`crypto\crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27720)
- [`crypto\crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27721)
- [`crypto\crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27722)
- [`crypto\crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27723)
- [`crypto\crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27724)
- [`crypto\crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27725)
- [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27726)
- [`crypto\crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27727)
- [`crypto\crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27728)
- [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27729)
- [`crypto\crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27730)
- [`crypto\crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27731)
- [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27732)
- [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27733)
- [`crypto\crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27734)
- [`crypto\crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27735)
- [`crypto\crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27736)
- [`crypto\crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27737)
- [`crypto\crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27738)

### Keystream generation

Functions produce a byte stream or combine it with a message using XOR.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `n` | Key and nonce of the selected libsodium stream primitive; keybytes and noncebytes return their sizes. |
| `c`, `clen`, `m`, `mlen` | Crypto_stream writes clen keystream bytes to c; crypto_stream_xor reads m and writes mlen transformed bytes to c. |

- [`crypto\crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L28054)
- [`crypto\crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28069)
- [`crypto\crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28070)
- [`crypto\crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28071)
- [`crypto\crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28072)
- [`crypto\crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28073)
- [`crypto\crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28100)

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

- [`crypto\mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28164) — This function performs an AES-CBC encryption or decryption operation on full blocks.
- [`crypto\mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L28165) — This function performs an AES-CFB128 encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L28166) — This function performs an AES-CFB8 encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L28167) — This function performs an AES-CTR encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28168) — This function performs an AES single-block encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L28169) — This function performs an AES-OFB (Output Feedback Mode) encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L28170) — This function performs an AES-XTS encryption or decryption operation for an entire XTS data unit.
- [`crypto\mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L28171) — This function releases and clears the specified AES context.
- [`crypto\mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L28172) — This function initializes the specified AES context.
- [`crypto\mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28173)
- [`crypto\mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28174) — This function sets the decryption key.
- [`crypto\mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28175) — This function sets the encryption key.
- [`crypto\mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L28176) — This function releases and clears the specified AES XTS context.
- [`crypto\mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L28177) — This function initializes the specified AES XTS context.
- [`crypto\mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28178) — This function prepares an XTS context for decryption and sets the decryption key.
- [`crypto\mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28179) — This function prepares an XTS context for encryption and sets the encryption key.
- [`crypto\mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28488) — Internal AES block decryption function.
- [`crypto\mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28489) — Internal AES block encryption function.
- [`crypto\runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L28961)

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

- [`crypto\mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28180) — This function performs an ARIA-CBC encryption or decryption operation on full blocks.
- [`crypto\mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L28181) — This function performs an ARIA-CFB128 encryption or decryption operation.
- [`crypto\mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L28182) — This function performs an ARIA-CTR encryption or decryption operation.
- [`crypto\mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28183) — This function performs an ARIA single-block encryption or decryption operation.
- [`crypto\mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L28184) — This function releases and clears the specified ARIA context.
- [`crypto\mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L28185) — This function initializes the specified ARIA context.
- [`crypto\mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28186)
- [`crypto\mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28187) — This function sets the decryption key.
- [`crypto\mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28188) — This function sets the encryption key.
- [`crypto\mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L28296) — This function returns a non-zero value if the IV size for the given cipher is variable.
- [`crypto\mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28297) — This function returns a non-zero value if the key length for the given cipher is variable.

### Camellia

After key setup, the selected mode processes message blocks.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `keybits` | The Camellia context is prepared with a key: keybits is 128, 192 or 256 bits.  |
| `mode`, `input`, `output`, `length` | Mode selects encrypt/decrypt. ECB reads and writes 16 bytes; CBC takes a length divisible by 16. Stream modes specify byte length. |
| `iv`, `iv_off` | IV contains 16 bytes; modes with iv_off retain its 0…15 position and updated IV between message chunks. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR uses two 16-byte working buffers and an offset from 0 to 15. Start the first call with nc_off = 0; retain all three values for continuation. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28229) — Perform a CAMELLIA-CBC buffer encryption/decryption operation.
- [`crypto\mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L28230) — Perform a CAMELLIA-CFB128 buffer encryption/decryption operation.
- [`crypto\mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L28231) — Perform a CAMELLIA-CTR buffer encryption/decryption operation.
- [`crypto\mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28232) — Perform a CAMELLIA-ECB block encryption/decryption operation.
- [`crypto\mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L28233) — Clear a CAMELLIA context.
- [`crypto\mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L28234) — Initialize a CAMELLIA context.
- [`crypto\mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28235)
- [`crypto\mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28236) — Perform a CAMELLIA key schedule operation for decryption.
- [`crypto\mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28237) — Perform a CAMELLIA key schedule operation for encryption.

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

- [`crypto\mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28270) — This function checks the tag for AEAD ciphers.
- [`crypto\mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L28276) — The generic all-in-one encryption/decryption function, for all ciphers except AEAD constructs.
- [`crypto\mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28277) — The generic cipher finalization function.
- [`crypto\mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L28278) — The generic cipher finalization function.
- [`crypto\mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L28279) — This function frees and clears the cipher-specific context of ctx.
- [`crypto\mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L28280) — This function returns the block size of the given cipher in bytes.
- [`crypto\mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L28281) — This function returns the mode of operation for the cipher.
- [`crypto\mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L28282) — This function returns the size of the IV or nonce of the cipher, in Bytes.
- [`crypto\mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28283) — This function returns the key length of the cipher.
- [`crypto\mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L28284) — This function returns the name of the given cipher as a string.
- [`crypto\mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L28285) — This function returns the operation of the given cipher.
- [`crypto\mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28286) — This function returns the type of the given cipher.
- [`crypto\mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L28287) — This function retrieves the cipher-information structure associated with the given cipher name.
- [`crypto\mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28288) — This function retrieves the cipher-information structure associated with the given cipher type.
- [`crypto\mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L28289) — This function retrieves the cipher-information structure associated with the given cipher ID, key size and mode.
- [`crypto\mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L28290) — This function returns the block size of the given cipher info structure in bytes.
- [`crypto\mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L28291) — This function returns the size of the IV or nonce for the cipher info structure, in bytes.
- [`crypto\mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28292) — Retrieve the key size for a cipher info structure.
- [`crypto\mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L28293) — Retrieve the operation mode for a cipher info structure.
- [`crypto\mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L28294) — Retrieve the human-readable name for a cipher info structure.
- [`crypto\mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28295) — Retrieve the identifier for a cipher info structure.
- [`crypto\mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L28298) — This function initializes a ctx as NONE.
- [`crypto\mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L28299) — This function retrieves the list of ciphers supported by the generic cipher module.
- [`crypto\mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L28300) — This function resets the cipher state.
- [`crypto\mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L28301)
- [`crypto\mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L28302) — This function sets the padding mode, for cipher modes that use padding.
- [`crypto\mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L28303) — This function sets the key to use with the given context.
- [`crypto\mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28304) — This function prepares a cipher context for use with the given cipher primitive.
- [`crypto\mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L28305)
- [`crypto\mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L28306) — The generic cipher update function.
- [`crypto\mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L28307) — This function adds additional data for AEAD ciphers.
- [`crypto\mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28308) — This function writes a tag for AEAD ciphers.
- [`crypto\psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L28830) — Tell if PSA is ready for this cipher.
- [`crypto\psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28832) — Abort a cipher operation.
- [`crypto\psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28833) — Decrypt a message using a symmetric cipher.
- [`crypto\psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28834) — Set the key for a multipart symmetric decryption operation.
- [`crypto\psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28835) — Encrypt a message using a symmetric cipher.
- [`crypto\psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28836) — Set the key for a multipart symmetric encryption operation.
- [`crypto\psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28837) — Finish encrypting or decrypting a message in a cipher operation.
- [`crypto\psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L28838) — Generate an IV for a symmetric encryption operation.
- [`crypto\psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28839)
- [`crypto\psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L28840) — Set the IV for a symmetric encryption or decryption operation.
- [`crypto\psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L28841) — Encrypt or decrypt a message fragment in an active cipher operation.
- [`crypto\crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L27490) — Clean encryption / decryption context.
- [`crypto\crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27491) — Decrypt data provided by in, write it to out.
- [`crypto\crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L27492) — Decrypt final data block, write it to out.
- [`crypto\crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L27493) — Initialise a context for decrypting arbitrary data using the given key.
- [`crypto\crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27494) — Encrypt data provided by in, write it to out.
- [`crypto\crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L27495) — Encrypt final data block, write it to out.
- [`crypto\crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L27496) — Initialise a context for encrypting arbitrary data using the given key.

### DES and Triple DES

This family contains key setup, key-property checks and block processing.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key` | DES uses key[8], 2-key Triple DES uses key[16], and 3-key uses key[24]. Setkey prepares a context for encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB processes 8 bytes; CBC takes a length divisible by 8 and a mutable IV[8]. Mode selects the direction. |
| `SK`, `verbose` | Low-level setkey writes the schedule to SK; verbose enables detailed self-test output. |

- [`crypto\mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28326) — 3DES-CBC buffer encryption/decryption
- [`crypto\mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28327) — 3DES-ECB block encryption/decryption
- [`crypto\mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L28328)
- [`crypto\mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L28329)
- [`crypto\mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28330) — Triple-DES key schedule (112-bit, decryption)
- [`crypto\mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28331) — Triple-DES key schedule (112-bit, encryption)
- [`crypto\mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28332) — Triple-DES key schedule (168-bit, decryption)
- [`crypto\mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28333) — Triple-DES key schedule (168-bit, encryption)
- [`crypto\mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28334) — DES-CBC buffer encryption/decryption
- [`crypto\mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28335) — DES-ECB block encryption/decryption
- [`crypto\mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L28336)
- [`crypto\mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L28337)
- [`crypto\mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L28338) — Check that key parity on the given key is odd.
- [`crypto\mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L28339) — Check that key is not a weak or semi-weak DES key
- [`crypto\mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L28340) — Set key parity on the given key to odd.
- [`crypto\mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28341)
- [`crypto\mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L28342)
- [`crypto\mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28343) — DES key schedule (56-bit, decryption)
- [`crypto\mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28344) — DES key schedule (56-bit, encryption)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`oid` is an ASN.1 object identifier; `cipher_alg` receives the corresponding mbedtls_cipher_type_t.

- [`crypto\mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28607) — Translate encryption algorithm OID into cipher_type

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
