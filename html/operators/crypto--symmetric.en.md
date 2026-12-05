# Symmetric ciphers

Symmetric ciphers — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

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

- `crypto\crypto_chacha20_djb`
- `crypto\crypto_chacha20_h`
- `crypto\crypto_chacha20_ietf`
- `crypto\crypto_chacha20_x`
- `crypto\crypto_core_hchacha20`
- `crypto\crypto_core_hchacha20_constbytes`
- `crypto\crypto_core_hchacha20_inputbytes`
- `crypto\crypto_core_hchacha20_keybytes`
- `crypto\crypto_core_hchacha20_outputbytes`
- `crypto\crypto_stream_chacha20`
- `crypto\crypto_stream_chacha20_ietf`
- `crypto\crypto_stream_chacha20_ietf_keybytes`
- `crypto\crypto_stream_chacha20_ietf_keygen`
- `crypto\crypto_stream_chacha20_ietf_messagebytes_max`
- `crypto\crypto_stream_chacha20_ietf_noncebytes`
- `crypto\crypto_stream_chacha20_ietf_xor`
- `crypto\crypto_stream_chacha20_ietf_xor_ic`
- `crypto\crypto_stream_chacha20_keybytes`
- `crypto\crypto_stream_chacha20_keygen`
- `crypto\crypto_stream_chacha20_messagebytes_max`
- `crypto\crypto_stream_chacha20_noncebytes`
- `crypto\crypto_stream_chacha20_xor`
- `crypto\crypto_stream_chacha20_xor_ic`
- `crypto\crypto_stream_xchacha20`
- `crypto\crypto_stream_xchacha20_keybytes`
- `crypto\crypto_stream_xchacha20_keygen`
- `crypto\crypto_stream_xchacha20_messagebytes_max`
- `crypto\crypto_stream_xchacha20_noncebytes`
- `crypto\crypto_stream_xchacha20_xor`
- `crypto\crypto_stream_xchacha20_xor_ic`
- `crypto\mbedtls_chacha20_crypt` — This function encrypts or decrypts data with ChaCha20 and the given key and nonce.
- `crypto\mbedtls_chacha20_free` — This function releases and clears the specified ChaCha20 context.
- `crypto\mbedtls_chacha20_init` — This function initializes the specified ChaCha20 context.
- `crypto\mbedtls_chacha20_self_test` — The ChaCha20 checkup routine.
- `crypto\mbedtls_chacha20_setkey` — This function sets the encryption/decryption key.
- `crypto\mbedtls_chacha20_starts` — This function sets the nonce and initial counter value.
- `crypto\mbedtls_chacha20_update` — This function encrypts or decrypts data.

### Salsa20 and XSalsa20

Stream operations produce keystream bytes or apply them to data with XOR.

- `crypto\crypto_core_hsalsa20`
- `crypto\crypto_core_hsalsa20_constbytes`
- `crypto\crypto_core_hsalsa20_inputbytes`
- `crypto\crypto_core_hsalsa20_keybytes`
- `crypto\crypto_core_hsalsa20_outputbytes`
- `crypto\crypto_core_salsa20`
- `crypto\crypto_core_salsa2012`
- `crypto\crypto_core_salsa2012_constbytes`
- `crypto\crypto_core_salsa2012_inputbytes`
- `crypto\crypto_core_salsa2012_keybytes`
- `crypto\crypto_core_salsa2012_outputbytes`
- `crypto\crypto_core_salsa208`
- `crypto\crypto_core_salsa208_constbytes`
- `crypto\crypto_core_salsa208_inputbytes`
- `crypto\crypto_core_salsa208_keybytes`
- `crypto\crypto_core_salsa208_outputbytes`
- `crypto\crypto_core_salsa20_constbytes`
- `crypto\crypto_core_salsa20_inputbytes`
- `crypto\crypto_core_salsa20_keybytes`
- `crypto\crypto_core_salsa20_outputbytes`
- `crypto\crypto_stream_salsa20`
- `crypto\crypto_stream_salsa2012`
- `crypto\crypto_stream_salsa2012_keybytes`
- `crypto\crypto_stream_salsa2012_keygen`
- `crypto\crypto_stream_salsa2012_messagebytes_max`
- `crypto\crypto_stream_salsa2012_noncebytes`
- `crypto\crypto_stream_salsa2012_xor`
- `crypto\crypto_stream_salsa208`
- `crypto\crypto_stream_salsa208_keybytes`
- `crypto\crypto_stream_salsa208_keygen`
- `crypto\crypto_stream_salsa208_messagebytes_max`
- `crypto\crypto_stream_salsa208_noncebytes`
- `crypto\crypto_stream_salsa208_xor`
- `crypto\crypto_stream_salsa20_keybytes`
- `crypto\crypto_stream_salsa20_keygen`
- `crypto\crypto_stream_salsa20_messagebytes_max`
- `crypto\crypto_stream_salsa20_noncebytes`
- `crypto\crypto_stream_salsa20_xor`
- `crypto\crypto_stream_salsa20_xor_ic`
- `crypto\crypto_stream_xsalsa20`
- `crypto\crypto_stream_xsalsa20_keybytes`
- `crypto\crypto_stream_xsalsa20_keygen`
- `crypto\crypto_stream_xsalsa20_messagebytes_max`
- `crypto\crypto_stream_xsalsa20_noncebytes`
- `crypto\crypto_stream_xsalsa20_xor`
- `crypto\crypto_stream_xsalsa20_xor_ic`

### IP-address encryption

This family transforms addresses with a selected key; variants differ in input format and additional parameters.

- `crypto\crypto_ipcrypt_bytes`
- `crypto\crypto_ipcrypt_decrypt`
- `crypto\crypto_ipcrypt_encrypt`
- `crypto\crypto_ipcrypt_keybytes`
- `crypto\crypto_ipcrypt_keygen`
- `crypto\crypto_ipcrypt_nd_decrypt`
- `crypto\crypto_ipcrypt_nd_encrypt`
- `crypto\crypto_ipcrypt_nd_inputbytes`
- `crypto\crypto_ipcrypt_nd_keybytes`
- `crypto\crypto_ipcrypt_nd_keygen`
- `crypto\crypto_ipcrypt_nd_outputbytes`
- `crypto\crypto_ipcrypt_nd_tweakbytes`
- `crypto\crypto_ipcrypt_ndx_decrypt`
- `crypto\crypto_ipcrypt_ndx_encrypt`
- `crypto\crypto_ipcrypt_ndx_inputbytes`
- `crypto\crypto_ipcrypt_ndx_keybytes`
- `crypto\crypto_ipcrypt_ndx_keygen`
- `crypto\crypto_ipcrypt_ndx_outputbytes`
- `crypto\crypto_ipcrypt_ndx_tweakbytes`
- `crypto\crypto_ipcrypt_pfx_bytes`
- `crypto\crypto_ipcrypt_pfx_decrypt`
- `crypto\crypto_ipcrypt_pfx_encrypt`
- `crypto\crypto_ipcrypt_pfx_keybytes`
- `crypto\crypto_ipcrypt_pfx_keygen`

### Keystream generation

Functions produce a byte stream or combine it with a message using XOR.

- `crypto\crypto_stream`
- `crypto\crypto_stream_keybytes`
- `crypto\crypto_stream_keygen`
- `crypto\crypto_stream_messagebytes_max`
- `crypto\crypto_stream_noncebytes`
- `crypto\crypto_stream_primitive`
- `crypto\crypto_stream_xor`

### AES and block-cipher modes

The mode defines block processing, the IV and state between message chunks.

- `crypto\mbedtls_aes_crypt_cbc` — This function performs an AES-CBC encryption or decryption operation on full blocks.
- `crypto\mbedtls_aes_crypt_cfb128` — This function performs an AES-CFB128 encryption or decryption operation.
- `crypto\mbedtls_aes_crypt_cfb8` — This function performs an AES-CFB8 encryption or decryption operation.
- `crypto\mbedtls_aes_crypt_ctr` — This function performs an AES-CTR encryption or decryption operation.
- `crypto\mbedtls_aes_crypt_ecb` — This function performs an AES single-block encryption or decryption operation.
- `crypto\mbedtls_aes_crypt_ofb` — This function performs an AES-OFB (Output Feedback Mode) encryption or decryption operation.
- `crypto\mbedtls_aes_crypt_xts` — This function performs an AES-XTS encryption or decryption operation for an entire XTS data unit.
- `crypto\mbedtls_aes_free` — This function releases and clears the specified AES context.
- `crypto\mbedtls_aes_init` — This function initializes the specified AES context.
- `crypto\mbedtls_aes_self_test`
- `crypto\mbedtls_aes_setkey_dec` — This function sets the decryption key.
- `crypto\mbedtls_aes_setkey_enc` — This function sets the encryption key.
- `crypto\mbedtls_aes_xts_free` — This function releases and clears the specified AES XTS context.
- `crypto\mbedtls_aes_xts_init` — This function initializes the specified AES XTS context.
- `crypto\mbedtls_aes_xts_setkey_dec` — This function prepares an XTS context for decryption and sets the decryption key.
- `crypto\mbedtls_aes_xts_setkey_enc` — This function prepares an XTS context for encryption and sets the encryption key.
- `crypto\mbedtls_internal_aes_decrypt` — Internal AES block decryption function.
- `crypto\mbedtls_internal_aes_encrypt` — Internal AES block encryption function.
- `crypto\sodium_runtime_has_aesni`

### ARIA

The context retains an ARIA key; the mode chooses how blocks and an IV are processed.

- `crypto\mbedtls_aria_crypt_cbc` — This function performs an ARIA-CBC encryption or decryption operation on full blocks.
- `crypto\mbedtls_aria_crypt_cfb128` — This function performs an ARIA-CFB128 encryption or decryption operation.
- `crypto\mbedtls_aria_crypt_ctr` — This function performs an ARIA-CTR encryption or decryption operation.
- `crypto\mbedtls_aria_crypt_ecb` — This function performs an ARIA single-block encryption or decryption operation.
- `crypto\mbedtls_aria_free` — This function releases and clears the specified ARIA context.
- `crypto\mbedtls_aria_init` — This function initializes the specified ARIA context.
- `crypto\mbedtls_aria_self_test`
- `crypto\mbedtls_aria_setkey_dec` — This function sets the decryption key.
- `crypto\mbedtls_aria_setkey_enc` — This function sets the encryption key.
- `crypto\mbedtls_cipher_info_has_variable_iv_size` — This function returns a non-zero value if the IV size for the given cipher is variable.
- `crypto\mbedtls_cipher_info_has_variable_key_bitlen` — This function returns a non-zero value if the key length for the given cipher is variable.

### Camellia

After key setup, the selected mode processes message blocks.

- `crypto\mbedtls_camellia_crypt_cbc` — Perform a CAMELLIA-CBC buffer encryption/decryption operation.
- `crypto\mbedtls_camellia_crypt_cfb128` — Perform a CAMELLIA-CFB128 buffer encryption/decryption operation.
- `crypto\mbedtls_camellia_crypt_ctr` — Perform a CAMELLIA-CTR buffer encryption/decryption operation.
- `crypto\mbedtls_camellia_crypt_ecb` — Perform a CAMELLIA-ECB block encryption/decryption operation.
- `crypto\mbedtls_camellia_free` — Clear a CAMELLIA context.
- `crypto\mbedtls_camellia_init` — Initialize a CAMELLIA context.
- `crypto\mbedtls_camellia_self_test`
- `crypto\mbedtls_camellia_setkey_dec` — Perform a CAMELLIA key schedule operation for decryption.
- `crypto\mbedtls_camellia_setkey_enc` — Perform a CAMELLIA key schedule operation for encryption.

### Block ciphers and shared cipher contexts

A shared context selects a cipher and its parameters, then accepts data and completes processing.

- `crypto\mbedtls_cipher_check_tag` — This function checks the tag for AEAD ciphers.
- `crypto\mbedtls_cipher_crypt` — The generic all-in-one encryption/decryption function, for all ciphers except AEAD constructs.
- `crypto\mbedtls_cipher_finish` — The generic cipher finalization function.
- `crypto\mbedtls_cipher_finish_padded` — The generic cipher finalization function.
- `crypto\mbedtls_cipher_free` — This function frees and clears the cipher-specific context of ctx.
- `crypto\mbedtls_cipher_get_block_size` — This function returns the block size of the given cipher in bytes.
- `crypto\mbedtls_cipher_get_cipher_mode` — This function returns the mode of operation for the cipher.
- `crypto\mbedtls_cipher_get_iv_size` — This function returns the size of the IV or nonce of the cipher, in Bytes.
- `crypto\mbedtls_cipher_get_key_bitlen` — This function returns the key length of the cipher.
- `crypto\mbedtls_cipher_get_name` — This function returns the name of the given cipher as a string.
- `crypto\mbedtls_cipher_get_operation` — This function returns the operation of the given cipher.
- `crypto\mbedtls_cipher_get_type` — This function returns the type of the given cipher.
- `crypto\mbedtls_cipher_info_from_string` — This function retrieves the cipher-information structure associated with the given cipher name.
- `crypto\mbedtls_cipher_info_from_type` — This function retrieves the cipher-information structure associated with the given cipher type.
- `crypto\mbedtls_cipher_info_from_values` — This function retrieves the cipher-information structure associated with the given cipher ID, key size and mode.
- `crypto\mbedtls_cipher_info_get_block_size` — This function returns the block size of the given cipher info structure in bytes.
- `crypto\mbedtls_cipher_info_get_iv_size` — This function returns the size of the IV or nonce for the cipher info structure, in bytes.
- `crypto\mbedtls_cipher_info_get_key_bitlen` — Retrieve the key size for a cipher info structure.
- `crypto\mbedtls_cipher_info_get_mode` — Retrieve the operation mode for a cipher info structure.
- `crypto\mbedtls_cipher_info_get_name` — Retrieve the human-readable name for a cipher info structure.
- `crypto\mbedtls_cipher_info_get_type` — Retrieve the identifier for a cipher info structure.
- `crypto\mbedtls_cipher_init` — This function initializes a ctx as NONE.
- `crypto\mbedtls_cipher_list` — This function retrieves the list of ciphers supported by the generic cipher module.
- `crypto\mbedtls_cipher_reset` — This function resets the cipher state.
- `crypto\mbedtls_cipher_set_iv`
- `crypto\mbedtls_cipher_set_padding_mode` — This function sets the padding mode, for cipher modes that use padding.
- `crypto\mbedtls_cipher_setkey` — This function sets the key to use with the given context.
- `crypto\mbedtls_cipher_setup` — This function prepares a cipher context for use with the given cipher primitive.
- `crypto\mbedtls_cipher_setup_psa`
- `crypto\mbedtls_cipher_update` — The generic cipher update function.
- `crypto\mbedtls_cipher_update_ad` — This function adds additional data for AEAD ciphers.
- `crypto\mbedtls_cipher_write_tag` — This function writes a tag for AEAD ciphers.
- `crypto\psa_can_do_cipher` — Tell if PSA is ready for this cipher.
- `crypto\psa_cipher_abort` — Abort a cipher operation.
- `crypto\psa_cipher_decrypt` — Decrypt a message using a symmetric cipher.
- `crypto\psa_cipher_decrypt_setup` — Set the key for a multipart symmetric decryption operation.
- `crypto\psa_cipher_encrypt` — Encrypt a message using a symmetric cipher.
- `crypto\psa_cipher_encrypt_setup` — Set the key for a multipart symmetric encryption operation.
- `crypto\psa_cipher_finish` — Finish encrypting or decrypting a message in a cipher operation.
- `crypto\psa_cipher_generate_iv` — Generate an IV for a symmetric encryption operation.
- `crypto\psa_cipher_operation_init`
- `crypto\psa_cipher_set_iv` — Set the IV for a symmetric encryption or decryption operation.
- `crypto\psa_cipher_update` — Encrypt or decrypt a message fragment in an active cipher operation.
- `crypto\apr_crypto_block_cleanup` — Clean encryption / decryption context.
- `crypto\apr_crypto_block_decrypt` — Decrypt data provided by in, write it to out.
- `crypto\apr_crypto_block_decrypt_finish` — Decrypt final data block, write it to out.
- `crypto\apr_crypto_block_decrypt_init` — Initialise a context for decrypting arbitrary data using the given key.
- `crypto\apr_crypto_block_encrypt` — Encrypt data provided by in, write it to out.
- `crypto\apr_crypto_block_encrypt_finish` — Encrypt final data block, write it to out.
- `crypto\apr_crypto_block_encrypt_init` — Initialise a context for encrypting arbitrary data using the given key.

### DES and Triple DES

This family contains key setup, key-property checks and block processing.

- `crypto\mbedtls_des3_crypt_cbc` — 3DES-CBC buffer encryption/decryption
- `crypto\mbedtls_des3_crypt_ecb` — 3DES-ECB block encryption/decryption
- `crypto\mbedtls_des3_free`
- `crypto\mbedtls_des3_init`
- `crypto\mbedtls_des3_set2key_dec` — Triple-DES key schedule (112-bit, decryption)
- `crypto\mbedtls_des3_set2key_enc` — Triple-DES key schedule (112-bit, encryption)
- `crypto\mbedtls_des3_set3key_dec` — Triple-DES key schedule (168-bit, decryption)
- `crypto\mbedtls_des3_set3key_enc` — Triple-DES key schedule (168-bit, encryption)
- `crypto\mbedtls_des_crypt_cbc` — DES-CBC buffer encryption/decryption
- `crypto\mbedtls_des_crypt_ecb` — DES-ECB block encryption/decryption
- `crypto\mbedtls_des_free`
- `crypto\mbedtls_des_init`
- `crypto\mbedtls_des_key_check_key_parity` — Check that key parity on the given key is odd.
- `crypto\mbedtls_des_key_check_weak` — Check that key is not a weak or semi-weak DES key
- `crypto\mbedtls_des_key_set_parity` — Set key parity on the given key to odd.
- `crypto\mbedtls_des_self_test`
- `crypto\mbedtls_des_setkey`
- `crypto\mbedtls_des_setkey_dec` — DES key schedule (56-bit, decryption)
- `crypto\mbedtls_des_setkey_enc` — DES key schedule (56-bit, encryption)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `crypto\mbedtls_oid_get_cipher_alg` — Translate encryption algorithm OID into cipher_type

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
