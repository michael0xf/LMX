# libsodium — sodium/crypto_scalarmult.h … sodium/utils.h

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

<a id="library-base-libsodium"></a>
## libsodium

Аутентифицированное шифрование, хеширование и защищённая память. Требуются успешная инициализация и заданные алгоритмом размеры ключей и nonce.

[Справка библиотеки](../../docs/core_catalog/bindings/base_libsodium.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_libsodium.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_libsodium.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `sodium/crypto_scalarmult.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_scalarmult`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L38) | `SODIUM_EXPORT int crypto_scalarmult ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_base`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L26) | `SODIUM_EXPORT int crypto_scalarmult_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L15) | `SODIUM_EXPORT size_t crypto_scalarmult_bytes ( void )` |
| [`crypto\crypto_scalarmult_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L23) | `SODIUM_EXPORT const char * crypto_scalarmult_primitive ( void )` |
| [`crypto\crypto_scalarmult_scalarbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L19) | `SODIUM_EXPORT size_t crypto_scalarmult_scalarbytes ( void )` |

#### `sodium/crypto_scalarmult_curve25519.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_scalarmult_curve25519`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L29) | `SODIUM_EXPORT int crypto_scalarmult_curve25519 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_curve25519_base`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L34) | `SODIUM_EXPORT int crypto_scalarmult_curve25519_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_curve25519_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L14) | `SODIUM_EXPORT size_t crypto_scalarmult_curve25519_bytes ( void )` |
| [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L18) | `SODIUM_EXPORT size_t crypto_scalarmult_curve25519_scalarbytes ( void )` |

#### `sodium/crypto_scalarmult_ed25519.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_scalarmult_ed25519`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L30) | `SODIUM_EXPORT int crypto_scalarmult_ed25519 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_ed25519_base`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L40) | `SODIUM_EXPORT int crypto_scalarmult_ed25519_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L44) | `SODIUM_EXPORT int crypto_scalarmult_ed25519_base_noclamp ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_ed25519_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L15) | `SODIUM_EXPORT size_t crypto_scalarmult_ed25519_bytes ( void )` |
| [`crypto\crypto_scalarmult_ed25519_noclamp`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L35) | `SODIUM_EXPORT int crypto_scalarmult_ed25519_noclamp ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L19) | `SODIUM_EXPORT size_t crypto_scalarmult_ed25519_scalarbytes ( void )` |

#### `sodium/crypto_scalarmult_ristretto255.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_scalarmult_ristretto255`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L30) | `SODIUM_EXPORT int crypto_scalarmult_ristretto255 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_ristretto255_base`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L35) | `SODIUM_EXPORT int crypto_scalarmult_ristretto255_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_scalarmult_ristretto255_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L15) | `SODIUM_EXPORT size_t crypto_scalarmult_ristretto255_bytes ( void )` |
| [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L19) | `SODIUM_EXPORT size_t crypto_scalarmult_ristretto255_scalarbytes ( void )` |

#### `sodium/crypto_secretbox.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_secretbox`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L79) | `SODIUM_EXPORT int crypto_secretbox ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_secretbox_boxzerobytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L76) | `SODIUM_EXPORT size_t crypto_secretbox_boxzerobytes ( void )` |
| [`crypto\crypto_secretbox_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L48) | `SODIUM_EXPORT int crypto_secretbox_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )` |
| [`crypto\crypto_secretbox_easy`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L37) | `SODIUM_EXPORT int crypto_secretbox_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_secretbox_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L18) | `SODIUM_EXPORT size_t crypto_secretbox_keybytes ( void )` |
| [`crypto\crypto_secretbox_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L65) | `SODIUM_EXPORT void crypto_secretbox_keygen ( unsigned char k [ crypto_secretbox_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_secretbox_macbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L26) | `SODIUM_EXPORT size_t crypto_secretbox_macbytes ( void )` |
| [`crypto\crypto_secretbox_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L34) | `SODIUM_EXPORT size_t crypto_secretbox_messagebytes_max ( void )` |
| [`crypto\crypto_secretbox_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L22) | `SODIUM_EXPORT size_t crypto_secretbox_noncebytes ( void )` |
| [`crypto\crypto_secretbox_open`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L84) | `SODIUM_EXPORT int crypto_secretbox_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )` |
| [`crypto\crypto_secretbox_open_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L56) | `SODIUM_EXPORT int crypto_secretbox_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )` |
| [`crypto\crypto_secretbox_open_easy`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L42) | `SODIUM_EXPORT int crypto_secretbox_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )` |
| [`crypto\crypto_secretbox_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L30) | `SODIUM_EXPORT const char * crypto_secretbox_primitive ( void )` |
| [`crypto\crypto_secretbox_zerobytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L72) | `SODIUM_EXPORT size_t crypto_secretbox_zerobytes ( void )` |

#### `sodium/crypto_secretbox_xchacha20poly1305.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_secretbox_xchacha20poly1305_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L49) | `SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )` |
| [`crypto\crypto_secretbox_xchacha20poly1305_easy`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L33) | `SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_secretbox_xchacha20poly1305_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L17) | `SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_keybytes ( void )` |
| [`crypto\crypto_secretbox_xchacha20poly1305_macbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L25) | `SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_macbytes ( void )` |
| [`crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L30) | `SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_messagebytes_max ( void )` |
| [`crypto\crypto_secretbox_xchacha20poly1305_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L21) | `SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_noncebytes ( void )` |
| [`crypto\crypto_secretbox_xchacha20poly1305_open_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L58) | `SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )` |
| [`crypto\crypto_secretbox_xchacha20poly1305_open_easy`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L41) | `SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )` |

#### `sodium/crypto_secretbox_xsalsa20poly1305.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_secretbox_xsalsa20poly1305`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L34) | `SODIUM_EXPORT int crypto_secretbox_xsalsa20poly1305 ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L57) | `SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_boxzerobytes ( void )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L17) | `SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_keybytes ( void )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L50) | `SODIUM_EXPORT void crypto_secretbox_xsalsa20poly1305_keygen ( unsigned char k [ crypto_secretbox_xsalsa20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_macbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L25) | `SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_macbytes ( void )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L31) | `SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_messagebytes_max ( void )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L21) | `SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_noncebytes ( void )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_open`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L42) | `SODIUM_EXPORT int crypto_secretbox_xsalsa20poly1305_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )` |
| [`crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L63) | `SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_zerobytes ( void )` |

#### `sodium/crypto_secretstream_xchacha20poly1305.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_secretstream_xchacha20poly1305_abytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L20) | `SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_abytes ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_headerbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L25) | `SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_headerbytes ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_init_pull`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L86) | `SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_init_pull ( crypto_secretstream_xchacha20poly1305_state * state , const unsigned char header [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ] , const unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_init_push`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L71) | `SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_init_push ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char header [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ] , const unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L30) | `SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_keybytes ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L66) | `SODIUM_EXPORT void crypto_secretstream_xchacha20poly1305_keygen ( unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L36) | `SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_messagebytes_max ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_pull`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L93) | `SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_pull ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char * m , unsigned long long * mlen_p , unsigned char * tag_p , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_push`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L78) | `SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_push ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , unsigned char tag ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_rekey`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L101) | `SODIUM_EXPORT void crypto_secretstream_xchacha20poly1305_rekey ( crypto_secretstream_xchacha20poly1305_state * state )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L63) | `SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_statebytes ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_tag_final`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L54) | `SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_final ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_tag_message`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L40) | `SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_message ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_tag_push`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L44) | `SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_push ( void )` |
| [`crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L48) | `SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_rekey ( void )` |

#### `sodium/crypto_shorthash.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_shorthash`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L29) | `SODIUM_EXPORT int crypto_shorthash ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |
| [`crypto\crypto_shorthash_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L18) | `SODIUM_EXPORT size_t crypto_shorthash_bytes ( void )` |
| [`crypto\crypto_shorthash_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L22) | `SODIUM_EXPORT size_t crypto_shorthash_keybytes ( void )` |
| [`crypto\crypto_shorthash_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L34) | `SODIUM_EXPORT void crypto_shorthash_keygen ( unsigned char k [ crypto_shorthash_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_shorthash_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L26) | `SODIUM_EXPORT const char * crypto_shorthash_primitive ( void )` |

#### `sodium/crypto_shorthash_siphash24.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_shorthash_siphash24`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L25) | `SODIUM_EXPORT int crypto_shorthash_siphash24 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |
| [`crypto\crypto_shorthash_siphash24_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L18) | `SODIUM_EXPORT size_t crypto_shorthash_siphash24_bytes ( void )` |
| [`crypto\crypto_shorthash_siphash24_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L22) | `SODIUM_EXPORT size_t crypto_shorthash_siphash24_keybytes ( void )` |
| [`crypto\crypto_shorthash_siphashx24`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L41) | `SODIUM_EXPORT int crypto_shorthash_siphashx24 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |
| [`crypto\crypto_shorthash_siphashx24_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L34) | `SODIUM_EXPORT size_t crypto_shorthash_siphashx24_bytes ( void )` |
| [`crypto\crypto_shorthash_siphashx24_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L38) | `SODIUM_EXPORT size_t crypto_shorthash_siphashx24_keybytes ( void )` |

#### `sodium/crypto_sign.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_sign`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L62) | `SODIUM_EXPORT int crypto_sign ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )` |
| [`crypto\crypto_sign_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L30) | `SODIUM_EXPORT size_t crypto_sign_bytes ( void )` |
| [`crypto\crypto_sign_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L73) | `SODIUM_EXPORT int crypto_sign_detached ( unsigned char * sig , unsigned long long * siglen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )` |
| [`crypto\crypto_sign_final_create`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L93) | `SODIUM_EXPORT int crypto_sign_final_create ( crypto_sign_state * state , unsigned char * sig , unsigned long long * siglen_p , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 2 , 4 ) ) )` |
| [`crypto\crypto_sign_final_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L99) | `SODIUM_EXPORT int crypto_sign_final_verify ( crypto_sign_state * state , const unsigned char * sig , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L85) | `SODIUM_EXPORT int crypto_sign_init ( crypto_sign_state * state )` |
| [`crypto\crypto_sign_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L58) | `SODIUM_EXPORT int crypto_sign_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L46) | `SODIUM_EXPORT size_t crypto_sign_messagebytes_max ( void )` |
| [`crypto\crypto_sign_open`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L67) | `SODIUM_EXPORT int crypto_sign_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )` |
| [`crypto\crypto_sign_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L50) | `SODIUM_EXPORT const char * crypto_sign_primitive ( void )` |
| [`crypto\crypto_sign_publickeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L38) | `SODIUM_EXPORT size_t crypto_sign_publickeybytes ( void )` |
| [`crypto\crypto_sign_secretkeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L42) | `SODIUM_EXPORT size_t crypto_sign_secretkeybytes ( void )` |
| [`crypto\crypto_sign_seed_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L53) | `SODIUM_EXPORT int crypto_sign_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_seedbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L34) | `SODIUM_EXPORT size_t crypto_sign_seedbytes ( void )` |
| [`crypto\crypto_sign_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L26) | `SODIUM_EXPORT size_t crypto_sign_statebytes ( void )` |
| [`crypto\crypto_sign_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L88) | `SODIUM_EXPORT int crypto_sign_update ( crypto_sign_state * state , const unsigned char * m , unsigned long long mlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_sign_verify_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L78) | `SODIUM_EXPORT int crypto_sign_verify_detached ( const unsigned char * sig , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |

#### `sodium/crypto_sign_ed25519.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_sign_ed25519`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L43) | `SODIUM_EXPORT int crypto_sign_ed25519 ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )` |
| [`crypto\crypto_sign_ed25519_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L24) | `SODIUM_EXPORT size_t crypto_sign_ed25519_bytes ( void )` |
| [`crypto\crypto_sign_ed25519_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L55) | `SODIUM_EXPORT int crypto_sign_ed25519_detached ( unsigned char * sig , unsigned long long * siglen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )` |
| [`crypto\crypto_sign_ed25519_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L70) | `SODIUM_EXPORT int crypto_sign_ed25519_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L40) | `SODIUM_EXPORT size_t crypto_sign_ed25519_messagebytes_max ( void )` |
| [`crypto\crypto_sign_ed25519_open`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L49) | `SODIUM_EXPORT int crypto_sign_ed25519_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )` |
| [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L79) | `SODIUM_EXPORT int crypto_sign_ed25519_pk_to_curve25519 ( unsigned char * curve25519_pk , const unsigned char * ed25519_pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519_publickeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L32) | `SODIUM_EXPORT size_t crypto_sign_ed25519_publickeybytes ( void )` |
| [`crypto\crypto_sign_ed25519_secretkeybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L36) | `SODIUM_EXPORT size_t crypto_sign_ed25519_secretkeybytes ( void )` |
| [`crypto\crypto_sign_ed25519_seed_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L74) | `SODIUM_EXPORT int crypto_sign_ed25519_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519_seedbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L28) | `SODIUM_EXPORT size_t crypto_sign_ed25519_seedbytes ( void )` |
| [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L84) | `SODIUM_EXPORT int crypto_sign_ed25519_sk_to_curve25519 ( unsigned char * curve25519_sk , const unsigned char * ed25519_sk ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519_sk_to_pk`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L94) | `SODIUM_EXPORT int crypto_sign_ed25519_sk_to_pk ( unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519_sk_to_seed`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L89) | `SODIUM_EXPORT int crypto_sign_ed25519_sk_to_seed ( unsigned char * seed , const unsigned char * sk ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519_verify_detached`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L63) | `SODIUM_EXPORT int crypto_sign_ed25519_verify_detached ( const unsigned char * sig , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )` |
| [`crypto\crypto_sign_ed25519ph_final_create`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L108) | `SODIUM_EXPORT int crypto_sign_ed25519ph_final_create ( crypto_sign_ed25519ph_state * state , unsigned char * sig , unsigned long long * siglen_p , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 2 , 4 ) ) )` |
| [`crypto\crypto_sign_ed25519ph_final_verify`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L115) | `SODIUM_EXPORT int crypto_sign_ed25519ph_final_verify ( crypto_sign_ed25519ph_state * state , const unsigned char * sig , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519ph_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L98) | `SODIUM_EXPORT int crypto_sign_ed25519ph_init ( crypto_sign_ed25519ph_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_ed25519ph_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L20) | `SODIUM_EXPORT size_t crypto_sign_ed25519ph_statebytes ( void )` |
| [`crypto\crypto_sign_ed25519ph_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L102) | `SODIUM_EXPORT int crypto_sign_ed25519ph_update ( crypto_sign_ed25519ph_state * state , const unsigned char * m , unsigned long long mlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_sign_edwards25519sha512batch.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_sign_edwards25519sha512batch`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L31) | `SODIUM_EXPORT int crypto_sign_edwards25519sha512batch ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )` |
| [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L47) | `SODIUM_EXPORT int crypto_sign_edwards25519sha512batch_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_sign_edwards25519sha512batch_open`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L39) | `SODIUM_EXPORT int crypto_sign_edwards25519sha512batch_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )` |

#### `sodium/crypto_stream.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_stream`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L41) | `SODIUM_EXPORT int crypto_stream ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L26) | `SODIUM_EXPORT size_t crypto_stream_keybytes ( void )` |
| [`crypto\crypto_stream_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L52) | `SODIUM_EXPORT void crypto_stream_keygen ( unsigned char k [ crypto_stream_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L34) | `SODIUM_EXPORT size_t crypto_stream_messagebytes_max ( void )` |
| [`crypto\crypto_stream_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L30) | `SODIUM_EXPORT size_t crypto_stream_noncebytes ( void )` |
| [`crypto\crypto_stream_primitive`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L38) | `SODIUM_EXPORT const char * crypto_stream_primitive ( void )` |
| [`crypto\crypto_stream_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L46) | `SODIUM_EXPORT int crypto_stream_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |

#### `sodium/crypto_stream_chacha20.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_stream_chacha20`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L38) | `SODIUM_EXPORT int crypto_stream_chacha20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_chacha20_ietf`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L75) | `SODIUM_EXPORT int crypto_stream_chacha20_ietf ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L63) | `SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_keybytes ( void )` |
| [`crypto\crypto_stream_chacha20_ietf_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L93) | `SODIUM_EXPORT void crypto_stream_chacha20_ietf_keygen ( unsigned char k [ crypto_stream_chacha20_ietf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L72) | `SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_messagebytes_max ( void )` |
| [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L67) | `SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_noncebytes ( void )` |
| [`crypto\crypto_stream_chacha20_ietf_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L80) | `SODIUM_EXPORT int crypto_stream_chacha20_ietf_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L86) | `SODIUM_EXPORT int crypto_stream_chacha20_ietf_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint32_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )` |
| [`crypto\crypto_stream_chacha20_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L25) | `SODIUM_EXPORT size_t crypto_stream_chacha20_keybytes ( void )` |
| [`crypto\crypto_stream_chacha20_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L56) | `SODIUM_EXPORT void crypto_stream_chacha20_keygen ( unsigned char k [ crypto_stream_chacha20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_chacha20_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L33) | `SODIUM_EXPORT size_t crypto_stream_chacha20_messagebytes_max ( void )` |
| [`crypto\crypto_stream_chacha20_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L29) | `SODIUM_EXPORT size_t crypto_stream_chacha20_noncebytes ( void )` |
| [`crypto\crypto_stream_chacha20_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L43) | `SODIUM_EXPORT int crypto_stream_chacha20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_stream_chacha20_xor_ic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L49) | `SODIUM_EXPORT int crypto_stream_chacha20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )` |

#### `sodium/crypto_stream_salsa20.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_stream_salsa20`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L36) | `SODIUM_EXPORT int crypto_stream_salsa20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_salsa20_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L25) | `SODIUM_EXPORT size_t crypto_stream_salsa20_keybytes ( void )` |
| [`crypto\crypto_stream_salsa20_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L54) | `SODIUM_EXPORT void crypto_stream_salsa20_keygen ( unsigned char k [ crypto_stream_salsa20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_salsa20_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L33) | `SODIUM_EXPORT size_t crypto_stream_salsa20_messagebytes_max ( void )` |
| [`crypto\crypto_stream_salsa20_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L29) | `SODIUM_EXPORT size_t crypto_stream_salsa20_noncebytes ( void )` |
| [`crypto\crypto_stream_salsa20_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L41) | `SODIUM_EXPORT int crypto_stream_salsa20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_stream_salsa20_xor_ic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L47) | `SODIUM_EXPORT int crypto_stream_salsa20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )` |

#### `sodium/crypto_stream_salsa2012.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_stream_salsa2012`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L35) | `SODIUM_EXPORT int crypto_stream_salsa2012 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_salsa2012_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L24) | `SODIUM_EXPORT size_t crypto_stream_salsa2012_keybytes ( void )` |
| [`crypto\crypto_stream_salsa2012_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L46) | `SODIUM_EXPORT void crypto_stream_salsa2012_keygen ( unsigned char k [ crypto_stream_salsa2012_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L32) | `SODIUM_EXPORT size_t crypto_stream_salsa2012_messagebytes_max ( void )` |
| [`crypto\crypto_stream_salsa2012_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L28) | `SODIUM_EXPORT size_t crypto_stream_salsa2012_noncebytes ( void )` |
| [`crypto\crypto_stream_salsa2012_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L40) | `SODIUM_EXPORT int crypto_stream_salsa2012_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |

#### `sodium/crypto_stream_salsa208.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_stream_salsa208`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L38) | `SODIUM_EXPORT int crypto_stream_salsa208 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_salsa208_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L24) | `SODIUM_EXPORT size_t crypto_stream_salsa208_keybytes ( void ) __attribute__ ( ( deprecated ) )` |
| [`crypto\crypto_stream_salsa208_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L49) | `SODIUM_EXPORT void crypto_stream_salsa208_keygen ( unsigned char k [ crypto_stream_salsa208_KEYBYTES ] ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_salsa208_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L34) | `SODIUM_EXPORT size_t crypto_stream_salsa208_messagebytes_max ( void ) __attribute__ ( ( deprecated ) )` |
| [`crypto\crypto_stream_salsa208_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L29) | `SODIUM_EXPORT size_t crypto_stream_salsa208_noncebytes ( void ) __attribute__ ( ( deprecated ) )` |
| [`crypto\crypto_stream_salsa208_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L43) | `SODIUM_EXPORT int crypto_stream_salsa208_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |

#### `sodium/crypto_stream_xchacha20.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_stream_xchacha20`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L36) | `SODIUM_EXPORT int crypto_stream_xchacha20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_xchacha20_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L25) | `SODIUM_EXPORT size_t crypto_stream_xchacha20_keybytes ( void )` |
| [`crypto\crypto_stream_xchacha20_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L54) | `SODIUM_EXPORT void crypto_stream_xchacha20_keygen ( unsigned char k [ crypto_stream_xchacha20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L33) | `SODIUM_EXPORT size_t crypto_stream_xchacha20_messagebytes_max ( void )` |
| [`crypto\crypto_stream_xchacha20_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L29) | `SODIUM_EXPORT size_t crypto_stream_xchacha20_noncebytes ( void )` |
| [`crypto\crypto_stream_xchacha20_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L41) | `SODIUM_EXPORT int crypto_stream_xchacha20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_stream_xchacha20_xor_ic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L47) | `SODIUM_EXPORT int crypto_stream_xchacha20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )` |

#### `sodium/crypto_stream_xsalsa20.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_stream_xsalsa20`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L36) | `SODIUM_EXPORT int crypto_stream_xsalsa20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_xsalsa20_keybytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L25) | `SODIUM_EXPORT size_t crypto_stream_xsalsa20_keybytes ( void )` |
| [`crypto\crypto_stream_xsalsa20_keygen`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L54) | `SODIUM_EXPORT void crypto_stream_xsalsa20_keygen ( unsigned char k [ crypto_stream_xsalsa20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L33) | `SODIUM_EXPORT size_t crypto_stream_xsalsa20_messagebytes_max ( void )` |
| [`crypto\crypto_stream_xsalsa20_noncebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L29) | `SODIUM_EXPORT size_t crypto_stream_xsalsa20_noncebytes ( void )` |
| [`crypto\crypto_stream_xsalsa20_xor`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L41) | `SODIUM_EXPORT int crypto_stream_xsalsa20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )` |
| [`crypto\crypto_stream_xsalsa20_xor_ic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L47) | `SODIUM_EXPORT int crypto_stream_xsalsa20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )` |

#### `sodium/crypto_verify_16.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_verify_16`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_16.h#L16) | `SODIUM_EXPORT int crypto_verify_16 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_verify_16_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_16.h#L13) | `SODIUM_EXPORT size_t crypto_verify_16_bytes ( void )` |

#### `sodium/crypto_verify_32.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_verify_32`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_32.h#L16) | `SODIUM_EXPORT int crypto_verify_32 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_verify_32_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_32.h#L13) | `SODIUM_EXPORT size_t crypto_verify_32_bytes ( void )` |

#### `sodium/crypto_verify_64.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_verify_64`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_64.h#L16) | `SODIUM_EXPORT int crypto_verify_64 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_verify_64_bytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_64.h#L13) | `SODIUM_EXPORT size_t crypto_verify_64_bytes ( void )` |

#### `sodium/crypto_xof_shake128.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_xof_shake128`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L32) | `SODIUM_EXPORT int crypto_xof_shake128 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_xof_shake128_blockbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L17) | `SODIUM_EXPORT size_t crypto_xof_shake128_blockbytes ( void )` |
| [`crypto\crypto_xof_shake128_domain_standard`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L25) | `SODIUM_EXPORT unsigned char crypto_xof_shake128_domain_standard ( void )` |
| [`crypto\crypto_xof_shake128_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L36) | `SODIUM_EXPORT int crypto_xof_shake128_init ( crypto_xof_shake128_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_shake128_init_with_domain`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L39) | `SODIUM_EXPORT int crypto_xof_shake128_init_with_domain ( crypto_xof_shake128_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_shake128_squeeze`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L48) | `SODIUM_EXPORT int crypto_xof_shake128_squeeze ( crypto_xof_shake128_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_shake128_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L21) | `SODIUM_EXPORT size_t crypto_xof_shake128_statebytes ( void )` |
| [`crypto\crypto_xof_shake128_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L43) | `SODIUM_EXPORT int crypto_xof_shake128_update ( crypto_xof_shake128_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_xof_shake256.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_xof_shake256`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L29) | `SODIUM_EXPORT int crypto_xof_shake256 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_xof_shake256_blockbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L13) | `SODIUM_EXPORT size_t crypto_xof_shake256_blockbytes ( void )` |
| [`crypto\crypto_xof_shake256_domain_standard`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L21) | `SODIUM_EXPORT unsigned char crypto_xof_shake256_domain_standard ( void )` |
| [`crypto\crypto_xof_shake256_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L34) | `SODIUM_EXPORT int crypto_xof_shake256_init ( crypto_xof_shake256_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_shake256_init_with_domain`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L38) | `SODIUM_EXPORT int crypto_xof_shake256_init_with_domain ( crypto_xof_shake256_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_shake256_squeeze`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L47) | `SODIUM_EXPORT int crypto_xof_shake256_squeeze ( crypto_xof_shake256_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_shake256_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L17) | `SODIUM_EXPORT size_t crypto_xof_shake256_statebytes ( void )` |
| [`crypto\crypto_xof_shake256_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L42) | `SODIUM_EXPORT int crypto_xof_shake256_update ( crypto_xof_shake256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_xof_turboshake128.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_xof_turboshake128`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L29) | `SODIUM_EXPORT int crypto_xof_turboshake128 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_xof_turboshake128_blockbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L13) | `SODIUM_EXPORT size_t crypto_xof_turboshake128_blockbytes ( void )` |
| [`crypto\crypto_xof_turboshake128_domain_standard`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L21) | `SODIUM_EXPORT unsigned char crypto_xof_turboshake128_domain_standard ( void )` |
| [`crypto\crypto_xof_turboshake128_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L34) | `SODIUM_EXPORT int crypto_xof_turboshake128_init ( crypto_xof_turboshake128_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_turboshake128_init_with_domain`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L38) | `SODIUM_EXPORT int crypto_xof_turboshake128_init_with_domain ( crypto_xof_turboshake128_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_turboshake128_squeeze`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L47) | `SODIUM_EXPORT int crypto_xof_turboshake128_squeeze ( crypto_xof_turboshake128_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_turboshake128_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L17) | `SODIUM_EXPORT size_t crypto_xof_turboshake128_statebytes ( void )` |
| [`crypto\crypto_xof_turboshake128_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L42) | `SODIUM_EXPORT int crypto_xof_turboshake128_update ( crypto_xof_turboshake128_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/crypto_xof_turboshake256.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_xof_turboshake256`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L29) | `SODIUM_EXPORT int crypto_xof_turboshake256 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\crypto_xof_turboshake256_blockbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L13) | `SODIUM_EXPORT size_t crypto_xof_turboshake256_blockbytes ( void )` |
| [`crypto\crypto_xof_turboshake256_domain_standard`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L21) | `SODIUM_EXPORT unsigned char crypto_xof_turboshake256_domain_standard ( void )` |
| [`crypto\crypto_xof_turboshake256_init`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L34) | `SODIUM_EXPORT int crypto_xof_turboshake256_init ( crypto_xof_turboshake256_state * state ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_turboshake256_init_with_domain`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L38) | `SODIUM_EXPORT int crypto_xof_turboshake256_init_with_domain ( crypto_xof_turboshake256_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_turboshake256_squeeze`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L47) | `SODIUM_EXPORT int crypto_xof_turboshake256_squeeze ( crypto_xof_turboshake256_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )` |
| [`crypto\crypto_xof_turboshake256_statebytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L17) | `SODIUM_EXPORT size_t crypto_xof_turboshake256_statebytes ( void )` |
| [`crypto\crypto_xof_turboshake256_update`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L42) | `SODIUM_EXPORT int crypto_xof_turboshake256_update ( crypto_xof_turboshake256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `sodium/runtime.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\sodium_runtime_has_aesni`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L42) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_aesni ( void )` |
| [`crypto\sodium_runtime_has_armcrypto`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L15) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_armcrypto ( void )` |
| [`crypto\sodium_runtime_has_avx`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L30) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_avx ( void )` |
| [`crypto\sodium_runtime_has_avx2`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L33) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_avx2 ( void )` |
| [`crypto\sodium_runtime_has_avx512f`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L36) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_avx512f ( void )` |
| [`crypto\sodium_runtime_has_neon`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L12) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_neon ( void )` |
| [`crypto\sodium_runtime_has_pclmul`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L39) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_pclmul ( void )` |
| [`crypto\sodium_runtime_has_rdrand`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L45) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_rdrand ( void )` |
| [`crypto\sodium_runtime_has_sse2`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L18) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_sse2 ( void )` |
| [`crypto\sodium_runtime_has_sse3`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L21) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_sse3 ( void )` |
| [`crypto\sodium_runtime_has_sse41`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L27) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_sse41 ( void )` |
| [`crypto\sodium_runtime_has_ssse3`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L24) | `SODIUM_EXPORT_WEAK int sodium_runtime_has_ssse3 ( void )` |

#### `sodium/utils.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\sodium_add`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L56) | `SODIUM_EXPORT void sodium_add ( unsigned char * a , const unsigned char * b , const size_t len )` |
| [`crypto\sodium_allocarray`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L154) | `SODIUM_EXPORT void * sodium_allocarray ( size_t count , size_t size ) __attribute__ ( ( malloc ) )` |
| [`crypto\sodium_base642bin`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L98) | `SODIUM_EXPORT int sodium_base642bin ( unsigned char * const bin , const size_t bin_maxlen , const char * const b64 , const size_t b64_len , const char * const ignore , size_t * const bin_len , const char * * const b64_end , const int variant ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\sodium_base64_encoded_len`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L91) | `SODIUM_EXPORT size_t sodium_base64_encoded_len ( const size_t bin_len , const int variant )` |
| [`crypto\sodium_bin2base64`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L94) | `SODIUM_EXPORT char * sodium_bin2base64 ( char * const b64 , const size_t b64_maxlen , const unsigned char * const bin , const size_t bin_len , const int variant ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\sodium_bin2hex`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L62) | `SODIUM_EXPORT char * sodium_bin2hex ( char * const hex , const size_t hex_maxlen , const unsigned char * const bin , const size_t bin_len ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\sodium_bin2ip`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L107) | `SODIUM_EXPORT char * sodium_bin2ip ( char * ip , size_t ip_maxlen , const unsigned char bin [ 16 ] ) __attribute__ ( ( nonnull ) )` |
| [`crypto\sodium_compare`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L46) | sodium\_compare() returns -1 if b1\_ < b2\_, 1 if b1\_ > b2\_ and 0 if b1\_ == b2\_ It is suitable for lexicographical comparisons, or to compare nonces and counters stored in little-endian format. `SODIUM_EXPORT int sodium_compare ( const unsigned char * b1_ , const unsigned char * b2_ , size_t len ) __attribute__ ( ( warn_unused_result ) )` |
| [`crypto\sodium_free`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L157) | `SODIUM_EXPORT void sodium_free ( void * ptr )` |
| [`crypto\sodium_hex2bin`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L66) | `SODIUM_EXPORT int sodium_hex2bin ( unsigned char * const bin , const size_t bin_maxlen , const char * const hex , const size_t hex_len , const char * const ignore , size_t * const bin_len , const char * * const hex_end ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`crypto\sodium_increment`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L53) | `SODIUM_EXPORT void sodium_increment ( unsigned char * n , const size_t nlen )` |
| [`crypto\sodium_ip2bin`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L103) | `SODIUM_EXPORT int sodium_ip2bin ( unsigned char bin [ 16 ] , const char * ip , size_t ip_len_ ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )` |
| [`crypto\sodium_is_zero`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L50) | `SODIUM_EXPORT int sodium_is_zero ( const unsigned char * n , const size_t nlen )` |
| [`crypto\sodium_malloc`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L151) | `SODIUM_EXPORT void * sodium_malloc ( const size_t size ) __attribute__ ( ( malloc ) )` |
| [`crypto\sodium_memcmp`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L36) | `SODIUM_EXPORT int sodium_memcmp ( const void * const b1_ , const void * const b2_ , size_t len ) __attribute__ ( ( warn_unused_result ) )` |
| [`crypto\sodium_memzero`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L24) | `SODIUM_EXPORT void sodium_memzero ( void * const pnt , const size_t len )` |
| [`crypto\sodium_mlock`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L111) | `SODIUM_EXPORT int sodium_mlock ( void * const addr , const size_t len ) __attribute__ ( ( nonnull ) )` |
| [`crypto\sodium_mprotect_noaccess`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L160) | `SODIUM_EXPORT int sodium_mprotect_noaccess ( void * ptr ) __attribute__ ( ( nonnull ) )` |
| [`crypto\sodium_mprotect_readonly`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L163) | `SODIUM_EXPORT int sodium_mprotect_readonly ( void * ptr ) __attribute__ ( ( nonnull ) )` |
| [`crypto\sodium_mprotect_readwrite`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L166) | `SODIUM_EXPORT int sodium_mprotect_readwrite ( void * ptr ) __attribute__ ( ( nonnull ) )` |
| [`crypto\sodium_munlock`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L114) | `SODIUM_EXPORT int sodium_munlock ( void * const addr , const size_t len ) __attribute__ ( ( nonnull ) )` |
| [`crypto\sodium_pad`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L169) | `SODIUM_EXPORT int sodium_pad ( size_t * padded_buflen_p , unsigned char * buf , size_t unpadded_buflen , size_t blocksize , size_t max_buflen ) __attribute__ ( ( nonnull ( 2 ) ) )` |
| [`crypto\sodium_stackzero`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L27) | `SODIUM_EXPORT void sodium_stackzero ( const size_t len )` |
| [`crypto\sodium_sub`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L59) | `SODIUM_EXPORT void sodium_sub ( unsigned char * a , const unsigned char * b , const size_t len )` |
| [`crypto\sodium_unpad`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L173) | `SODIUM_EXPORT int sodium_unpad ( size_t * unpadded_buflen_p , const unsigned char * buf , size_t padded_buflen , size_t blocksize ) __attribute__ ( ( nonnull ( 2 ) ) )` |

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
