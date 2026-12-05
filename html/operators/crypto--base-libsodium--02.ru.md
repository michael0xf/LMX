# libsodium — sodium/crypto_generichash_blake2b.h … sodium/crypto_pwhash_scryptsalsa208sha256.h

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

<a id="library-base-libsodium"></a>
## libsodium

Аутентифицированное шифрование, хеширование и защищённая память. Требуются успешная инициализация и заданные алгоритмом размеры ключей и nonce.

[Справка библиотеки](../../docs/core_catalog/bindings/base_libsodium.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_libsodium.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_libsodium.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `sodium/crypto_generichash_blake2b.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_generichash_blake2b`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L73) | `SODIUM_EXPORT int crypto_generichash_blake2b ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_generichash_blake2b_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L47) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_bytes ( void )` |
| [`crypto\crypto_generichash_blake2b_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L43) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_bytes_max ( void )` |
| [`crypto\crypto_generichash_blake2b_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L39) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_bytes_min ( void )` |
| [`crypto\crypto_generichash_blake2b_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L110) | `SODIUM_EXPORT int crypto_generichash_blake2b_final ( crypto_generichash_blake2b_state * state , unsigned char * out , const size_t outlen ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_generichash_blake2b_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L90) | `SODIUM_EXPORT int crypto_generichash_blake2b_init ( crypto_generichash_blake2b_state * state , const unsigned char * key , const size_t keylen , const size_t outlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L96) | `SODIUM_EXPORT int crypto_generichash_blake2b_init_salt_personal ( crypto_generichash_blake2b_state * state , const unsigned char * key , const size_t keylen , const size_t outlen , const unsigned char * salt , const unsigned char * personal ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_generichash_blake2b_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L59) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_keybytes ( void )` |
| [`crypto\crypto_generichash_blake2b_keybytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L55) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_keybytes_max ( void )` |
| [`crypto\crypto_generichash_blake2b_keybytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L51) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_keybytes_min ( void )` |
| [`crypto\crypto_generichash_blake2b_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L115) | `SODIUM_EXPORT void crypto_generichash_blake2b_keygen ( unsigned char k [ crypto_generichash_blake2b_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_generichash_blake2b_personalbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L67) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_personalbytes ( void )` |
| [`crypto\crypto_generichash_blake2b_salt_personal`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L80) | `SODIUM_EXPORT int crypto_generichash_blake2b_salt_personal ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen , const unsigned char * salt , const unsigned char * personal ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_generichash_blake2b_saltbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L63) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_saltbytes ( void )` |
| [`crypto\crypto_generichash_blake2b_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L70) | `SODIUM_EXPORT size_t crypto_generichash_blake2b_statebytes ( void )` |
| [`crypto\crypto_generichash_blake2b_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L104) | `SODIUM_EXPORT int crypto_generichash_blake2b_update ( crypto_generichash_blake2b_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_hash.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_hash`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L28) | `SODIUM_EXPORT int crypto_hash ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_hash_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L25) | `SODIUM_EXPORT size_t crypto_hash_bytes ( void )` |
| [`crypto\crypto_hash_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L33) | `SODIUM_EXPORT const char * crypto_hash_primitive ( void ) __attribute__ ( ( warn_unused_result ) )` |

#### `sodium/crypto_hash_sha256.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_hash_sha256`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L38) | `SODIUM_EXPORT int crypto_hash_sha256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_hash_sha256_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L35) | `SODIUM_EXPORT size_t crypto_hash_sha256_bytes ( void )` |
| [`crypto\crypto_hash_sha256_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L52) | `SODIUM_EXPORT int crypto_hash_sha256_final ( crypto_hash_sha256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha256_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L42) | `SODIUM_EXPORT int crypto_hash_sha256_init ( crypto_hash_sha256_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha256_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L31) | `SODIUM_EXPORT size_t crypto_hash_sha256_statebytes ( void )` |
| [`crypto\crypto_hash_sha256_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L46) | `SODIUM_EXPORT int crypto_hash_sha256_update ( crypto_hash_sha256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_hash_sha3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_hash_sha3256`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L28) | `SODIUM_EXPORT int crypto_hash_sha3256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_hash_sha3256_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L25) | `SODIUM_EXPORT size_t crypto_hash_sha3256_bytes ( void )` |
| [`crypto\crypto_hash_sha3256_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L42) | `SODIUM_EXPORT int crypto_hash_sha3256_final ( crypto_hash_sha3256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha3256_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L32) | `SODIUM_EXPORT int crypto_hash_sha3256_init ( crypto_hash_sha3256_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha3256_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L21) | `SODIUM_EXPORT size_t crypto_hash_sha3256_statebytes ( void )` |
| [`crypto\crypto_hash_sha3256_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L36) | `SODIUM_EXPORT int crypto_hash_sha3256_update ( crypto_hash_sha3256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_hash_sha3512`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L58) | `SODIUM_EXPORT int crypto_hash_sha3512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_hash_sha3512_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L55) | `SODIUM_EXPORT size_t crypto_hash_sha3512_bytes ( void )` |
| [`crypto\crypto_hash_sha3512_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L72) | `SODIUM_EXPORT int crypto_hash_sha3512_final ( crypto_hash_sha3512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha3512_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L62) | `SODIUM_EXPORT int crypto_hash_sha3512_init ( crypto_hash_sha3512_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha3512_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L51) | `SODIUM_EXPORT size_t crypto_hash_sha3512_statebytes ( void )` |
| [`crypto\crypto_hash_sha3512_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L66) | `SODIUM_EXPORT int crypto_hash_sha3512_update ( crypto_hash_sha3512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_hash_sha512.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_hash_sha512`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L38) | `SODIUM_EXPORT int crypto_hash_sha512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_hash_sha512_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L35) | `SODIUM_EXPORT size_t crypto_hash_sha512_bytes ( void )` |
| [`crypto\crypto_hash_sha512_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L52) | `SODIUM_EXPORT int crypto_hash_sha512_final ( crypto_hash_sha512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha512_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L42) | `SODIUM_EXPORT int crypto_hash_sha512_init ( crypto_hash_sha512_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_hash_sha512_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L31) | `SODIUM_EXPORT size_t crypto_hash_sha512_statebytes ( void )` |
| [`crypto\crypto_hash_sha512_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L46) | `SODIUM_EXPORT int crypto_hash_sha512_update ( crypto_hash_sha512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_ipcrypt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_ipcrypt_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L17) | `SODIUM_EXPORT size_t crypto_ipcrypt_bytes ( void )` |
| [`crypto\crypto_ipcrypt_decrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L85) | `SODIUM_EXPORT void crypto_ipcrypt_decrypt ( unsigned char out [ crypto_ipcrypt_BYTES ] , const unsigned char in [ crypto_ipcrypt_BYTES ] , const unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_encrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L79) | `SODIUM_EXPORT void crypto_ipcrypt_encrypt ( unsigned char out [ crypto_ipcrypt_BYTES ] , const unsigned char in [ crypto_ipcrypt_BYTES ] , const unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L21) | `SODIUM_EXPORT size_t crypto_ipcrypt_keybytes ( void )` |
| [`crypto\crypto_ipcrypt_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L64) | `SODIUM_EXPORT void crypto_ipcrypt_keygen ( unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_nd_decrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L98) | `SODIUM_EXPORT void crypto_ipcrypt_nd_decrypt ( unsigned char out [ crypto_ipcrypt_ND_INPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_ND_OUTPUTBYTES ] , const unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_nd_encrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L91) | `SODIUM_EXPORT void crypto_ipcrypt_nd_encrypt ( unsigned char out [ crypto_ipcrypt_ND_OUTPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_ND_INPUTBYTES ] , const unsigned char t [ crypto_ipcrypt_ND_TWEAKBYTES ] , const unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_nd_inputbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L33) | `SODIUM_EXPORT size_t crypto_ipcrypt_nd_inputbytes ( void )` |
| [`crypto\crypto_ipcrypt_nd_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L25) | `SODIUM_EXPORT size_t crypto_ipcrypt_nd_keybytes ( void )` |
| [`crypto\crypto_ipcrypt_nd_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L67) | `SODIUM_EXPORT void crypto_ipcrypt_nd_keygen ( unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_nd_outputbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L37) | `SODIUM_EXPORT size_t crypto_ipcrypt_nd_outputbytes ( void )` |
| [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L29) | `SODIUM_EXPORT size_t crypto_ipcrypt_nd_tweakbytes ( void )` |
| [`crypto\crypto_ipcrypt_ndx_decrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L111) | `SODIUM_EXPORT void crypto_ipcrypt_ndx_decrypt ( unsigned char out [ crypto_ipcrypt_NDX_INPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_NDX_OUTPUTBYTES ] , const unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_ndx_encrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L104) | `SODIUM_EXPORT void crypto_ipcrypt_ndx_encrypt ( unsigned char out [ crypto_ipcrypt_NDX_OUTPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_NDX_INPUTBYTES ] , const unsigned char t [ crypto_ipcrypt_NDX_TWEAKBYTES ] , const unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L49) | `SODIUM_EXPORT size_t crypto_ipcrypt_ndx_inputbytes ( void )` |
| [`crypto\crypto_ipcrypt_ndx_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L41) | `SODIUM_EXPORT size_t crypto_ipcrypt_ndx_keybytes ( void )` |
| [`crypto\crypto_ipcrypt_ndx_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L71) | `SODIUM_EXPORT void crypto_ipcrypt_ndx_keygen ( unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L53) | `SODIUM_EXPORT size_t crypto_ipcrypt_ndx_outputbytes ( void )` |
| [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L45) | `SODIUM_EXPORT size_t crypto_ipcrypt_ndx_tweakbytes ( void )` |
| [`crypto\crypto_ipcrypt_pfx_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L61) | `SODIUM_EXPORT size_t crypto_ipcrypt_pfx_bytes ( void )` |
| [`crypto\crypto_ipcrypt_pfx_decrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L123) | `SODIUM_EXPORT void crypto_ipcrypt_pfx_decrypt ( unsigned char out [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char in [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_pfx_encrypt`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L117) | `SODIUM_EXPORT void crypto_ipcrypt_pfx_encrypt ( unsigned char out [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char in [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_ipcrypt_pfx_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L57) | `SODIUM_EXPORT size_t crypto_ipcrypt_pfx_keybytes ( void )` |
| [`crypto\crypto_ipcrypt_pfx_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L75) | `SODIUM_EXPORT void crypto_ipcrypt_pfx_keygen ( unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |

#### `sodium/crypto_kdf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kdf_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L23) | `SODIUM_EXPORT size_t crypto_kdf_bytes_max ( void )` |
| [`crypto\crypto_kdf_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L19) | `SODIUM_EXPORT size_t crypto_kdf_bytes_min ( void )` |
| [`crypto\crypto_kdf_contextbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L27) | `SODIUM_EXPORT size_t crypto_kdf_contextbytes ( void )` |
| [`crypto\crypto_kdf_derive_from_key`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L39) | `SODIUM_EXPORT int crypto_kdf_derive_from_key ( unsigned char * subkey , size_t subkey_len , uint64_t subkey_id , const char ctx [ crypto_kdf_CONTEXTBYTES ] , const unsigned char key [ crypto_kdf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L31) | `SODIUM_EXPORT size_t crypto_kdf_keybytes ( void )` |
| [`crypto\crypto_kdf_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L46) | `SODIUM_EXPORT void crypto_kdf_keygen ( unsigned char k [ crypto_kdf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L35) | `SODIUM_EXPORT const char * crypto_kdf_primitive ( void ) __attribute__ ( ( warn_unused_result ) )` |

#### `sodium/crypto_kdf_blake2b.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kdf_blake2b_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L23) | `SODIUM_EXPORT size_t crypto_kdf_blake2b_bytes_max ( void )` |
| [`crypto\crypto_kdf_blake2b_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L19) | `SODIUM_EXPORT size_t crypto_kdf_blake2b_bytes_min ( void )` |
| [`crypto\crypto_kdf_blake2b_contextbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L27) | `SODIUM_EXPORT size_t crypto_kdf_blake2b_contextbytes ( void )` |
| [`crypto\crypto_kdf_blake2b_derive_from_key`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L34) | `SODIUM_EXPORT int crypto_kdf_blake2b_derive_from_key ( unsigned char * subkey , size_t subkey_len , uint64_t subkey_id , const char ctx [ crypto_kdf_blake2b_CONTEXTBYTES ] , const unsigned char key [ crypto_kdf_blake2b_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_blake2b_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L31) | `SODIUM_EXPORT size_t crypto_kdf_blake2b_keybytes ( void )` |

#### `sodium/crypto_kdf_hkdf_sha256.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kdf_hkdf_sha256_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L29) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_bytes_max ( void )` |
| [`crypto\crypto_kdf_hkdf_sha256_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L25) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_bytes_min ( void )` |
| [`crypto\crypto_kdf_hkdf_sha256_expand`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L41) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha256_expand ( unsigned char * out , size_t out_len , const char * ctx , size_t ctx_len , const unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_kdf_hkdf_sha256_extract`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L32) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract ( unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] , const unsigned char * salt , size_t salt_len , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ( 4 ) ) )` |
| [`crypto\crypto_kdf_hkdf_sha256_extract_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L66) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_final ( crypto_kdf_hkdf_sha256_state * state , unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_hkdf_sha256_extract_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L56) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_init ( crypto_kdf_hkdf_sha256_state * state , const unsigned char * salt , size_t salt_len ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_kdf_hkdf_sha256_extract_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L61) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_update ( crypto_kdf_hkdf_sha256_state * state , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_hkdf_sha256_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L21) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_keybytes ( void )` |
| [`crypto\crypto_kdf_hkdf_sha256_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L38) | `SODIUM_EXPORT void crypto_kdf_hkdf_sha256_keygen ( unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] )` |
| [`crypto\crypto_kdf_hkdf_sha256_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L53) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_statebytes ( void )` |

#### `sodium/crypto_kdf_hkdf_sha512.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kdf_hkdf_sha512_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L29) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_bytes_max ( void )` |
| [`crypto\crypto_kdf_hkdf_sha512_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L25) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_bytes_min ( void )` |
| [`crypto\crypto_kdf_hkdf_sha512_expand`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L42) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha512_expand ( unsigned char * out , size_t out_len , const char * ctx , size_t ctx_len , const unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_kdf_hkdf_sha512_extract`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L32) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract ( unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] , const unsigned char * salt , size_t salt_len , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_kdf_hkdf_sha512_extract_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L67) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_final ( crypto_kdf_hkdf_sha512_state * state , unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_hkdf_sha512_extract_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L57) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_init ( crypto_kdf_hkdf_sha512_state * state , const unsigned char * salt , size_t salt_len ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_kdf_hkdf_sha512_extract_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L62) | `SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_update ( crypto_kdf_hkdf_sha512_state * state , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_hkdf_sha512_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L21) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_keybytes ( void )` |
| [`crypto\crypto_kdf_hkdf_sha512_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L38) | `SODIUM_EXPORT void crypto_kdf_hkdf_sha512_keygen ( unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kdf_hkdf_sha512_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L54) | `SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_statebytes ( void )` |

#### `sodium/crypto_kem.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kem_ciphertextbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L33) | `SODIUM_EXPORT size_t crypto_kem_ciphertextbytes ( void )` |
| [`crypto\crypto_kem_dec`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L62) | `SODIUM_EXPORT int crypto_kem_dec ( unsigned char * ss , const unsigned char * ct , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_enc`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L57) | `SODIUM_EXPORT int crypto_kem_enc ( unsigned char * ct , unsigned char * ss , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L53) | `SODIUM_EXPORT int crypto_kem_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L45) | `SODIUM_EXPORT const char * crypto_kem_primitive ( void )` |
| [`crypto\crypto_kem_publickeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L25) | `SODIUM_EXPORT size_t crypto_kem_publickeybytes ( void )` |
| [`crypto\crypto_kem_secretkeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L29) | `SODIUM_EXPORT size_t crypto_kem_secretkeybytes ( void )` |
| [`crypto\crypto_kem_seed_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L48) | `SODIUM_EXPORT int crypto_kem_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_seedbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L41) | `SODIUM_EXPORT size_t crypto_kem_seedbytes ( void )` |
| [`crypto\crypto_kem_sharedsecretbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L37) | `SODIUM_EXPORT size_t crypto_kem_sharedsecretbytes ( void )` |

#### `sodium/crypto_kem_mlkem768.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L25) | `SODIUM_EXPORT size_t crypto_kem_mlkem768_ciphertextbytes ( void )` |
| [`crypto\crypto_kem_mlkem768_dec`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L61) | `SODIUM_EXPORT int crypto_kem_mlkem768_dec ( unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , const unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_mlkem768_enc`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L47) | `SODIUM_EXPORT int crypto_kem_mlkem768_enc ( unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L54) | `SODIUM_EXPORT int crypto_kem_mlkem768_enc_deterministic ( unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , const unsigned char seed [ 32 ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_mlkem768_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L42) | `SODIUM_EXPORT int crypto_kem_mlkem768_keypair ( unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_mlkem768_publickeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L17) | `SODIUM_EXPORT size_t crypto_kem_mlkem768_publickeybytes ( void )` |
| [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L21) | `SODIUM_EXPORT size_t crypto_kem_mlkem768_secretkeybytes ( void )` |
| [`crypto\crypto_kem_mlkem768_seed_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L36) | `SODIUM_EXPORT int crypto_kem_mlkem768_seed_keypair ( unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kem_mlkem768_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_mlkem768_seedbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L33) | `SODIUM_EXPORT size_t crypto_kem_mlkem768_seedbytes ( void )` |
| [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L29) | `SODIUM_EXPORT size_t crypto_kem_mlkem768_sharedsecretbytes ( void )` |

#### `sodium/crypto_kem_xwing.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kem_xwing_ciphertextbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L25) | `SODIUM_EXPORT size_t crypto_kem_xwing_ciphertextbytes ( void )` |
| [`crypto\crypto_kem_xwing_dec`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L60) | `SODIUM_EXPORT int crypto_kem_xwing_dec ( unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , const unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_xwing_enc`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L47) | `SODIUM_EXPORT int crypto_kem_xwing_enc ( unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_xwing_enc_deterministic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L53) | `SODIUM_EXPORT int crypto_kem_xwing_enc_deterministic ( unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , const unsigned char seed [ 64 ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_xwing_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L42) | `SODIUM_EXPORT int crypto_kem_xwing_keypair ( unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_xwing_publickeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L17) | `SODIUM_EXPORT size_t crypto_kem_xwing_publickeybytes ( void )` |
| [`crypto\crypto_kem_xwing_secretkeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L21) | `SODIUM_EXPORT size_t crypto_kem_xwing_secretkeybytes ( void )` |
| [`crypto\crypto_kem_xwing_seed_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L36) | `SODIUM_EXPORT int crypto_kem_xwing_seed_keypair ( unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kem_xwing_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kem_xwing_seedbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L33) | `SODIUM_EXPORT size_t crypto_kem_xwing_seedbytes ( void )` |
| [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L29) | `SODIUM_EXPORT size_t crypto_kem_xwing_sharedsecretbytes ( void )` |

#### `sodium/crypto_kx.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_kx_client_session_keys`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L47) | `SODIUM_EXPORT int crypto_kx_client_session_keys ( unsigned char rx [ crypto_kx_SESSIONKEYBYTES ] , unsigned char tx [ crypto_kx_SESSIONKEYBYTES ] , const unsigned char client_pk [ crypto_kx_PUBLICKEYBYTES ] , const unsigned char client_sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char server_pk [ crypto_kx_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 4 , 5 ) ) )` |
| [`crypto\crypto_kx_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L42) | `SODIUM_EXPORT int crypto_kx_keypair ( unsigned char pk [ crypto_kx_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kx_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kx_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L33) | `SODIUM_EXPORT const char * crypto_kx_primitive ( void )` |
| [`crypto\crypto_kx_publickeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L17) | `SODIUM_EXPORT size_t crypto_kx_publickeybytes ( void )` |
| [`crypto\crypto_kx_secretkeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L21) | `SODIUM_EXPORT size_t crypto_kx_secretkeybytes ( void )` |
| [`crypto\crypto_kx_seed_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L36) | `SODIUM_EXPORT int crypto_kx_seed_keypair ( unsigned char pk [ crypto_kx_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kx_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_kx_seedbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L25) | `SODIUM_EXPORT size_t crypto_kx_seedbytes ( void )` |
| [`crypto\crypto_kx_server_session_keys`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L55) | `SODIUM_EXPORT int crypto_kx_server_session_keys ( unsigned char rx [ crypto_kx_SESSIONKEYBYTES ] , unsigned char tx [ crypto_kx_SESSIONKEYBYTES ] , const unsigned char server_pk [ crypto_kx_PUBLICKEYBYTES ] , const unsigned char server_sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char client_pk [ crypto_kx_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 4 , 5 ) ) )` |
| [`crypto\crypto_kx_sessionkeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L29) | `SODIUM_EXPORT size_t crypto_kx_sessionkeybytes ( void )` |

#### `sodium/crypto_onetimeauth.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_onetimeauth`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L34) | `SODIUM_EXPORT int crypto_onetimeauth ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |
| [`crypto\crypto_onetimeauth_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L23) | `SODIUM_EXPORT size_t crypto_onetimeauth_bytes ( void )` |
| [`crypto\crypto_onetimeauth_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L54) | `SODIUM_EXPORT int crypto_onetimeauth_final ( crypto_onetimeauth_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_onetimeauth_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L44) | `SODIUM_EXPORT int crypto_onetimeauth_init ( crypto_onetimeauth_state * state , const unsigned char * key ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_onetimeauth_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L27) | `SODIUM_EXPORT size_t crypto_onetimeauth_keybytes ( void )` |
| [`crypto\crypto_onetimeauth_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L58) | `SODIUM_EXPORT void crypto_onetimeauth_keygen ( unsigned char k [ crypto_onetimeauth_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_onetimeauth_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L31) | `SODIUM_EXPORT const char * crypto_onetimeauth_primitive ( void )` |
| [`crypto\crypto_onetimeauth_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L19) | `SODIUM_EXPORT size_t crypto_onetimeauth_statebytes ( void )` |
| [`crypto\crypto_onetimeauth_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L48) | `SODIUM_EXPORT int crypto_onetimeauth_update ( crypto_onetimeauth_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_onetimeauth_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L39) | `SODIUM_EXPORT int crypto_onetimeauth_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |

#### `sodium/crypto_onetimeauth_poly1305.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_onetimeauth_poly1305`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L35) | `SODIUM_EXPORT int crypto_onetimeauth_poly1305 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |
| [`crypto\crypto_onetimeauth_poly1305_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L28) | `SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_bytes ( void )` |
| [`crypto\crypto_onetimeauth_poly1305_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L60) | `SODIUM_EXPORT int crypto_onetimeauth_poly1305_final ( crypto_onetimeauth_poly1305_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_onetimeauth_poly1305_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L49) | `SODIUM_EXPORT int crypto_onetimeauth_poly1305_init ( crypto_onetimeauth_poly1305_state * state , const unsigned char * key ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L32) | `SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_keybytes ( void )` |
| [`crypto\crypto_onetimeauth_poly1305_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L65) | `SODIUM_EXPORT void crypto_onetimeauth_poly1305_keygen ( unsigned char k [ crypto_onetimeauth_poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L24) | `SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_statebytes ( void )` |
| [`crypto\crypto_onetimeauth_poly1305_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L54) | `SODIUM_EXPORT int crypto_onetimeauth_poly1305_update ( crypto_onetimeauth_poly1305_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_onetimeauth_poly1305_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L42) | `SODIUM_EXPORT int crypto_onetimeauth_poly1305_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |

#### `sodium/crypto_pwhash.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_pwhash`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L104) | `SODIUM_EXPORT int crypto_pwhash ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_alg_argon2i13`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L19) | `SODIUM_EXPORT int crypto_pwhash_alg_argon2i13 ( void )` |
| [`crypto\crypto_pwhash_alg_argon2id13`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L23) | `SODIUM_EXPORT int crypto_pwhash_alg_argon2id13 ( void )` |
| [`crypto\crypto_pwhash_alg_default`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L27) | `SODIUM_EXPORT int crypto_pwhash_alg_default ( void )` |
| [`crypto\crypto_pwhash_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L35) | `SODIUM_EXPORT size_t crypto_pwhash_bytes_max ( void )` |
| [`crypto\crypto_pwhash_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L31) | `SODIUM_EXPORT size_t crypto_pwhash_bytes_min ( void )` |
| [`crypto\crypto_pwhash_memlimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L79) | `SODIUM_EXPORT size_t crypto_pwhash_memlimit_interactive ( void )` |
| [`crypto\crypto_pwhash_memlimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L71) | `SODIUM_EXPORT size_t crypto_pwhash_memlimit_max ( void )` |
| [`crypto\crypto_pwhash_memlimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L67) | `SODIUM_EXPORT size_t crypto_pwhash_memlimit_min ( void )` |
| [`crypto\crypto_pwhash_memlimit_moderate`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L87) | `SODIUM_EXPORT size_t crypto_pwhash_memlimit_moderate ( void )` |
| [`crypto\crypto_pwhash_memlimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L95) | `SODIUM_EXPORT size_t crypto_pwhash_memlimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_opslimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L75) | `SODIUM_EXPORT size_t crypto_pwhash_opslimit_interactive ( void )` |
| [`crypto\crypto_pwhash_opslimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L63) | `SODIUM_EXPORT size_t crypto_pwhash_opslimit_max ( void )` |
| [`crypto\crypto_pwhash_opslimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L59) | `SODIUM_EXPORT size_t crypto_pwhash_opslimit_min ( void )` |
| [`crypto\crypto_pwhash_opslimit_moderate`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L83) | `SODIUM_EXPORT size_t crypto_pwhash_opslimit_moderate ( void )` |
| [`crypto\crypto_pwhash_opslimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L91) | `SODIUM_EXPORT size_t crypto_pwhash_opslimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_passwd_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L43) | `SODIUM_EXPORT size_t crypto_pwhash_passwd_max ( void )` |
| [`crypto\crypto_pwhash_passwd_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L39) | `SODIUM_EXPORT size_t crypto_pwhash_passwd_min ( void )` |
| [`crypto\crypto_pwhash_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L140) | `SODIUM_EXPORT const char * crypto_pwhash_primitive ( void ) __attribute__ ( ( warn_unused_result ) )` |
| [`crypto\crypto_pwhash_saltbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L47) | `SODIUM_EXPORT size_t crypto_pwhash_saltbytes ( void )` |
| [`crypto\crypto_pwhash_str`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L116) | `SODIUM_EXPORT int crypto_pwhash_str ( char out [ crypto_pwhash_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_str_alg`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L122) | `SODIUM_EXPORT int crypto_pwhash_str_alg ( char out [ crypto_pwhash_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_str_needs_rehash`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L134) | `SODIUM_EXPORT int crypto_pwhash_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_str_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L128) | `SODIUM_EXPORT int crypto_pwhash_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_strbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L51) | `SODIUM_EXPORT size_t crypto_pwhash_strbytes ( void )` |
| [`crypto\crypto_pwhash_strprefix`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L55) | `SODIUM_EXPORT const char * crypto_pwhash_strprefix ( void )` |

#### `sodium/crypto_pwhash_argon2i.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_pwhash_argon2i`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L91) | `SODIUM_EXPORT int crypto_pwhash_argon2i ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2i_alg_argon2i13`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L19) | `SODIUM_EXPORT int crypto_pwhash_argon2i_alg_argon2i13 ( void )` |
| [`crypto\crypto_pwhash_argon2i_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L27) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_bytes_max ( void )` |
| [`crypto\crypto_pwhash_argon2i_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L23) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_bytes_min ( void )` |
| [`crypto\crypto_pwhash_argon2i_memlimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L72) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_interactive ( void )` |
| [`crypto\crypto_pwhash_argon2i_memlimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L64) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_max ( void )` |
| [`crypto\crypto_pwhash_argon2i_memlimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L59) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_min ( void )` |
| [`crypto\crypto_pwhash_argon2i_memlimit_moderate`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L80) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_moderate ( void )` |
| [`crypto\crypto_pwhash_argon2i_memlimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L88) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_argon2i_opslimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L68) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_interactive ( void )` |
| [`crypto\crypto_pwhash_argon2i_opslimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L55) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_max ( void )` |
| [`crypto\crypto_pwhash_argon2i_opslimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L51) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_min ( void )` |
| [`crypto\crypto_pwhash_argon2i_opslimit_moderate`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L76) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_moderate ( void )` |
| [`crypto\crypto_pwhash_argon2i_opslimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L84) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_argon2i_passwd_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L35) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_passwd_max ( void )` |
| [`crypto\crypto_pwhash_argon2i_passwd_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L31) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_passwd_min ( void )` |
| [`crypto\crypto_pwhash_argon2i_saltbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L39) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_saltbytes ( void )` |
| [`crypto\crypto_pwhash_argon2i_str`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L101) | `SODIUM_EXPORT int crypto_pwhash_argon2i_str ( char out [ crypto_pwhash_argon2i_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2i_str_needs_rehash`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L114) | `SODIUM_EXPORT int crypto_pwhash_argon2i_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2i_str_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L108) | `SODIUM_EXPORT int crypto_pwhash_argon2i_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2i_strbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L43) | `SODIUM_EXPORT size_t crypto_pwhash_argon2i_strbytes ( void )` |
| [`crypto\crypto_pwhash_argon2i_strprefix`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L47) | `SODIUM_EXPORT const char * crypto_pwhash_argon2i_strprefix ( void )` |

#### `sodium/crypto_pwhash_argon2id.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_pwhash_argon2id`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L91) | `SODIUM_EXPORT int crypto_pwhash_argon2id ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2id_alg_argon2id13`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L19) | `SODIUM_EXPORT int crypto_pwhash_argon2id_alg_argon2id13 ( void )` |
| [`crypto\crypto_pwhash_argon2id_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L27) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_bytes_max ( void )` |
| [`crypto\crypto_pwhash_argon2id_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L23) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_bytes_min ( void )` |
| [`crypto\crypto_pwhash_argon2id_memlimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L72) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_interactive ( void )` |
| [`crypto\crypto_pwhash_argon2id_memlimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L64) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_max ( void )` |
| [`crypto\crypto_pwhash_argon2id_memlimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L59) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_min ( void )` |
| [`crypto\crypto_pwhash_argon2id_memlimit_moderate`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L80) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_moderate ( void )` |
| [`crypto\crypto_pwhash_argon2id_memlimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L88) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_argon2id_opslimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L68) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_interactive ( void )` |
| [`crypto\crypto_pwhash_argon2id_opslimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L55) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_max ( void )` |
| [`crypto\crypto_pwhash_argon2id_opslimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L51) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_min ( void )` |
| [`crypto\crypto_pwhash_argon2id_opslimit_moderate`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L76) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_moderate ( void )` |
| [`crypto\crypto_pwhash_argon2id_opslimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L84) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_argon2id_passwd_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L35) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_passwd_max ( void )` |
| [`crypto\crypto_pwhash_argon2id_passwd_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L31) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_passwd_min ( void )` |
| [`crypto\crypto_pwhash_argon2id_saltbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L39) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_saltbytes ( void )` |
| [`crypto\crypto_pwhash_argon2id_str`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L101) | `SODIUM_EXPORT int crypto_pwhash_argon2id_str ( char out [ crypto_pwhash_argon2id_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2id_str_needs_rehash`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L114) | `SODIUM_EXPORT int crypto_pwhash_argon2id_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2id_str_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L108) | `SODIUM_EXPORT int crypto_pwhash_argon2id_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_argon2id_strbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L43) | `SODIUM_EXPORT size_t crypto_pwhash_argon2id_strbytes ( void )` |
| [`crypto\crypto_pwhash_argon2id_strprefix`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L47) | `SODIUM_EXPORT const char * crypto_pwhash_argon2id_strprefix ( void )` |

#### `sodium/crypto_pwhash_scryptsalsa208sha256.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_pwhash_scryptsalsa208sha256`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L80) | `SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256 ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L24) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_bytes_max ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L19) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_bytes_min ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_ll`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L104) | `SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_ll ( const uint8_t * passwd , size_t passwdlen , const uint8_t * salt , size_t saltlen , uint64_t N , uint32_t r , uint32_t p , uint8_t * buf , size_t buflen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L69) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_interactive ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L61) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_max ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L56) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_min ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L77) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L65) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_interactive ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L52) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_max ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L48) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_min ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L73) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L32) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_passwd_max ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L28) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_passwd_min ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L36) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_saltbytes ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_str`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L90) | `SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str ( char out [ crypto_pwhash_scryptsalsa208sha256_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L111) | `SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L98) | `SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L40) | `SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_strbytes ( void )` |
| [`crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L44) | `SODIUM_EXPORT const char * crypto_pwhash_scryptsalsa208sha256_strprefix ( void )` |

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
