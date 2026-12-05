# Symmetric ciphers

Symmetric ciphers — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Symmetric encryption uses a shared secret key. Select an algorithm and mode, prepare the key and IV or nonce, then process data. Streaming variants accept chunks; finalization completes the selected mode’s state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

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

- [`crypto\crypto_chacha20_djb`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L760)
- [`crypto\crypto_chacha20_h`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L777)
- [`crypto\crypto_chacha20_ietf`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L791)
- [`crypto\crypto_chacha20_x`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L808)
- [`crypto\crypto_core_hchacha20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7534)
- [`crypto\crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4166)
- [`crypto\crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4172)
- [`crypto\crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4178)
- [`crypto\crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4184)
- [`crypto\crypto_stream_chacha20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10447)
- [`crypto\crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10462)
- [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5468)
- [`crypto\crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10477)
- [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5474)
- [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5480)
- [`crypto\crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10489)
- [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10505)
- [`crypto\crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5486)
- [`crypto\crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10522)
- [`crypto\crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5492)
- [`crypto\crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5498)
- [`crypto\crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10534)
- [`crypto\crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10550)
- [`crypto\crypto_stream_xchacha20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10736)
- [`crypto\crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5576)
- [`crypto\crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10751)
- [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5582)
- [`crypto\crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5588)
- [`crypto\crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10763)
- [`crypto\crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10779)
- [`crypto\mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10701) — This function encrypts or decrypts data with ChaCha20 and the given key and nonce.
- [`crypto\mbedtls_chacha20_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10718) — This function releases and clears the specified ChaCha20 context.
- [`crypto\mbedtls_chacha20_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10730) — This function initializes the specified ChaCha20 context.
- [`crypto\mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9170) — The ChaCha20 checkup routine.
- [`crypto\mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10742) — This function sets the encryption/decryption key.
- [`crypto\mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10755) — This function sets the nonce and initial counter value.
- [`crypto\mbedtls_chacha20_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10769) — This function encrypts or decrypts data.

### Salsa20 and XSalsa20

Stream operations produce keystream bytes or apply them to data with XOR.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `n`, `ic` | The key is 32 bytes. A Salsa20 nonce is 8 bytes and XSalsa20 is 24; ic is the initial 64-bit number of a 64-byte block. |
| `m`, `mlen`, `c`, `clen` | Xor reads m and writes the same number of bytes to c; stream without xor writes clen keystream bytes. |
| Core: `in`, `out`, `c` | Core takes in[16] and optional constant c[16]; out is 64 bytes for Salsa20 and 32 for HSalsa20. NULL c selects the standard constant. |

- [`crypto\crypto_core_hsalsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7549)
- [`crypto\crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4190)
- [`crypto\crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4196)
- [`crypto\crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4202)
- [`crypto\crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4208)
- [`crypto\crypto_core_salsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7801)
- [`crypto\crypto_core_salsa2012`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7816)
- [`crypto\crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4244)
- [`crypto\crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4250)
- [`crypto\crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4256)
- [`crypto\crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4262)
- [`crypto\crypto_core_salsa208`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7831)
- [`crypto\crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4268)
- [`crypto\crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4274)
- [`crypto\crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4280)
- [`crypto\crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4286)
- [`crypto\crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4292)
- [`crypto\crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4298)
- [`crypto\crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4304)
- [`crypto\crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4310)
- [`crypto\crypto_stream_salsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10590)
- [`crypto\crypto_stream_salsa2012`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10605)
- [`crypto\crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5522)
- [`crypto\crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10620)
- [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5528)
- [`crypto\crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5534)
- [`crypto\crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10632)
- [`crypto\crypto_stream_salsa208`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10648)
- [`crypto\crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5540)
- [`crypto\crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10663)
- [`crypto\crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5546)
- [`crypto\crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5552)
- [`crypto\crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10675)
- [`crypto\crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5558)
- [`crypto\crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10691)
- [`crypto\crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5564)
- [`crypto\crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5570)
- [`crypto\crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10703)
- [`crypto\crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10719)
- [`crypto\crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10812)
- [`crypto\crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5594)
- [`crypto\crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10827)
- [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5600)
- [`crypto\crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5606)
- [`crypto\crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10839)
- [`crypto\crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10855)

### IP-address encryption

This family transforms addresses with a selected key; variants differ in input format and additional parameters.

| Arguments | Purpose and use |
| --- | --- |
| `in`, `out` | In contains a binary IP address or ciphertext; out receives the transformed representation. Encrypt/decrypt selects the direction. |
| `k`, `t` | K is the selected IPcrypt variant’s key; ND/NDX encrypt also takes a tweak t. Corresponding size functions define key/input/output/tweak sizes. |

- [`crypto\crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4466)
- [`crypto\crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8274)
- [`crypto\crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8288)
- [`crypto\crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4472)
- [`crypto\crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8302)
- [`crypto\crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8314)
- [`crypto\crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8328)
- [`crypto\crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4478)
- [`crypto\crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4484)
- [`crypto\crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8343)
- [`crypto\crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4490)
- [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4496)
- [`crypto\crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8355)
- [`crypto\crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8369)
- [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4502)
- [`crypto\crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4508)
- [`crypto\crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8384)
- [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4514)
- [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4520)
- [`crypto\crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4526)
- [`crypto\crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8396)
- [`crypto\crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8410)
- [`crypto\crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4532)
- [`crypto\crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8424)

### Keystream generation

Functions produce a byte stream or combine it with a message using XOR.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `n` | Key and nonce of the selected libsodium stream primitive; keybytes and noncebytes return their sizes. |
| `c`, `clen`, `m`, `mlen` | Crypto_stream writes clen keystream bytes to c; crypto_stream_xor reads m and writes mlen transformed bytes to c. |

- [`crypto\crypto_stream`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10432)
- [`crypto\crypto_stream_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5504)
- [`crypto\crypto_stream_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10567)
- [`crypto\crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5510)
- [`crypto\crypto_stream_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5516)
- [`crypto\crypto_stream_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10579)
- [`crypto\crypto_stream_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10796)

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

- [`crypto\mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9464) — This function performs an AES-CBC encryption or decryption operation on full blocks.
- [`crypto\mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9481) — This function performs an AES-CFB128 encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9499) — This function performs an AES-CFB8 encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9516) — This function performs an AES-CTR encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9534) — This function performs an AES single-block encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9549) — This function performs an AES-OFB (Output Feedback Mode) encryption or decryption operation.
- [`crypto\mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9566) — This function performs an AES-XTS encryption or decryption operation for an entire XTS data unit.
- [`crypto\mbedtls_aes_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9583) — This function releases and clears the specified AES context.
- [`crypto\mbedtls_aes_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9595) — This function initializes the specified AES context.
- [`crypto\mbedtls_aes_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9607)
- [`crypto\mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9619) — This function sets the decryption key.
- [`crypto\mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9633) — This function sets the encryption key.
- [`crypto\mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9647) — This function releases and clears the specified AES XTS context.
- [`crypto\mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9659) — This function initializes the specified AES XTS context.
- [`crypto\mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9671) — This function prepares an XTS context for decryption and sets the decryption key.
- [`crypto\mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9685) — This function prepares an XTS context for encryption and sets the encryption key.
- [`crypto\mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14004) — Internal AES block decryption function.
- [`crypto\mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14018) — Internal AES block encryption function.
- [`crypto\sodium_runtime_has_aesni`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5715)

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

- [`crypto\mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9699) — This function performs an ARIA-CBC encryption or decryption operation on full blocks.
- [`crypto\mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9716) — This function performs an ARIA-CFB128 encryption or decryption operation.
- [`crypto\mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9734) — This function performs an ARIA-CTR encryption or decryption operation.
- [`crypto\mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9752) — This function performs an ARIA single-block encryption or decryption operation.
- [`crypto\mbedtls_aria_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9766) — This function releases and clears the specified ARIA context.
- [`crypto\mbedtls_aria_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9778) — This function initializes the specified ARIA context.
- [`crypto\mbedtls_aria_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9138)
- [`crypto\mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9790) — This function sets the decryption key.
- [`crypto\mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9804) — This function sets the encryption key.
- [`crypto\mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11296) — This function returns a non-zero value if the IV size for the given cipher is variable.
- [`crypto\mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11308) — This function returns a non-zero value if the key length for the given cipher is variable.

### Camellia

After key setup, the selected mode processes message blocks.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `keybits` | The Camellia context is prepared with a key: keybits is 128, 192 or 256 bits.  |
| `mode`, `input`, `output`, `length` | Mode selects encrypt/decrypt. ECB reads and writes 16 bytes; CBC takes a length divisible by 16. Stream modes specify byte length. |
| `iv`, `iv_off` | IV contains 16 bytes; modes with iv_off retain its 0…15 position and updated IV between message chunks. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR uses two 16-byte working buffers and an offset from 0 to 15. Start the first call with nc_off = 0; retain all three values for continuation. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10383) — Perform a CAMELLIA-CBC buffer encryption/decryption operation.
- [`crypto\mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10400) — Perform a CAMELLIA-CFB128 buffer encryption/decryption operation.
- [`crypto\mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10418) — Perform a CAMELLIA-CTR buffer encryption/decryption operation.
- [`crypto\mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10436) — Perform a CAMELLIA-ECB block encryption/decryption operation.
- [`crypto\mbedtls_camellia_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10451) — Clear a CAMELLIA context.
- [`crypto\mbedtls_camellia_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10463) — Initialize a CAMELLIA context.
- [`crypto\mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9154)
- [`crypto\mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10475) — Perform a CAMELLIA key schedule operation for decryption.
- [`crypto\mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10489) — Perform a CAMELLIA key schedule operation for encryption.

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

- [`crypto\mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10959) — This function checks the tag for AEAD ciphers.
- [`crypto\mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11043) — The generic all-in-one encryption/decryption function, for all ciphers except AEAD constructs.
- [`crypto\mbedtls_cipher_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11061) — The generic cipher finalization function.
- [`crypto\mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11075) — The generic cipher finalization function.
- [`crypto\mbedtls_cipher_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11090) — This function frees and clears the cipher-specific context of ctx.
- [`crypto\mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11102) — This function returns the block size of the given cipher in bytes.
- [`crypto\mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11114) — This function returns the mode of operation for the cipher.
- [`crypto\mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11126) — This function returns the size of the IV or nonce of the cipher, in Bytes.
- [`crypto\mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11138) — This function returns the key length of the cipher.
- [`crypto\mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11150) — This function returns the name of the given cipher as a string.
- [`crypto\mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11162) — This function returns the operation of the given cipher.
- [`crypto\mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11174) — This function returns the type of the given cipher.
- [`crypto\mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11186) — This function retrieves the cipher-information structure associated with the given cipher name.
- [`crypto\mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11198) — This function retrieves the cipher-information structure associated with the given cipher type.
- [`crypto\mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11210) — This function retrieves the cipher-information structure associated with the given cipher ID, key size and mode.
- [`crypto\mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11224) — This function returns the block size of the given cipher info structure in bytes.
- [`crypto\mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11236) — This function returns the size of the IV or nonce for the cipher info structure, in bytes.
- [`crypto\mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11248) — Retrieve the key size for a cipher info structure.
- [`crypto\mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11260) — Retrieve the operation mode for a cipher info structure.
- [`crypto\mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11272) — Retrieve the human-readable name for a cipher info structure.
- [`crypto\mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11284) — Retrieve the identifier for a cipher info structure.
- [`crypto\mbedtls_cipher_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11320) — This function initializes a ctx as NONE.
- [`crypto\mbedtls_cipher_list`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11332) — This function retrieves the list of ciphers supported by the generic cipher module.
- [`crypto\mbedtls_cipher_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11343) — This function resets the cipher state.
- [`crypto\mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11355)
- [`crypto\mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11369) — This function sets the padding mode, for cipher modes that use padding.
- [`crypto\mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11382) — This function sets the key to use with the given context.
- [`crypto\mbedtls_cipher_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11397) — This function prepares a cipher context for use with the given cipher primitive.
- [`crypto\mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11410)
- [`crypto\mbedtls_cipher_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11424) — The generic cipher update function.
- [`crypto\mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11440) — This function adds additional data for AEAD ciphers.
- [`crypto\mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11454) — This function writes a tag for AEAD ciphers.
- [`crypto\psa_can_do_cipher`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21721) — Tell if PSA is ready for this cipher.
- [`crypto\psa_cipher_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21746) — Abort a cipher operation.
- [`crypto\psa_cipher_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21758) — Decrypt a message using a symmetric cipher.
- [`crypto\psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21776) — Set the key for a multipart symmetric decryption operation.
- [`crypto\psa_cipher_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21790) — Encrypt a message using a symmetric cipher.
- [`crypto\psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21808) — Set the key for a multipart symmetric encryption operation.
- [`crypto\psa_cipher_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21822) — Finish encrypting or decrypting a message in a cipher operation.
- [`crypto\psa_cipher_generate_iv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21837) — Generate an IV for a symmetric encryption operation.
- [`crypto\psa_cipher_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21852)
- [`crypto\psa_cipher_set_iv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21863) — Set the IV for a symmetric encryption or decryption operation.
- [`crypto\psa_cipher_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21877) — Encrypt or decrypt a message fragment in an active cipher operation.
- [`crypto\apr_crypto_block_cleanup`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3750) — Clean encryption / decryption context.
- [`crypto\apr_crypto_block_decrypt`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3762) — Decrypt data provided by in, write it to out.
- [`crypto\apr_crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3778) — Decrypt final data block, write it to out.
- [`crypto\apr_crypto_block_decrypt_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3792) — Initialise a context for decrypting arbitrary data using the given key.
- [`crypto\apr_crypto_block_encrypt`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3808) — Encrypt data provided by in, write it to out.
- [`crypto\apr_crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3824) — Encrypt final data block, write it to out.
- [`crypto\apr_crypto_block_encrypt_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3838) — Initialise a context for encrypting arbitrary data using the given key.

### DES and Triple DES

This family contains key setup, key-property checks and block processing.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key` | DES uses key[8], 2-key Triple DES uses key[16], and 3-key uses key[24]. Setkey prepares a context for encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB processes 8 bytes; CBC takes a length divisible by 8 and a mutable IV[8]. Mode selects the direction. |
| `SK`, `verbose` | Low-level setkey writes the schedule to SK; verbose enables detailed self-test output. |

- [`crypto\mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11658) — 3DES-CBC buffer encryption/decryption
- [`crypto\mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11675) — 3DES-ECB block encryption/decryption
- [`crypto\mbedtls_des3_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11689)
- [`crypto\mbedtls_des3_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11701)
- [`crypto\mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11713) — Triple-DES key schedule (112-bit, decryption)
- [`crypto\mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11726) — Triple-DES key schedule (112-bit, encryption)
- [`crypto\mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11739) — Triple-DES key schedule (168-bit, decryption)
- [`crypto\mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11752) — Triple-DES key schedule (168-bit, encryption)
- [`crypto\mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11765) — DES-CBC buffer encryption/decryption
- [`crypto\mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11782) — DES-ECB block encryption/decryption
- [`crypto\mbedtls_des_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11796)
- [`crypto\mbedtls_des_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11808)
- [`crypto\mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11820) — Check that key parity on the given key is odd.
- [`crypto\mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11832) — Check that key is not a weak or semi-weak DES key
- [`crypto\mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11844) — Set key parity on the given key to odd.
- [`crypto\mbedtls_des_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11856)
- [`crypto\mbedtls_des_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11868)
- [`crypto\mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11881) — DES key schedule (56-bit, decryption)
- [`crypto\mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11894) — DES key schedule (56-bit, encryption)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`oid` is an ASN.1 object identifier; `cipher_alg` receives the corresponding mbedtls_cipher_type_t.

- [`crypto\mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15667) — Translate encryption algorithm OID into cipher_type

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
