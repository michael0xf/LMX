# base:libsodium — справка по методам

Закреплённая версия исходников: `1.0.22-stable`. Лицензия: ISC.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_4ef88f9e4de8749e"></a>
## `crypto_aead_aegis128l_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis128l_abytes ( void )
```

**Native result:** `size_t`.

**Пример LMX:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_abytes()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 32. Пример не запускался (NOT_RUN).

**Форма вызова [`crypto_aead_aegis128l_abytes`](../crypto.lm2#L6234):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis128l.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb2f9da6d4c0f428"></a>
## `crypto_aead_aegis128l_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа восстановленных bytes plaintext. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext, за которым следует authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число входных bytes в c, включая добавленный authentication tag. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis128l_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis128l_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis128l_decrypt`](../crypto.lm2#L3776):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L48) · [aead_aegis128l.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L84)


<a id="method-capi_234561cac11a3d0a"></a>
## `crypto_aead_aegis128l_decrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; authentication tag передаётся отдельно. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельно передаваемого tag. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_aead_aegis128l_ABYTES bytes. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis128l_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis128l_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis128l_decrypt_detached`](../crypto.lm2#L4014):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L73) · [aead_aegis128l.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L128)


<a id="method-capi_6aaebc68b25450fb"></a>
## `crypto_aead_aegis128l_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext, за которым следует authentication tag. |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для общего числа bytes ciphertext и tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis128l_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis128l_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis128l_encrypt`](../crypto.lm2#L4290):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L37) · [aead_aegis128l.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L61)


<a id="method-capi_7255e8edc44b6748"></a>
## `crypto_aead_aegis128l_encrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно в mac. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_aead_aegis128l_ABYTES bytes. |
| `maclen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа bytes созданного authentication tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis128l_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis128l_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis128l_encrypt_detached`](../crypto.lm2#L4183):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L60) · [aead_aegis128l.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L107)


<a id="method-capi_2154608646f83f89"></a>
## `crypto_aead_aegis128l_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis128l_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis128l_keybytes`](../crypto.lm2#L6239):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis128l.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de6a1d52380ed173"></a>
## `crypto_aead_aegis128l_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_aead_aegis128l_KEYBYTES_bbfa319e65` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_aead_aegis128l_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_aead_aegis128l_keygen ( unsigned char k [ crypto_aead_aegis128l_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_aead_aegis128l_keygen`](../crypto.lm2#L1884):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L85) · [aead_aegis128l.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L54)


<a id="method-capi_fef71fa88ace208b"></a>
## `crypto_aead_aegis128l_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis128l_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis128l_messagebytes_max`](../crypto.lm2#L6244):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis128l.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54ea105d344882e2"></a>
## `crypto_aead_aegis128l_npubbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis128l_npubbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis128l_npubbytes`](../crypto.lm2#L6249):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_npubbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis128l.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c107613b09acc96d"></a>
## `crypto_aead_aegis128l_nsecbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis128l_nsecbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis128l_nsecbytes`](../crypto.lm2#L6254):**

```lm2
crypto\libsodium\crypto_aead_aegis128l_nsecbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis128l.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc13ee77f628a020"></a>
## `crypto_aead_aegis256_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis256_abytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis256_abytes`](../crypto.lm2#L6259):**

```lm2
crypto\libsodium\crypto_aead_aegis256_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_814b28e26d3a9c7d"></a>
## `crypto_aead_aegis256_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа восстановленных bytes plaintext. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext, за которым следует authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число входных bytes в c, включая добавленный authentication tag. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis256_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis256_decrypt`](../crypto.lm2#L3789):**

```lm2
crypto\libsodium\crypto_aead_aegis256_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L48) · [aead_aegis256.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L84)


<a id="method-capi_117aacd77d669751"></a>
## `crypto_aead_aegis256_decrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; authentication tag передаётся отдельно. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельно передаваемого tag. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_aead_aegis256_ABYTES bytes. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis256_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis256_decrypt_detached`](../crypto.lm2#L4027):**

```lm2
crypto\libsodium\crypto_aead_aegis256_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L73) · [aead_aegis256.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L128)


<a id="method-capi_08e00cdf68ae9da6"></a>
## `crypto_aead_aegis256_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext, за которым следует authentication tag. |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для общего числа bytes ciphertext и tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis256_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis256_encrypt`](../crypto.lm2#L4303):**

```lm2
crypto\libsodium\crypto_aead_aegis256_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L37) · [aead_aegis256.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L61)


<a id="method-capi_020973d48fb59b38"></a>
## `crypto_aead_aegis256_encrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно в mac. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_aead_aegis256_ABYTES bytes. |
| `maclen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа bytes созданного authentication tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aegis256_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aegis256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aegis256_encrypt_detached`](../crypto.lm2#L4197):**

```lm2
crypto\libsodium\crypto_aead_aegis256_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L60) · [aead_aegis256.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L107)


<a id="method-capi_1c0408165a18996b"></a>
## `crypto_aead_aegis256_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis256_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis256_keybytes`](../crypto.lm2#L6264):**

```lm2
crypto\libsodium\crypto_aead_aegis256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_729726f8cfa5fa76"></a>
## `crypto_aead_aegis256_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_aead_aegis256_KEYBYTES_ddba603549` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_aead_aegis256_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_aead_aegis256_keygen ( unsigned char k [ crypto_aead_aegis256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_aead_aegis256_keygen`](../crypto.lm2#L1893):**

```lm2
crypto\libsodium\crypto_aead_aegis256_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L85) · [aead_aegis256.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L54)


<a id="method-capi_50180cee47645ce1"></a>
## `crypto_aead_aegis256_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis256_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis256_messagebytes_max`](../crypto.lm2#L6269):**

```lm2
crypto\libsodium\crypto_aead_aegis256_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51feb6f7f1474102"></a>
## `crypto_aead_aegis256_npubbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis256_npubbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis256_npubbytes`](../crypto.lm2#L6274):**

```lm2
crypto\libsodium\crypto_aead_aegis256_npubbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9941f525f490b834"></a>
## `crypto_aead_aegis256_nsecbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis256_nsecbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aegis256_nsecbytes`](../crypto.lm2#L6279):**

```lm2
crypto\libsodium\crypto_aead_aegis256_nsecbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44903bc0a496862b"></a>
## `crypto_aead_aes256gcm_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aes256gcm_abytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aes256gcm_abytes`](../crypto.lm2#L6284):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1a782b1d1592e1a"></a>
## `crypto_aead_aes256gcm_beforenm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx_` | `@c.crypto_aead_aes256gcm_state` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_beforenm ( crypto_aead_aes256gcm_state * ctx_ , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

-- Интерфейс предварительных вычислений --

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_beforenm`](../crypto.lm2#L5112):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_beforenm(input_ctx_ input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L115) · [crypto_aead_aes256gcm.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L118)


<a id="method-capi_452a85bc83404297"></a>
## `crypto_aead_aes256gcm_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа восстановленных bytes plaintext. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext, за которым следует authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число входных bytes в c, включая добавленный authentication tag. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aes256gcm_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aes256gcm_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_decrypt`](../crypto.lm2#L3802):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L79) · [aead_aes256gcm_aesni.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L989)


<a id="method-capi_55449e33353daba1"></a>
## `crypto_aead_aes256gcm_decrypt_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ctx_` | `c.lmx_base_libsodium_readonly_crypto_aead_aes256gcm_state_0d6225abd4` | — |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt_afternm ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_decrypt_afternm`](../crypto.lm2#L2599):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt_afternm(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_ctx_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7e54e538c7886dba"></a>
## `crypto_aead_aes256gcm_decrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; authentication tag передаётся отдельно. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельно передаваемого tag. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_aead_aes256gcm_ABYTES bytes. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aes256gcm_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aes256gcm_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_decrypt_detached`](../crypto.lm2#L4040):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L104) · [aead_aes256gcm_aesni.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L966)


<a id="method-capi_350e1a52217d7469"></a>
## `crypto_aead_aes256gcm_decrypt_detached_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ctx_` | `c.lmx_base_libsodium_readonly_crypto_aead_aes256gcm_state_0d6225abd4` | — |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt_detached_afternm ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_decrypt_detached_afternm`](../crypto.lm2#L4105):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_ctx_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d467006fe7aaf24"></a>
## `crypto_aead_aes256gcm_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext, за которым следует authentication tag. |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для общего числа bytes ciphertext и tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aes256gcm_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aes256gcm_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_encrypt`](../crypto.lm2#L4316):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L67) · [aead_aes256gcm_aesni.c:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L779)


<a id="method-capi_2750d89a355efd84"></a>
## `crypto_aead_aes256gcm_encrypt_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ctx_` | `c.lmx_base_libsodium_readonly_crypto_aead_aes256gcm_state_0d6225abd4` | — |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt_afternm ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_encrypt_afternm`](../crypto.lm2#L3368):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt_afternm(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b464d8ca7acf549c"></a>
## `crypto_aead_aes256gcm_encrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно в mac. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_aead_aes256gcm_ABYTES bytes. |
| `maclen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа bytes созданного authentication tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_aes256gcm_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_aes256gcm_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_encrypt_detached`](../crypto.lm2#L4211):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L91) · [aead_aes256gcm_aesni.c:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L797)


<a id="method-capi_34de0f0bf802107f"></a>
## `crypto_aead_aes256gcm_encrypt_detached_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `maclen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ctx_` | `c.lmx_base_libsodium_readonly_crypto_aead_aes256gcm_state_0d6225abd4` | — |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt_detached_afternm ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_encrypt_detached_afternm`](../crypto.lm2#L3396):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1efa0bec8bfba28"></a>
## `crypto_aead_aes256gcm_is_available`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_is_available ( void )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_aes256gcm_is_available`](../crypto.lm2#L6196):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_is_available()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5337de51a218b22"></a>
## `crypto_aead_aes256gcm_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aes256gcm_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aes256gcm_keybytes`](../crypto.lm2#L6289):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5add172d04cf8753"></a>
## `crypto_aead_aes256gcm_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_aead_aes256gcm_KEYBYTES_ba1f5bb2d8` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_aead_aes256gcm_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_aead_aes256gcm_keygen ( unsigned char k [ crypto_aead_aes256gcm_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_aead_aes256gcm_keygen`](../crypto.lm2#L1902):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L172) · [aead_aes256gcm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aead_aes256gcm.c#L44)


<a id="method-capi_12161dbaef549de4"></a>
## `crypto_aead_aes256gcm_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aes256gcm_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aes256gcm_messagebytes_max`](../crypto.lm2#L6294):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b00bbf2c9a875b7"></a>
## `crypto_aead_aes256gcm_npubbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aes256gcm_npubbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aes256gcm_npubbytes`](../crypto.lm2#L6299):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_npubbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e5cf7986cad45b5"></a>
## `crypto_aead_aes256gcm_nsecbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aes256gcm_nsecbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aes256gcm_nsecbytes`](../crypto.lm2#L6304):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_nsecbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f87534e6d17b012"></a>
## `crypto_aead_aes256gcm_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aes256gcm_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_aes256gcm_statebytes`](../crypto.lm2#L6309):**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec6b500cab4b0b8c"></a>
## `crypto_aead_chacha20poly1305_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_abytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_abytes`](../crypto.lm2#L6314):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b7373d84e33805e"></a>
## `crypto_aead_chacha20poly1305_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа восстановленных bytes plaintext. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext, за которым следует authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число входных bytes в c, включая добавленный authentication tag. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_decrypt`](../crypto.lm2#L3815):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L128) · [aead_chacha20poly1305.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L218)


<a id="method-capi_00a8cb4abd18f3be"></a>
## `crypto_aead_chacha20poly1305_decrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; authentication tag передаётся отдельно. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельно передаваемого tag. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_aead_chacha20poly1305_ABYTES bytes. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_decrypt_detached`](../crypto.lm2#L4053):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L153) · [aead_chacha20poly1305.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L167)


<a id="method-capi_ceba091c0f8ab8aa"></a>
## `crypto_aead_chacha20poly1305_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext, за которым следует authentication tag. |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для общего числа bytes ciphertext и tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_encrypt`](../crypto.lm2#L4329):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L116) · [aead_chacha20poly1305.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L61)


<a id="method-capi_7ca1f5f2c43f85f2"></a>
## `crypto_aead_chacha20poly1305_encrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно в mac. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_aead_chacha20poly1305_ABYTES bytes. |
| `maclen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа bytes созданного authentication tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_encrypt_detached`](../crypto.lm2#L4225):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L140) · [aead_chacha20poly1305.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L21)


<a id="method-capi_6e07036557a8bbd2"></a>
## `crypto_aead_chacha20poly1305_ietf_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_abytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_abytes`](../crypto.lm2#L6319):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd0e8b1931f5a43c"></a>
## `crypto_aead_chacha20poly1305_ietf_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа восстановленных bytes plaintext. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext, за которым следует authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число входных bytes в c, включая добавленный authentication tag. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt`](../crypto.lm2#L3828):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L52) · [aead_chacha20poly1305.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L303)


<a id="method-capi_c57a7db260736bf5"></a>
## `crypto_aead_chacha20poly1305_ietf_decrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; authentication tag передаётся отдельно. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельно передаваемого tag. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_aead_chacha20poly1305_ietf_ABYTES bytes. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../crypto.lm2#L4066):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L77) · [aead_chacha20poly1305.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L248)


<a id="method-capi_0cedb5d10010128c"></a>
## `crypto_aead_chacha20poly1305_ietf_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext, за которым следует authentication tag. |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для общего числа bytes ciphertext и tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt`](../crypto.lm2#L4342):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L40) · [aead_chacha20poly1305.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L136)


<a id="method-capi_3f177981f2947abb"></a>
## `crypto_aead_chacha20poly1305_ietf_encrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно в mac. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_aead_chacha20poly1305_ietf_ABYTES bytes. |
| `maclen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа bytes созданного authentication tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_chacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_chacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../crypto.lm2#L4239):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L64) · [aead_chacha20poly1305.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L92)


<a id="method-capi_4760d4992a0c11b3"></a>
## `crypto_aead_chacha20poly1305_ietf_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_keybytes ( void )
```

-- Конструкция IETF ChaCha20-Poly1305 с одноразовым номером 96 и внутренним счетчиком 32 --

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_keybytes`](../crypto.lm2#L6325):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L14) · [crypto_aead_chacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L18)


<a id="method-capi_ef5575b85e0ed58f"></a>
## `crypto_aead_chacha20poly1305_ietf_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_aead_chacha20poly1305_ietf__dd6e575922` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_aead_chacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_aead_chacha20poly1305_ietf_keygen ( unsigned char k [ crypto_aead_chacha20poly1305_ietf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_keygen`](../crypto.lm2#L1920):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L89) · [aead_chacha20poly1305.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L362)


<a id="method-capi_0acf9f8bb81a184e"></a>
## `crypto_aead_chacha20poly1305_ietf_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../crypto.lm2#L6330):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5b66c71123bc8d6"></a>
## `crypto_aead_chacha20poly1305_ietf_npubbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_npubbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_npubbytes`](../crypto.lm2#L6335):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_npubbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52eb74c033f5628e"></a>
## `crypto_aead_chacha20poly1305_ietf_nsecbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_nsecbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_ietf_nsecbytes`](../crypto.lm2#L6340):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_nsecbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aba3d3ddede0c026"></a>
## `crypto_aead_chacha20poly1305_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_keybytes ( void )
```

-- Оригинальная конструкция ChaCha20-Poly1305 с одноразовым номером 64 и внутренним счетчиком 64 --

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_keybytes`](../crypto.lm2#L6346):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L92) · [crypto_aead_chacha20poly1305.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L96)


<a id="method-capi_8c3d884aa974354e"></a>
## `crypto_aead_chacha20poly1305_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_aead_chacha20poly1305_KEYBY_a203832fc7` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_aead_chacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_aead_chacha20poly1305_keygen ( unsigned char k [ crypto_aead_chacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_aead_chacha20poly1305_keygen`](../crypto.lm2#L1911):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L165) · [aead_chacha20poly1305.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L398)


<a id="method-capi_32a4e02e87c4643f"></a>
## `crypto_aead_chacha20poly1305_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_messagebytes_max`](../crypto.lm2#L6351):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ebb345bc12dc41d"></a>
## `crypto_aead_chacha20poly1305_npubbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_npubbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_npubbytes`](../crypto.lm2#L6356):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_npubbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5016d86443e6d096"></a>
## `crypto_aead_chacha20poly1305_nsecbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_nsecbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_chacha20poly1305_nsecbytes`](../crypto.lm2#L6361):**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_nsecbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7806ee22f48ef193"></a>
## `crypto_aead_xchacha20poly1305_ietf_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_xchacha20poly1305_ietf_abytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_abytes`](../crypto.lm2#L6366):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1ebe79f80a49c2d"></a>
## `crypto_aead_xchacha20poly1305_ietf_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа восстановленных bytes plaintext. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext, за которым следует authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число входных bytes в c, включая добавленный authentication tag. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_xchacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_xchacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt`](../crypto.lm2#L3841):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L48) · [aead_xchacha20poly1305.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L200)


<a id="method-capi_6696d433f10c6184"></a>
## `crypto_aead_xchacha20poly1305_ietf_decrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `nsec` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; authentication tag передаётся отдельно. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельно передаваемого tag. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_aead_xchacha20poly1305_ietf_ABYTES bytes. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_xchacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_xchacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../crypto.lm2#L4079):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L73) · [aead_xchacha20poly1305.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L176)


<a id="method-capi_428380fd298fb245"></a>
## `crypto_aead_xchacha20poly1305_ietf_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext, за которым следует authentication tag. |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для общего числа bytes ciphertext и tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_xchacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_xchacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt`](../crypto.lm2#L4355):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L36) · [aead_xchacha20poly1305.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L148)


<a id="method-capi_43e86c805b324b8c"></a>
## `crypto_aead_xchacha20poly1305_ietf_encrypt_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно в mac. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_aead_xchacha20poly1305_ietf_ABYTES bytes. |
| `maclen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | [out] Необязательный output pointer для числа bytes созданного authentication tag. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Дополнительные данные для authentication без encryption. |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes дополнительных данных в ad. |
| `nsec` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL. |
| `npub` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public nonce для этой операции authenticated encryption. Требуется crypto_aead_xchacha20poly1305_ietf_NPUBBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_aead_xchacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../crypto.lm2#L4253):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L60) · [aead_xchacha20poly1305.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L122)


<a id="method-capi_736ce6f9652cffca"></a>
## `crypto_aead_xchacha20poly1305_ietf_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_xchacha20poly1305_ietf_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keybytes`](../crypto.lm2#L6371):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_163470819bd10f6a"></a>
## `crypto_aead_xchacha20poly1305_ietf_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_aead_xchacha20poly1305_ietf_ba18b0a38b` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_aead_xchacha20poly1305_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_aead_xchacha20poly1305_ietf_keygen ( unsigned char k [ crypto_aead_xchacha20poly1305_ietf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keygen`](../crypto.lm2#L1929):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L85) · [aead_xchacha20poly1305.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L259)


<a id="method-capi_7476a5909975ffaf"></a>
## `crypto_aead_xchacha20poly1305_ietf_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_xchacha20poly1305_ietf_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../crypto.lm2#L6376):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c997018cc8004543"></a>
## `crypto_aead_xchacha20poly1305_ietf_npubbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_xchacha20poly1305_ietf_npubbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_npubbytes`](../crypto.lm2#L6381):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_npubbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e9751b53d527f68"></a>
## `crypto_aead_xchacha20poly1305_ietf_nsecbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_xchacha20poly1305_ietf_nsecbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../crypto.lm2#L6386):**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0ba52ce84984f2c"></a>
## `crypto_auth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_auth_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth`](../crypto.lm2#L3666):**

```lm2
crypto\libsodium\crypto_auth(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L29) · [crypto_auth.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L24)


<a id="method-capi_26e022e0ce201d66"></a>
## `crypto_auth_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_bytes`](../crypto.lm2#L6391):**

```lm2
crypto\libsodium\crypto_auth_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15608a5ff450979b"></a>
## `crypto_auth_hmacsha256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_auth_hmacsha256_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_hmacsha256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha256`](../crypto.lm2#L3674):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L24) · [auth_hmacsha256.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L101)


<a id="method-capi_bb479689fe7f751f"></a>
## `crypto_auth_hmacsha256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha256_bytes`](../crypto.lm2#L6396):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8eefc3d4e6e8e138"></a>
## `crypto_auth_hmacsha256_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha256_state` | [inout] State incremental authentication calculation, завершаемого для получения tag. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_auth_hmacsha256_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_final ( crypto_auth_hmacsha256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha256_final`](../crypto.lm2#L5152):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L58) · [auth_hmacsha256.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L86)


<a id="method-capi_5c57e05a076ff78e"></a>
## `crypto_auth_hmacsha256_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha256_state` | [out] Объект state, инициализируемый для нового incremental authentication calculation. |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Bytes secret key для инициализации authentication state. |
| `keylen` | `size_t` | [in] Число bytes в key. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_init ( crypto_auth_hmacsha256_state * state , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha256_init`](../crypto.lm2#L5126):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_init(input_state input_key input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L47) · [auth_hmacsha256.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L38)


<a id="method-capi_0e083b2c7e1c12b4"></a>
## `crypto_auth_hmacsha256_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha256_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha256_keybytes`](../crypto.lm2#L6401):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af1b42114e9ab769"></a>
## `crypto_auth_hmacsha256_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_auth_hmacsha256_KEYBYTES_acd4aee9d5` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_auth_hmacsha256_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_auth_hmacsha256_keygen ( unsigned char k [ crypto_auth_hmacsha256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_auth_hmacsha256_keygen`](../crypto.lm2#L1947):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L63) · [auth_hmacsha256.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L31)


<a id="method-capi_96b912fbd8710d7d"></a>
## `crypto_auth_hmacsha256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha256_statebytes`](../crypto.lm2#L6406):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af8d29ede30e8ba5"></a>
## `crypto_auth_hmacsha256_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha256_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_update ( crypto_auth_hmacsha256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha256_update`](../crypto.lm2#L5140):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L52) · [auth_hmacsha256.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L77)


<a id="method-capi_d46596dc5f5c23c9"></a>
## `crypto_auth_hmacsha256_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Ожидаемый authentication tag для сравнения с tag, вычисленным для сообщения. Требуется crypto_auth_hmacsha256_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_hmacsha256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha256_verify`](../crypto.lm2#L2451):**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_verify(input_h input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L30) · [auth_hmacsha256.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L114)


<a id="method-capi_194eab06bed6c0fb"></a>
## `crypto_auth_hmacsha512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_auth_hmacsha512_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_hmacsha512_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512`](../crypto.lm2#L3682):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L24) · [auth_hmacsha512.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L101)


<a id="method-capi_154adb4b3bae77f3"></a>
## `crypto_auth_hmacsha512256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_auth_hmacsha512256_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_hmacsha512256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512256`](../crypto.lm2#L3690):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L24) · [auth_hmacsha512256.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L69)


<a id="method-capi_91dbbb81c5de9ef4"></a>
## `crypto_auth_hmacsha512256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha512256_bytes`](../crypto.lm2#L6411):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4274a469239859c"></a>
## `crypto_auth_hmacsha512256_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha512256_state` | [inout] State incremental authentication calculation, завершаемого для получения tag. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_auth_hmacsha512256_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_final ( crypto_auth_hmacsha512256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512256_final`](../crypto.lm2#L5192):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L54) · [auth_hmacsha512256.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L56)


<a id="method-capi_8eaaff07c0867f23"></a>
## `crypto_auth_hmacsha512256_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha512256_state` | [out] Объект state, инициализируемый для нового incremental authentication calculation. |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Bytes secret key для инициализации authentication state. |
| `keylen` | `size_t` | [in] Число bytes в key. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_init ( crypto_auth_hmacsha512256_state * state , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512256_init`](../crypto.lm2#L5166):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_init(input_state input_key input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L44) · [auth_hmacsha512256.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L39)


<a id="method-capi_035a9201a5bde98b"></a>
## `crypto_auth_hmacsha512256_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512256_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha512256_keybytes`](../crypto.lm2#L6416):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b8db7c5fdf895ec"></a>
## `crypto_auth_hmacsha512256_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_auth_hmacsha512256_KEYBYTES_feacfdeb76` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_auth_hmacsha512256_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_auth_hmacsha512256_keygen ( unsigned char k [ crypto_auth_hmacsha512256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_auth_hmacsha512256_keygen`](../crypto.lm2#L1956):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L58) · [auth_hmacsha512256.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L31)


<a id="method-capi_24b60472dcd94627"></a>
## `crypto_auth_hmacsha512256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha512256_statebytes`](../crypto.lm2#L6421):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d401919d355cdf1"></a>
## `crypto_auth_hmacsha512256_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha512256_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_update ( crypto_auth_hmacsha512256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512256_update`](../crypto.lm2#L5180):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L49) · [auth_hmacsha512256.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L47)


<a id="method-capi_ec45865cab411620"></a>
## `crypto_auth_hmacsha512256_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Ожидаемый authentication tag для сравнения с tag, вычисленным для сообщения. Требуется crypto_auth_hmacsha512256_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_hmacsha512256_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512256_verify`](../crypto.lm2#L2459):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_verify(input_h input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L30) · [auth_hmacsha512256.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L83)


<a id="method-capi_a8f4657e08dbc7f9"></a>
## `crypto_auth_hmacsha512_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha512_bytes`](../crypto.lm2#L6426):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a896eb390c4b60af"></a>
## `crypto_auth_hmacsha512_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha512_state` | [inout] State incremental authentication calculation, завершаемого для получения tag. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_auth_hmacsha512_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_final ( crypto_auth_hmacsha512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512_final`](../crypto.lm2#L5232):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L57) · [auth_hmacsha512.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L86)


<a id="method-capi_f4e15ae7dbe53b0c"></a>
## `crypto_auth_hmacsha512_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha512_state` | [out] Объект state, инициализируемый для нового incremental authentication calculation. |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Bytes secret key для инициализации authentication state. |
| `keylen` | `size_t` | [in] Число bytes в key. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_init ( crypto_auth_hmacsha512_state * state , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512_init`](../crypto.lm2#L5206):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_init(input_state input_key input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L47) · [auth_hmacsha512.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L38)


<a id="method-capi_710cae41e80c3892"></a>
## `crypto_auth_hmacsha512_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha512_keybytes`](../crypto.lm2#L6431):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cf75ed2c27946a2"></a>
## `crypto_auth_hmacsha512_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_auth_hmacsha512_KEYBYTES_f47ad1db3c` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_auth_hmacsha512_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_auth_hmacsha512_keygen ( unsigned char k [ crypto_auth_hmacsha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_auth_hmacsha512_keygen`](../crypto.lm2#L1965):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L61) · [auth_hmacsha512.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L31)


<a id="method-capi_f57a9f719c7bf6bb"></a>
## `crypto_auth_hmacsha512_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_hmacsha512_statebytes`](../crypto.lm2#L6436):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ccfb3e0fc234ed0f"></a>
## `crypto_auth_hmacsha512_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_auth_hmacsha512_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_update ( crypto_auth_hmacsha512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512_update`](../crypto.lm2#L5220):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L52) · [auth_hmacsha512.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L77)


<a id="method-capi_5854a33ab64cf428"></a>
## `crypto_auth_hmacsha512_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Ожидаемый authentication tag для сравнения с tag, вычисленным для сообщения. Требуется crypto_auth_hmacsha512_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_hmacsha512_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_hmacsha512_verify`](../crypto.lm2#L2467):**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_verify(input_h input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L30) · [auth_hmacsha512.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L114)


<a id="method-capi_f957b926af37c02a"></a>
## `crypto_auth_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_auth_keybytes`](../crypto.lm2#L6441):**

```lm2
crypto\libsodium\crypto_auth_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e85cab647dfbc680"></a>
## `crypto_auth_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_auth_KEYBYTES_18a62e6db3` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_auth_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_auth_keygen ( unsigned char k [ crypto_auth_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_auth_keygen`](../crypto.lm2#L1938):**

```lm2
crypto\libsodium\crypto_auth_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L39) · [crypto_auth.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L37)


<a id="method-capi_4bb59685766adba9"></a>
## `crypto_auth_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_auth_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_auth_primitive`](../crypto.lm2#L6060):**

```lm2
crypto\libsodium\crypto_auth_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f6a07b9818f271c"></a>
## `crypto_auth_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Ожидаемый authentication tag для сравнения с tag, вычисленным для сообщения. Требуется crypto_auth_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_auth_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_auth_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_auth_verify`](../crypto.lm2#L2475):**

```lm2
crypto\libsodium\crypto_auth_verify(input_h input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L34) · [crypto_auth.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L31)


<a id="method-capi_f7ea63dae2d65a18"></a>
## `crypto_box`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer ciphertext с padding; сначала BOXZEROBYTES zero bytes, затем authentication tag и зашифрованные данные. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer plaintext с обязательным начальным zero padding длиной ZEROBYTES. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в m, включая обязательный начальный zero padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key получателя для encryption сообщения. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key отправителя для authentication сообщения. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box`](../crypto.lm2#L2995):**

```lm2
crypto\libsodium\crypto_box(input_c input_m input_mlen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L151) · [crypto_box.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L101)


<a id="method-capi_25341e770e5b0e77"></a>
## `crypto_box_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer ciphertext с padding; сначала BOXZEROBYTES zero bytes, затем authentication tag и зашифрованные данные. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer plaintext с обязательным начальным zero padding длиной ZEROBYTES. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в m, включая обязательный начальный zero padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_afternm`](../crypto.lm2#L2617):**

```lm2
crypto\libsodium\crypto_box_afternm(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L163) · [crypto_box.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L85)


<a id="method-capi_cdf9fa6e3640be40"></a>
## `crypto_box_beforenm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для предварительно вычисленного shared key, используемого операциями afternm. Требуется crypto_box_BEFORENMBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key другой стороны для вывода shared key. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key для вывода shared key. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_beforenm ( unsigned char * k , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_beforenm`](../crypto.lm2#L3188):**

```lm2
crypto\libsodium\crypto_box_beforenm(input_k input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L95) · [crypto_box.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L78)


<a id="method-capi_96a8fd1c9797f2dc"></a>
## `crypto_box_beforenmbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_beforenmbytes ( void )
```

-- Интерфейс предварительных вычислений --

**Native result:** `size_t`.

**Форма вызова [`crypto_box_beforenmbytes`](../crypto.lm2#L6447):**

```lm2
crypto\libsodium\crypto_box_beforenmbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L88) · [crypto_box.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L92)


<a id="method-capi_90a67baf49fb8edb"></a>
## `crypto_box_boxzerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_boxzerobytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_boxzerobytes`](../crypto.lm2#L6452):**

```lm2
crypto\libsodium\crypto_box_boxzerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41dcaa3eab80c653"></a>
## `crypto_box_curve25519xchacha20poly1305_beforenm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для предварительно вычисленного shared key, используемого операциями afternm. Требуется crypto_box_curve25519xchacha20poly1305_BEFORENMBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key другой стороны для вывода shared key. Требуется crypto_box_curve25519xchacha20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key для вывода shared key. Требуется crypto_box_curve25519xchacha20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_beforenm ( unsigned char * k , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

-- Интерфейс предварительных вычислений --

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_beforenm`](../crypto.lm2#L3196):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenm(input_k input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L94) · [crypto_box_curve25519xchacha20poly1305.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L97) · [box_curve25519xchacha20poly1305.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L41)


<a id="method-capi_2c67e4ab2f235cfc"></a>
## `crypto_box_curve25519xchacha20poly1305_beforenmbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_beforenmbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../crypto.lm2#L6457):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenmbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d45aa3c512685a1d"></a>
## `crypto_box_curve25519xchacha20poly1305_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_box_curve25519xchacha20poly1305_MACBYTES bytes. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key получателя для encryption сообщения. Требуется crypto_box_curve25519xchacha20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key отправителя для authentication сообщения. Требуется crypto_box_curve25519xchacha20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_detached`](../crypto.lm2#L3418):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L75) · [box_curve25519xchacha20poly1305.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L66)


<a id="method-capi_3d799db22ce972c0"></a>
## `crypto_box_curve25519xchacha20poly1305_detached_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_box_curve25519xchacha20poly1305_MACBYTES bytes. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_curve25519xchacha20poly1305_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_detached_afternm ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_detached_afternm`](../crypto.lm2#L4125):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L119) · [box_curve25519xchacha20poly1305.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L58)


<a id="method-capi_be437771e8fa0d5b"></a>
## `crypto_box_curve25519xchacha20poly1305_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag, за которым следует ciphertext. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key получателя для encryption сообщения. Требуется crypto_box_curve25519xchacha20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key отправителя для authentication сообщения. Требуется crypto_box_curve25519xchacha20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_easy`](../crypto.lm2#L3005):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy(input_c input_m input_mlen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L57) · [box_curve25519xchacha20poly1305.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L101)


<a id="method-capi_63030973f7b3de83"></a>
## `crypto_box_curve25519xchacha20poly1305_easy_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag, за которым следует ciphertext. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_curve25519xchacha20poly1305_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_easy_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_easy_afternm`](../crypto.lm2#L2626):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy_afternm(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L103) · [box_curve25519xchacha20poly1305.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L87)


<a id="method-capi_e226c1c08335c0cc"></a>
## `crypto_box_curve25519xchacha20poly1305_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного public key. Требуется crypto_box_curve25519xchacha20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного secret key. Требуется crypto_box_curve25519xchacha20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_keypair`](../crypto.lm2#L1825):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L52) · [box_curve25519xchacha20poly1305.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L32)


<a id="method-capi_8a7ec65a5ae04e80"></a>
## `crypto_box_curve25519xchacha20poly1305_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_macbytes`](../crypto.lm2#L6462):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_macbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ca7ac853c782db8"></a>
## `crypto_box_curve25519xchacha20poly1305_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../crypto.lm2#L6467):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aba21e1f9fc78f1e"></a>
## `crypto_box_curve25519xchacha20poly1305_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_noncebytes`](../crypto.lm2#L6472):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e706948ccd5dcc2"></a>
## `crypto_box_curve25519xchacha20poly1305_open_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; tag передаётся отдельно. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_box_curve25519xchacha20poly1305_MACBYTES bytes. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельного tag. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key отправителя для authentication сообщения. Требуется crypto_box_curve25519xchacha20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key получателя для decryption сообщения. Требуется crypto_box_curve25519xchacha20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_detached`](../crypto.lm2#L4377):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L85) · [box_curve25519xchacha20poly1305.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L123)


<a id="method-capi_2ff4f378d382be1a"></a>
## `crypto_box_curve25519xchacha20poly1305_open_detached_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; tag передаётся отдельно. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_box_curve25519xchacha20poly1305_MACBYTES bytes. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельного tag. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_curve25519xchacha20poly1305_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_detached_afternm ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../crypto.lm2#L3144):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L128) · [box_curve25519xchacha20poly1305.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L114)


<a id="method-capi_2c86433b427f9950"></a>
## `crypto_box_curve25519xchacha20poly1305_open_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной authentication tag, за которым следует ciphertext. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число входных bytes, включая authentication tag перед ciphertext. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key отправителя для authentication сообщения. Требуется crypto_box_curve25519xchacha20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key получателя для decryption сообщения. Требуется crypto_box_curve25519xchacha20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_easy`](../crypto.lm2#L3044):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L66) · [box_curve25519xchacha20poly1305.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L155)


<a id="method-capi_03dd7d2e601bd5bb"></a>
## `crypto_box_curve25519xchacha20poly1305_open_easy_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной authentication tag, за которым следует ciphertext. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число входных bytes, включая authentication tag перед ciphertext. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_curve25519xchacha20poly1305_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_easy_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../crypto.lm2#L2769):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy_afternm(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L111) · [box_curve25519xchacha20poly1305.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L142)


<a id="method-capi_33736fcbab0ae76f"></a>
## `crypto_box_curve25519xchacha20poly1305_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_publickeybytes`](../crypto.lm2#L6477):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_659a4df01dede12b"></a>
## `crypto_box_curve25519xchacha20poly1305_seal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_seal ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_seal`](../crypto.lm2#L3643):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal(input_c input_m input_mlen input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a43699e8e2c3c758"></a>
## `crypto_box_curve25519xchacha20poly1305_seal_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_seal_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_seal_open`](../crypto.lm2#L2849):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal_open(input_m input_c input_clen input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d43b81ae49224387"></a>
## `crypto_box_curve25519xchacha20poly1305_sealbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_sealbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_sealbytes`](../crypto.lm2#L6482):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_sealbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a05c2d4f2428c4d"></a>
## `crypto_box_curve25519xchacha20poly1305_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../crypto.lm2#L6487):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0918f49e4a3f42c"></a>
## `crypto_box_curve25519xchacha20poly1305_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного public key. Требуется crypto_box_curve25519xchacha20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного secret key. Требуется crypto_box_curve25519xchacha20poly1305_SECRETKEYBYTES bytes. |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Seed, из которого детерминированно выводится одна и та же key pair. Требуется crypto_box_curve25519xchacha20poly1305_SEEDBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_seed_keypair`](../crypto.lm2#L4415):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L46) · [box_curve25519xchacha20poly1305.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c#L18)


<a id="method-capi_b9bdc843978416e5"></a>
## `crypto_box_curve25519xchacha20poly1305_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xchacha20poly1305_seedbytes`](../crypto.lm2#L6492):**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80fa07e9c5887cac"></a>
## `crypto_box_curve25519xsalsa20poly1305`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer ciphertext с padding; сначала BOXZEROBYTES zero bytes, затем authentication tag и зашифрованные данные. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer plaintext с обязательным начальным zero padding длиной ZEROBYTES. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в m, включая обязательный начальный zero padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xsalsa20poly1305_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key получателя для encryption сообщения. Требуется crypto_box_curve25519xsalsa20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key отправителя для authentication сообщения. Требуется crypto_box_curve25519xsalsa20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305 ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305`](../crypto.lm2#L3015):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305(input_c input_m input_mlen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L75) · [box_curve25519xsalsa20poly1305.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c#L72)


<a id="method-capi_2d54e27c6bb58565"></a>
## `crypto_box_curve25519xsalsa20poly1305_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer ciphertext с padding; сначала BOXZEROBYTES zero bytes, затем authentication tag и зашифрованные данные. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer plaintext с обязательным начальным zero padding длиной ZEROBYTES. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в m, включая обязательный начальный zero padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xsalsa20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_curve25519xsalsa20poly1305_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_afternm`](../crypto.lm2#L2635):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_afternm(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L93) · [box_curve25519xsalsa20poly1305.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c#L52)


<a id="method-capi_3366708b2ccf973a"></a>
## `crypto_box_curve25519xsalsa20poly1305_beforenm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для предварительно вычисленного shared key, используемого операциями afternm. Требуется crypto_box_curve25519xsalsa20poly1305_BEFORENMBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key другой стороны для вывода shared key. Требуется crypto_box_curve25519xsalsa20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key для вывода shared key. Требуется crypto_box_curve25519xsalsa20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_beforenm ( unsigned char * k , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_beforenm`](../crypto.lm2#L3203):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_beforenm(input_k input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L57) · [box_curve25519xsalsa20poly1305.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c#L35)


<a id="method-capi_40484ea358fb6f45"></a>
## `crypto_box_curve25519xsalsa20poly1305_beforenmbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_beforenmbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../crypto.lm2#L6497):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_beforenmbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6adce4a84795977"></a>
## `crypto_box_curve25519xsalsa20poly1305_boxzerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_boxzerobytes ( void )
```

-- Интерфейс совместимости с NaCl ; Требует заполнения -

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../crypto.lm2#L6503):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L62) · [crypto_box_curve25519xsalsa20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L66)


<a id="method-capi_b97195cdce7d0e58"></a>
## `crypto_box_curve25519xsalsa20poly1305_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного public key. Требуется crypto_box_curve25519xsalsa20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного secret key. Требуется crypto_box_curve25519xsalsa20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_keypair`](../crypto.lm2#L1831):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L52) · [box_curve25519xsalsa20poly1305.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c#L26)


<a id="method-capi_28b74d98f44e99ff"></a>
## `crypto_box_curve25519xsalsa20poly1305_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_macbytes`](../crypto.lm2#L6508):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_macbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90af8c1dcbe8bebd"></a>
## `crypto_box_curve25519xsalsa20poly1305_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../crypto.lm2#L6513):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0118b0c7ceb0d399"></a>
## `crypto_box_curve25519xsalsa20poly1305_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_noncebytes`](../crypto.lm2#L6518):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5b760a9e7fbb651"></a>
## `crypto_box_curve25519xsalsa20poly1305_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer plaintext с сохранённым начальным zero padding длиной ZEROBYTES. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer ciphertext с padding, включая начальные BOXZEROBYTES zero bytes и authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в buffer ciphertext c с padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xsalsa20poly1305_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key отправителя для authentication сообщения. Требуется crypto_box_curve25519xsalsa20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key получателя для decryption сообщения. Требуется crypto_box_curve25519xsalsa20poly1305_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_open`](../crypto.lm2#L3054):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open(input_m input_c input_clen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L84) · [box_curve25519xsalsa20poly1305.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c#L91)


<a id="method-capi_e63569c31022dede"></a>
## `crypto_box_curve25519xsalsa20poly1305_open_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer plaintext с сохранённым начальным zero padding длиной ZEROBYTES. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer ciphertext с padding, включая начальные BOXZEROBYTES zero bytes и authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в buffer ciphertext c с padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_curve25519xsalsa20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_curve25519xsalsa20poly1305_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_open_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_open_afternm`](../crypto.lm2#L2778):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open_afternm(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L101) · [box_curve25519xsalsa20poly1305.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c#L62)


<a id="method-capi_a24c0e4da2500fc0"></a>
## `crypto_box_curve25519xsalsa20poly1305_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../crypto.lm2#L6523):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba4499e170d8b35a"></a>
## `crypto_box_curve25519xsalsa20poly1305_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../crypto.lm2#L6528):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c231c86d93785601"></a>
## `crypto_box_curve25519xsalsa20poly1305_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного public key. Требуется crypto_box_curve25519xsalsa20poly1305_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного secret key. Требуется crypto_box_curve25519xsalsa20poly1305_SECRETKEYBYTES bytes. |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Seed, из которого детерминированно выводится одна и та же key pair. Требуется crypto_box_curve25519xsalsa20poly1305_SEEDBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../crypto.lm2#L4422):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L46) · [box_curve25519xsalsa20poly1305.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c#L12)


<a id="method-capi_488be996e0cb2de9"></a>
## `crypto_box_curve25519xsalsa20poly1305_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_seedbytes`](../crypto.lm2#L6533):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9da792742a5c7c2c"></a>
## `crypto_box_curve25519xsalsa20poly1305_zerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_zerobytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_curve25519xsalsa20poly1305_zerobytes`](../crypto.lm2#L6538):**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_zerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84443439cbccdad9"></a>
## `crypto_box_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_box_MACBYTES bytes. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key получателя для encryption сообщения. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key отправителя для authentication сообщения. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_detached`](../crypto.lm2#L3429):**

```lm2
crypto\libsodium\crypto_box_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L73) · [crypto_box_easy.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L21)


<a id="method-capi_ef569d53e6e290da"></a>
## `crypto_box_detached_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_box_MACBYTES bytes. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_detached_afternm ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_detached_afternm`](../crypto.lm2#L4135):**

```lm2
crypto\libsodium\crypto_box_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L111) · [crypto_box_easy.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L13)


<a id="method-capi_61dfce327634c93c"></a>
## `crypto_box_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag, за которым следует ciphertext. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key получателя для encryption сообщения. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key отправителя для authentication сообщения. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_easy`](../crypto.lm2#L3025):**

```lm2
crypto\libsodium\crypto_box_easy(input_c input_m input_mlen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L61) · [crypto_box_easy.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L52)


<a id="method-capi_fb36dd3c87632f7d"></a>
## `crypto_box_easy_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag, за которым следует ciphertext. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_easy_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_easy_afternm`](../crypto.lm2#L2644):**

```lm2
crypto\libsodium\crypto_box_easy_afternm(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L100) · [crypto_box_easy.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L40)


<a id="method-capi_8880c0e4885b1f72"></a>
## `crypto_box_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного public key. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного secret key. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_keypair`](../crypto.lm2#L1837):**

```lm2
crypto\libsodium\crypto_box_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L57) · [crypto_box.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L72)


<a id="method-capi_5677616029ea101c"></a>
## `crypto_box_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_macbytes`](../crypto.lm2#L6543):**

```lm2
crypto\libsodium\crypto_box_macbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_040b59364b040e34"></a>
## `crypto_box_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_messagebytes_max`](../crypto.lm2#L6548):**

```lm2
crypto\libsodium\crypto_box_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_680d0db8ab601f4e"></a>
## `crypto_box_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_noncebytes`](../crypto.lm2#L6553):**

```lm2
crypto\libsodium\crypto_box_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ede653abf675cd3e"></a>
## `crypto_box_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer plaintext с сохранённым начальным zero padding длиной ZEROBYTES. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer ciphertext с padding, включая начальные BOXZEROBYTES zero bytes и authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в buffer ciphertext c с padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key отправителя для authentication сообщения. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key получателя для decryption сообщения. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_open`](../crypto.lm2#L3064):**

```lm2
crypto\libsodium\crypto_box_open(input_m input_c input_clen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L157) · [crypto_box.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L109)


<a id="method-capi_e599498ea4abe2aa"></a>
## `crypto_box_open_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer plaintext с сохранённым начальным zero padding длиной ZEROBYTES. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer ciphertext с padding, включая начальные BOXZEROBYTES zero bytes и authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в buffer ciphertext c с padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_open_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_open_afternm`](../crypto.lm2#L2787):**

```lm2
crypto\libsodium\crypto_box_open_afternm(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L168) · [crypto_box.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L93)


<a id="method-capi_23c0782bfa09636a"></a>
## `crypto_box_open_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; tag передаётся отдельно. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_box_MACBYTES bytes. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельного tag. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key отправителя для authentication сообщения. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key получателя для decryption сообщения. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_open_detached`](../crypto.lm2#L4388):**

```lm2
crypto\libsodium\crypto_box_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L80) · [crypto_box_easy.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L74)


<a id="method-capi_d89f88b5f169fb6a"></a>
## `crypto_box_open_detached_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; tag передаётся отдельно. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_box_MACBYTES bytes. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельного tag. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_open_detached_afternm ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_open_detached_afternm`](../crypto.lm2#L3154):**

```lm2
crypto\libsodium\crypto_box_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L117) · [crypto_box_easy.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L64)


<a id="method-capi_1a2749c1c87cd27d"></a>
## `crypto_box_open_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной authentication tag, за которым следует ciphertext. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число входных bytes, включая authentication tag перед ciphertext. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Public key отправителя для authentication сообщения. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Собственный secret key получателя для decryption сообщения. Требуется crypto_box_SECRETKEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_open_easy`](../crypto.lm2#L3074):**

```lm2
crypto\libsodium\crypto_box_open_easy(input_m input_c input_clen input_n input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L67) · [crypto_box_easy.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L105)


<a id="method-capi_e72706bb6d951477"></a>
## `crypto_box_open_easy_afternm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной authentication tag, за которым следует ciphertext. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число входных bytes, включая authentication tag перед ciphertext. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_box_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Shared key, ранее вычисленный соответствующей операцией beforenm. Требуется crypto_box_BEFORENMBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_open_easy_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_open_easy_afternm`](../crypto.lm2#L2796):**

```lm2
crypto\libsodium\crypto_box_open_easy_afternm(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L105) · [crypto_box_easy.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L92)


<a id="method-capi_63329f1af3265a81"></a>
## `crypto_box_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_box_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_box_primitive`](../crypto.lm2#L6065):**

```lm2
crypto\libsodium\crypto_box_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96d992bdc4473110"></a>
## `crypto_box_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_publickeybytes`](../crypto.lm2#L6558):**

```lm2
crypto\libsodium\crypto_box_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f90dc5fe63b38a0"></a>
## `crypto_box_seal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_box_seal ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_seal`](../crypto.lm2#L3651):**

```lm2
crypto\libsodium\crypto_box_seal(input_c input_m input_mlen input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e770a2403075e51c"></a>
## `crypto_box_seal_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_box_seal_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_seal_open`](../crypto.lm2#L2858):**

```lm2
crypto\libsodium\crypto_box_seal_open(input_m input_c input_clen input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39d9f51ab3f8ce99"></a>
## `crypto_box_sealbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_sealbytes ( void )
```

-- Эфемерный интерфейс SK --

**Native result:** `size_t`.

**Форма вызова [`crypto_box_sealbytes`](../crypto.lm2#L6564):**

```lm2
crypto\libsodium\crypto_box_sealbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L123) · [crypto_box.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L127)


<a id="method-capi_d73c82280fd71d0d"></a>
## `crypto_box_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_secretkeybytes`](../crypto.lm2#L6569):**

```lm2
crypto\libsodium\crypto_box_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9e73ef4971ef6e6"></a>
## `crypto_box_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного public key. Требуется crypto_box_PUBLICKEYBYTES bytes. |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного secret key. Требуется crypto_box_SECRETKEYBYTES bytes. |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Seed, из которого детерминированно выводится одна и та же key pair. Требуется crypto_box_SEEDBYTES bytes. |

```c
SODIUM_EXPORT int crypto_box_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_box_seed_keypair`](../crypto.lm2#L4429):**

```lm2
crypto\libsodium\crypto_box_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L52) · [crypto_box.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L65)


<a id="method-capi_604567f425eeb66d"></a>
## `crypto_box_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_box_seedbytes`](../crypto.lm2#L6574):**

```lm2
crypto\libsodium\crypto_box_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91a7712d6e64cd44"></a>
## `crypto_box_zerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_zerobytes ( void )
```

-- Интерфейс совместимости с NaCl ; Требует заполнения -

**Native result:** `size_t`.

**Форма вызова [`crypto_box_zerobytes`](../crypto.lm2#L6580):**

```lm2
crypto\libsodium\crypto_box_zerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L140) · [crypto_box.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L144)


<a id="method-capi_1edd54cdf12b2223"></a>
## `crypto_core_ed25519_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `q` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ed25519_add ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ed25519_add`](../crypto.lm2#L3261):**

```lm2
crypto\libsodium\crypto_core_ed25519_add(input_r input_p input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e7670a67d0de050"></a>
## `crypto_core_ed25519_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ed25519_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ed25519_bytes`](../crypto.lm2#L6585):**

```lm2
crypto\libsodium\crypto_core_ed25519_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e339f142f3fe12b"></a>
## `crypto_core_ed25519_from_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `h` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ed25519_from_hash ( unsigned char * p , const unsigned char * h ) __attribute__ ( ( nonnull ) ) __attribute__ ( ( deprecated ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова [`crypto_core_ed25519_from_hash`](../crypto.lm2#L3516):**

```lm2
crypto\libsodium\crypto_core_ed25519_from_hash(input_p input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_ed25519.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L73) · [crypto_core_ed25519.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L54)


<a id="method-capi_9566338db6c46a1d"></a>
## `crypto_core_ed25519_from_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `r` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ed25519_from_uniform ( unsigned char * p , const unsigned char * r ) __attribute__ ( ( nonnull ) )
```

Уведомление об удалении: эта function недокументирована и помечена как устаревшая начиная с 2019. Оно будет удалено. binding не должны ссылаться на него.

**Native result:** `int`.

**Форма вызова [`crypto_core_ed25519_from_uniform`](../crypto.lm2#L3540):**

```lm2
crypto\libsodium\crypto_core_ed25519_from_uniform(input_p input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L45) · [crypto_core_ed25519.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L50)


<a id="method-capi_32908c08ebb373fc"></a>
## `crypto_core_ed25519_hashbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ed25519_hashbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ed25519_hashbytes`](../crypto.lm2#L6590):**

```lm2
crypto\libsodium\crypto_core_ed25519_hashbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28b967732bb4b42f"></a>
## `crypto_core_ed25519_is_valid_point`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ed25519_is_valid_point ( const unsigned char * p ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ed25519_is_valid_point`](../crypto.lm2#L1771):**

```lm2
crypto\libsodium\crypto_core_ed25519_is_valid_point(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9cb3e7a9eaa5191"></a>
## `crypto_core_ed25519_nonreducedscalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ed25519_nonreducedscalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ed25519_nonreducedscalarbytes`](../crypto.lm2#L6595):**

```lm2
crypto\libsodium\crypto_core_ed25519_nonreducedscalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8985f5e5fc4263ad"></a>
## `crypto_core_ed25519_random`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_random ( unsigned char * p ) __attribute__ ( ( nonnull ) )
```

LCOV_EXCL_STOP

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_random`](../crypto.lm2#L1809):**

```lm2
crypto\libsodium\crypto_core_ed25519_random(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_ed25519.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L81) · [crypto_core_ed25519.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L58)


<a id="method-capi_fa38461222462ad6"></a>
## `crypto_core_ed25519_scalar_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_add ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_scalar_add`](../crypto.lm2#L3307):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_add(input_z input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4ce162dd678d5ff"></a>
## `crypto_core_ed25519_scalar_complement`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `comp` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_complement ( unsigned char * comp , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_scalar_complement`](../crypto.lm2#L3460):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_complement(input_comp input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76421f214fef5522"></a>
## `crypto_core_ed25519_scalar_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `recip` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ed25519_scalar_invert ( unsigned char * recip , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ed25519_scalar_invert`](../crypto.lm2#L3592):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_invert(input_recip input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cf363b04ce9f88d"></a>
## `crypto_core_ed25519_scalar_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_mul ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_scalar_mul`](../crypto.lm2#L3314):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_mul(input_z input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efd1119ea003e1cf"></a>
## `crypto_core_ed25519_scalar_negate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `neg` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_negate ( unsigned char * neg , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_scalar_negate`](../crypto.lm2#L3498):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_negate(input_neg input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_defca0679ddc5cc2"></a>
## `crypto_core_ed25519_scalar_random`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_random ( unsigned char * r ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_scalar_random`](../crypto.lm2#L1870):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_random(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00db3485b0d7759e"></a>
## `crypto_core_ed25519_scalar_reduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_reduce ( unsigned char * r , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

Интервал `s`, из которого производится выборка, должен содержать не менее 317 bit, чтобы обеспечить почти единообразие `r` по сравнению с `L`.

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_scalar_reduce`](../crypto.lm2#L3609):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_reduce(input_r input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L92) · [crypto_core_ed25519.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L97)


<a id="method-capi_a67842aa64e5e04b"></a>
## `crypto_core_ed25519_scalar_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_sub ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ed25519_scalar_sub`](../crypto.lm2#L3321):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_sub(input_z input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68eab4eb1d113d81"></a>
## `crypto_core_ed25519_scalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ed25519_scalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ed25519_scalarbytes`](../crypto.lm2#L6600):**

```lm2
crypto\libsodium\crypto_core_ed25519_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_067129486c90a05a"></a>
## `crypto_core_ed25519_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `q` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ed25519_sub ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ed25519_sub`](../crypto.lm2#L3268):**

```lm2
crypto\libsodium\crypto_core_ed25519_sub(input_r input_p input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_373b222e083552bf"></a>
## `crypto_core_ed25519_uniformbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ed25519_uniformbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ed25519_uniformbytes`](../crypto.lm2#L6605):**

```lm2
crypto\libsodium\crypto_core_ed25519_uniformbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f3b1bfa47d9649d"></a>
## `crypto_core_hchacha20`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_hchacha20 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_hchacha20`](../crypto.lm2#L3090):**

```lm2
crypto\libsodium\crypto_core_hchacha20(input_out input_in input_k input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_hchacha20.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_206212b173409fff"></a>
## `crypto_core_hchacha20_constbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hchacha20_constbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hchacha20_constbytes`](../crypto.lm2#L6610):**

```lm2
crypto\libsodium\crypto_core_hchacha20_constbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hchacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_549267bcd2933f29"></a>
## `crypto_core_hchacha20_inputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hchacha20_inputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hchacha20_inputbytes`](../crypto.lm2#L6615):**

```lm2
crypto\libsodium\crypto_core_hchacha20_inputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hchacha20.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0894491ba821875"></a>
## `crypto_core_hchacha20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hchacha20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hchacha20_keybytes`](../crypto.lm2#L6620):**

```lm2
crypto\libsodium\crypto_core_hchacha20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hchacha20.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d99c88e9a18b73a"></a>
## `crypto_core_hchacha20_outputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hchacha20_outputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hchacha20_outputbytes`](../crypto.lm2#L6625):**

```lm2
crypto\libsodium\crypto_core_hchacha20_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hchacha20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a9a5444b7022c9a"></a>
## `crypto_core_hsalsa20`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_hsalsa20 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

версия 20080912 DJ Bernstein Общественное достояние.

**Native result:** `int`.

**Форма вызова [`crypto_core_hsalsa20`](../crypto.lm2#L3099):**

```lm2
crypto\libsodium\crypto_core_hsalsa20(input_out input_in input_k input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_hsalsa20_ref2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/hsalsa20/ref2/core_hsalsa20_ref2.c#L1) · [crypto_core_hsalsa20.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L28)


<a id="method-capi_82855fe6662d504e"></a>
## `crypto_core_hsalsa20_constbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hsalsa20_constbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hsalsa20_constbytes`](../crypto.lm2#L6630):**

```lm2
crypto\libsodium\crypto_core_hsalsa20_constbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hsalsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e4f35127a90479e"></a>
## `crypto_core_hsalsa20_inputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hsalsa20_inputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hsalsa20_inputbytes`](../crypto.lm2#L6635):**

```lm2
crypto\libsodium\crypto_core_hsalsa20_inputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hsalsa20.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6192808ca2fd20fe"></a>
## `crypto_core_hsalsa20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hsalsa20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hsalsa20_keybytes`](../crypto.lm2#L6640):**

```lm2
crypto\libsodium\crypto_core_hsalsa20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hsalsa20.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ae86fccd823f1a0"></a>
## `crypto_core_hsalsa20_outputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_hsalsa20_outputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_hsalsa20_outputbytes`](../crypto.lm2#L6645):**

```lm2
crypto\libsodium\crypto_core_hsalsa20_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hsalsa20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd746443603983d8"></a>
## `crypto_core_keccak1600_extract_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.lmx_base_libsodium_readonly_crypto_core_keccak1600_state_01fa538f20` | — |
| `bytes` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `offset` | `size_t` | — |
| `length` | `size_t` | — |

```c
SODIUM_EXPORT void crypto_core_keccak1600_extract_bytes ( const crypto_core_keccak1600_state * state , unsigned char * bytes , size_t offset , size_t length ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_keccak1600_extract_bytes`](../crypto.lm2#L2397):**

```lm2
crypto\libsodium\crypto_core_keccak1600_extract_bytes(input_state input_bytes input_offset input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_807fd9887812d7b3"></a>
## `crypto_core_keccak1600_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_core_keccak1600_state` | — |

```c
SODIUM_EXPORT void crypto_core_keccak1600_init ( crypto_core_keccak1600_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_keccak1600_init`](../crypto.lm2#L7890):**

```lm2
crypto\libsodium\crypto_core_keccak1600_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77de5e3beb292894"></a>
## `crypto_core_keccak1600_permute_12`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_core_keccak1600_state` | — |

```c
SODIUM_EXPORT void crypto_core_keccak1600_permute_12 ( crypto_core_keccak1600_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_keccak1600_permute_12`](../crypto.lm2#L7895):**

```lm2
crypto\libsodium\crypto_core_keccak1600_permute_12(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2fba2af27313a62"></a>
## `crypto_core_keccak1600_permute_24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_core_keccak1600_state` | — |

```c
SODIUM_EXPORT void crypto_core_keccak1600_permute_24 ( crypto_core_keccak1600_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_keccak1600_permute_24`](../crypto.lm2#L7900):**

```lm2
crypto\libsodium\crypto_core_keccak1600_permute_24(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6146eb8bcf25c1c2"></a>
## `crypto_core_keccak1600_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_keccak1600_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_keccak1600_statebytes`](../crypto.lm2#L6650):**

```lm2
crypto\libsodium\crypto_core_keccak1600_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_keccak1600.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f97ea33bfc7bf0d5"></a>
## `crypto_core_keccak1600_xor_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_core_keccak1600_state` | — |
| `bytes` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `offset` | `size_t` | — |
| `length` | `size_t` | — |

```c
SODIUM_EXPORT void crypto_core_keccak1600_xor_bytes ( crypto_core_keccak1600_state * state , const unsigned char * bytes , size_t offset , size_t length ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_keccak1600_xor_bytes`](../crypto.lm2#L5247):**

```lm2
crypto\libsodium\crypto_core_keccak1600_xor_bytes(input_state input_bytes input_offset input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa09f55e4f29a9af"></a>
## `crypto_core_ristretto255_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `q` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ristretto255_add ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ristretto255_add`](../crypto.lm2#L3275):**

```lm2
crypto\libsodium\crypto_core_ristretto255_add(input_r input_p input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d86b97837ee45d8"></a>
## `crypto_core_ristretto255_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ristretto255_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ristretto255_bytes`](../crypto.lm2#L6655):**

```lm2
crypto\libsodium\crypto_core_ristretto255_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4f00f67c2fa2cc5"></a>
## `crypto_core_ristretto255_from_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `r` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ristretto255_from_hash ( unsigned char * p , const unsigned char * r ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ristretto255_from_hash`](../crypto.lm2#L3546):**

```lm2
crypto\libsodium\crypto_core_ristretto255_from_hash(input_p input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5934a33e30e39748"></a>
## `crypto_core_ristretto255_hashbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ristretto255_hashbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ristretto255_hashbytes`](../crypto.lm2#L6660):**

```lm2
crypto\libsodium\crypto_core_ristretto255_hashbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1428480f3d53039"></a>
## `crypto_core_ristretto255_is_valid_point`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ristretto255_is_valid_point ( const unsigned char * p ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ristretto255_is_valid_point`](../crypto.lm2#L1776):**

```lm2
crypto\libsodium\crypto_core_ristretto255_is_valid_point(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4c9d6a27845016e"></a>
## `crypto_core_ristretto255_nonreducedscalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ristretto255_nonreducedscalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ristretto255_nonreducedscalarbytes`](../crypto.lm2#L6665):**

```lm2
crypto\libsodium\crypto_core_ristretto255_nonreducedscalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6aa843818e6bbff"></a>
## `crypto_core_ristretto255_random`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_random ( unsigned char * p ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_random`](../crypto.lm2#L1814):**

```lm2
crypto\libsodium\crypto_core_ristretto255_random(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8aefb97de31e4e12"></a>
## `crypto_core_ristretto255_scalar_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_add ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_scalar_add`](../crypto.lm2#L3328):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_add(input_z input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34a1560d42fd138d"></a>
## `crypto_core_ristretto255_scalar_complement`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `comp` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_complement ( unsigned char * comp , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_scalar_complement`](../crypto.lm2#L3466):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_complement(input_comp input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb9613ab41f1c34a"></a>
## `crypto_core_ristretto255_scalar_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `recip` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ristretto255_scalar_invert ( unsigned char * recip , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ristretto255_scalar_invert`](../crypto.lm2#L3598):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_invert(input_recip input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99289ff30783b5cc"></a>
## `crypto_core_ristretto255_scalar_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_mul ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_scalar_mul`](../crypto.lm2#L3335):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_mul(input_z input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6575a66e45724680"></a>
## `crypto_core_ristretto255_scalar_negate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `neg` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_negate ( unsigned char * neg , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_scalar_negate`](../crypto.lm2#L3504):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_negate(input_neg input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f18b096d42366ae8"></a>
## `crypto_core_ristretto255_scalar_random`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_random ( unsigned char * r ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_scalar_random`](../crypto.lm2#L1875):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_random(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d11dfc02f116f33"></a>
## `crypto_core_ristretto255_scalar_reduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `s` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_reduce ( unsigned char * r , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

Интервал `s`, из которого производится выборка, должен содержать не менее 317 bit, чтобы обеспечить почти единообразие `r` по сравнению с `L`.

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_scalar_reduce`](../crypto.lm2#L3616):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_reduce(input_r input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L87) · [crypto_core_ristretto255.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L92)


<a id="method-capi_35d8a7241f35facd"></a>
## `crypto_core_ristretto255_scalar_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_sub ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_core_ristretto255_scalar_sub`](../crypto.lm2#L3342):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_sub(input_z input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31dd8ac3e730cb23"></a>
## `crypto_core_ristretto255_scalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_ristretto255_scalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_ristretto255_scalarbytes`](../crypto.lm2#L6670):**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71473e681d50c944"></a>
## `crypto_core_ristretto255_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `q` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_ristretto255_sub ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_ristretto255_sub`](../crypto.lm2#L3282):**

```lm2
crypto\libsodium\crypto_core_ristretto255_sub(input_r input_p input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18a9331a30457c7f"></a>
## `crypto_core_salsa20`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_salsa20 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_salsa20`](../crypto.lm2#L3107):**

```lm2
crypto\libsodium\crypto_core_salsa20(input_out input_in input_k input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_salsa20.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d136b21fcc90c73"></a>
## `crypto_core_salsa2012`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_salsa2012 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова [`crypto_core_salsa2012`](../crypto.lm2#L3116):**

```lm2
crypto\libsodium\crypto_core_salsa2012(input_out input_in input_k input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_salsa_ref.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/salsa/ref/core_salsa_ref.c#L130) · [crypto_core_salsa2012.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L28)


<a id="method-capi_cb8cb04330182cfd"></a>
## `crypto_core_salsa2012_constbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa2012_constbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa2012_constbytes`](../crypto.lm2#L6675):**

```lm2
crypto\libsodium\crypto_core_salsa2012_constbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa2012.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5090b3a6f7afc523"></a>
## `crypto_core_salsa2012_inputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa2012_inputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa2012_inputbytes`](../crypto.lm2#L6680):**

```lm2
crypto\libsodium\crypto_core_salsa2012_inputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa2012.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_321ccd37d9081077"></a>
## `crypto_core_salsa2012_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa2012_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa2012_keybytes`](../crypto.lm2#L6685):**

```lm2
crypto\libsodium\crypto_core_salsa2012_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa2012.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c1ea835dfeb86a2"></a>
## `crypto_core_salsa2012_outputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa2012_outputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa2012_outputbytes`](../crypto.lm2#L6690):**

```lm2
crypto\libsodium\crypto_core_salsa2012_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa2012.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0adbd05d22354684"></a>
## `crypto_core_salsa208`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_core_salsa208 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_core_salsa208`](../crypto.lm2#L3124):**

```lm2
crypto\libsodium\crypto_core_salsa208(input_out input_in input_k input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_salsa208.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_857ea85f2da72f06"></a>
## `crypto_core_salsa208_constbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa208_constbytes ( void ) __attribute__ ( ( deprecated ) )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa208_constbytes`](../crypto.lm2#L6695):**

```lm2
crypto\libsodium\crypto_core_salsa208_constbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa208.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67710e5f31e5a5ab"></a>
## `crypto_core_salsa208_inputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa208_inputbytes ( void ) __attribute__ ( ( deprecated ) )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa208_inputbytes`](../crypto.lm2#L6700):**

```lm2
crypto\libsodium\crypto_core_salsa208_inputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa208.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6247f1886a2a8bc9"></a>
## `crypto_core_salsa208_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa208_keybytes ( void ) __attribute__ ( ( deprecated ) )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa208_keybytes`](../crypto.lm2#L6705):**

```lm2
crypto\libsodium\crypto_core_salsa208_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa208.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e38b61f242bf06d"></a>
## `crypto_core_salsa208_outputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa208_outputbytes ( void ) __attribute__ ( ( deprecated ) )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa208_outputbytes`](../crypto.lm2#L6710):**

```lm2
crypto\libsodium\crypto_core_salsa208_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa208.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa208.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a3c0be5972a7087"></a>
## `crypto_core_salsa20_constbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa20_constbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa20_constbytes`](../crypto.lm2#L6715):**

```lm2
crypto\libsodium\crypto_core_salsa20_constbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4675867fa2bc66b5"></a>
## `crypto_core_salsa20_inputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa20_inputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa20_inputbytes`](../crypto.lm2#L6720):**

```lm2
crypto\libsodium\crypto_core_salsa20_inputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa20.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9f86283934f5dd5"></a>
## `crypto_core_salsa20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa20_keybytes`](../crypto.lm2#L6725):**

```lm2
crypto\libsodium\crypto_core_salsa20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa20.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd66b557a475f73f"></a>
## `crypto_core_salsa20_outputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_core_salsa20_outputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_core_salsa20_outputbytes`](../crypto.lm2#L6730):**

```lm2
crypto\libsodium\crypto_core_salsa20_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8a6c632c84db84a"></a>
## `crypto_generichash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `keylen` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_generichash ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash`](../crypto.lm2#L4494):**

```lm2
crypto\libsodium\crypto_generichash(input_out input_outlen input_in input_inlen input_key input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d806aa9ec556a34b"></a>
## `crypto_generichash_blake2b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `keylen` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_generichash_blake2b ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_blake2b`](../crypto.lm2#L4504):**

```lm2
crypto\libsodium\crypto_generichash_blake2b(input_out input_outlen input_in input_inlen input_key input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72b3843556087515"></a>
## `crypto_generichash_blake2b_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_bytes`](../crypto.lm2#L6735):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f9e82d6aa8a7d7f"></a>
## `crypto_generichash_blake2b_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_bytes_max`](../crypto.lm2#L6740):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6b416c7ee16636b"></a>
## `crypto_generichash_blake2b_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_bytes_min`](../crypto.lm2#L6745):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f4abf1f7e8a0eb3"></a>
## `crypto_generichash_blake2b_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_generichash_blake2b_state` | — |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_final ( crypto_generichash_blake2b_state * state , unsigned char * out , const size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_blake2b_final`](../crypto.lm2#L5311):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_final(input_state input_out input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48d556df15562733"></a>
## `crypto_generichash_blake2b_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_generichash_blake2b_state` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `keylen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `outlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_init ( crypto_generichash_blake2b_state * state , const unsigned char * key , const size_t keylen , const size_t outlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_blake2b_init`](../crypto.lm2#L5297):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_init(input_state input_key input_keylen input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09290d29072afe9d"></a>
## `crypto_generichash_blake2b_init_salt_personal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_generichash_blake2b_state` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `keylen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `outlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `personal` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_init_salt_personal ( crypto_generichash_blake2b_state * state , const unsigned char * key , const size_t keylen , const size_t outlen , const unsigned char * salt , const unsigned char * personal ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_blake2b_init_salt_personal`](../crypto.lm2#L5281):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_init_salt_personal(input_state input_key input_keylen input_outlen input_salt input_personal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37e756dafb32657b"></a>
## `crypto_generichash_blake2b_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_keybytes`](../crypto.lm2#L6750):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9615c21f0ae27bdd"></a>
## `crypto_generichash_blake2b_keybytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_keybytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_keybytes_max`](../crypto.lm2#L6755):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_keybytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cf782cf8c7c8182"></a>
## `crypto_generichash_blake2b_keybytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_keybytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_keybytes_min`](../crypto.lm2#L6760):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_keybytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2df59edb54659bf3"></a>
## `crypto_generichash_blake2b_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_generichash_blake2b_KEYBYTE_aa01478e88` | — |

```c
SODIUM_EXPORT void crypto_generichash_blake2b_keygen ( unsigned char k [ crypto_generichash_blake2b_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_generichash_blake2b_keygen`](../crypto.lm2#L1983):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bde5f69321a76126"></a>
## `crypto_generichash_blake2b_personalbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_personalbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_personalbytes`](../crypto.lm2#L6765):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_personalbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4063df9357bae65c"></a>
## `crypto_generichash_blake2b_salt_personal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `keylen` | `size_t` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `personal` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_salt_personal ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen , const unsigned char * salt , const unsigned char * personal ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_blake2b_salt_personal`](../crypto.lm2#L4474):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_salt_personal(input_out input_outlen input_in input_inlen input_key input_keylen input_salt input_personal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdcf74da9d8e831e"></a>
## `crypto_generichash_blake2b_saltbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_saltbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_saltbytes`](../crypto.lm2#L6770):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e71cf5c8a43e194"></a>
## `crypto_generichash_blake2b_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_blake2b_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_blake2b_statebytes`](../crypto.lm2#L6775):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54f52e316d308e19"></a>
## `crypto_generichash_blake2b_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_generichash_blake2b_state` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_update ( crypto_generichash_blake2b_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_blake2b_update`](../crypto.lm2#L5261):**

```lm2
crypto\libsodium\crypto_generichash_blake2b_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28e5aa1bee01d7ed"></a>
## `crypto_generichash_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_bytes`](../crypto.lm2#L6780):**

```lm2
crypto\libsodium\crypto_generichash_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a17499bfce61233"></a>
## `crypto_generichash_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_bytes_max`](../crypto.lm2#L6785):**

```lm2
crypto\libsodium\crypto_generichash_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63f80d14249275be"></a>
## `crypto_generichash_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_bytes_min`](../crypto.lm2#L6790):**

```lm2
crypto\libsodium\crypto_generichash_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55211ebc650d742e"></a>
## `crypto_generichash_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_generichash_state` | — |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT int crypto_generichash_final ( crypto_generichash_state * state , unsigned char * out , const size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_final`](../crypto.lm2#L5355):**

```lm2
crypto\libsodium\crypto_generichash_final(input_state input_out input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae3b449211c373f6"></a>
## `crypto_generichash_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_generichash_state` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `keylen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `outlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT int crypto_generichash_init ( crypto_generichash_state * state , const unsigned char * key , const size_t keylen , const size_t outlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_init`](../crypto.lm2#L5341):**

```lm2
crypto\libsodium\crypto_generichash_init(input_state input_key input_keylen input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6440a958585e948"></a>
## `crypto_generichash_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_keybytes`](../crypto.lm2#L6795):**

```lm2
crypto\libsodium\crypto_generichash_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98b5e18c9b1476f2"></a>
## `crypto_generichash_keybytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_keybytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_keybytes_max`](../crypto.lm2#L6800):**

```lm2
crypto\libsodium\crypto_generichash_keybytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5aa1648340c067c"></a>
## `crypto_generichash_keybytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_keybytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_keybytes_min`](../crypto.lm2#L6805):**

```lm2
crypto\libsodium\crypto_generichash_keybytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de3b10edf5ccb5fc"></a>
## `crypto_generichash_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_generichash_KEYBYTES_ad1a8d4b55` | — |

```c
SODIUM_EXPORT void crypto_generichash_keygen ( unsigned char k [ crypto_generichash_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_generichash_keygen`](../crypto.lm2#L1974):**

```lm2
crypto\libsodium\crypto_generichash_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b43a6c244ba6260"></a>
## `crypto_generichash_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_generichash_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_generichash_primitive`](../crypto.lm2#L6070):**

```lm2
crypto\libsodium\crypto_generichash_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f36cc9305a2e29d3"></a>
## `crypto_generichash_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_generichash_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_generichash_statebytes`](../crypto.lm2#L6810):**

```lm2
crypto\libsodium\crypto_generichash_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a56ccc7ef5044c09"></a>
## `crypto_generichash_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_generichash_state` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_generichash_update ( crypto_generichash_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_generichash_update`](../crypto.lm2#L5325):**

```lm2
crypto\libsodium\crypto_generichash_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d8e52e8566b5e2b"></a>
## `crypto_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash`](../crypto.lm2#L2872):**

```lm2
crypto\libsodium\crypto_hash(input_out input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L28) · [crypto_hash.c:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/crypto_hash.c#L11)


<a id="method-capi_00579edfd8132c1d"></a>
## `crypto_hash_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_bytes`](../crypto.lm2#L6815):**

```lm2
crypto\libsodium\crypto_hash_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d349983683efb6ca"></a>
## `crypto_hash_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_hash_primitive ( void ) __attribute__ ( ( warn_unused_result ) )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_hash_primitive`](../crypto.lm2#L6075):**

```lm2
crypto\libsodium\crypto_hash_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95f857204b37b4fc"></a>
## `crypto_hash_sha256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha256_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha256`](../crypto.lm2#L2879):**

```lm2
crypto\libsodium\crypto_hash_sha256(input_out input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L38) · [hash_sha256_cp.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L246)


<a id="method-capi_b69266aa468fc95e"></a>
## `crypto_hash_sha256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha256_bytes`](../crypto.lm2#L6820):**

```lm2
crypto\libsodium\crypto_hash_sha256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha256.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea5d2941a3f7f43c"></a>
## `crypto_hash_sha256_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha256_state` | [inout] State incremental hash calculation, завершаемого для получения digest. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha256_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_hash_sha256_final ( crypto_hash_sha256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha256_final`](../crypto.lm2#L5381):**

```lm2
crypto\libsodium\crypto_hash_sha256_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L52) · [hash_sha256_cp.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L233)


<a id="method-capi_f366ff213529d8d2"></a>
## `crypto_hash_sha256_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha256_state` | [out] Объект state, инициализируемый для нового incremental hash calculation. |

```c
SODIUM_EXPORT int crypto_hash_sha256_init ( crypto_hash_sha256_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha256_init`](../crypto.lm2#L7910):**

```lm2
crypto\libsodium\crypto_hash_sha256_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L42) · [hash_sha256_cp.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L177)


<a id="method-capi_0f0c8c4409573354"></a>
## `crypto_hash_sha256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha256_statebytes`](../crypto.lm2#L6825):**

```lm2
crypto\libsodium\crypto_hash_sha256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha256.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df6c8df17efedd20"></a>
## `crypto_hash_sha256_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha256_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha256_update ( crypto_hash_sha256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha256_update`](../crypto.lm2#L5369):**

```lm2
crypto\libsodium\crypto_hash_sha256_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L46) · [hash_sha256_cp.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L191)


<a id="method-capi_d57bb3043ad5fbe9"></a>
## `crypto_hash_sha3256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha3256_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha3256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3256`](../crypto.lm2#L2886):**

```lm2
crypto\libsodium\crypto_hash_sha3256(input_out input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L28) · [hash_sha3.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L153)


<a id="method-capi_1170f6d3d2021fea"></a>
## `crypto_hash_sha3256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha3256_bytes`](../crypto.lm2#L6830):**

```lm2
crypto\libsodium\crypto_hash_sha3256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89104bc4c8b0a7df"></a>
## `crypto_hash_sha3256_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha3256_state` | [inout] State incremental hash calculation, завершаемого для получения digest. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha3256_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_hash_sha3256_final ( crypto_hash_sha3256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3256_final`](../crypto.lm2#L5407):**

```lm2
crypto\libsodium\crypto_hash_sha3256_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L42) · [hash_sha3.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L147)


<a id="method-capi_086b121892e32ee7"></a>
## `crypto_hash_sha3256_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha3256_state` | [out] Объект state, инициализируемый для нового incremental hash calculation. |

```c
SODIUM_EXPORT int crypto_hash_sha3256_init ( crypto_hash_sha3256_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3256_init`](../crypto.lm2#L7920):**

```lm2
crypto\libsodium\crypto_hash_sha3256_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L32) · [hash_sha3.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L132)


<a id="method-capi_a69894b7b3632f56"></a>
## `crypto_hash_sha3256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha3256_statebytes`](../crypto.lm2#L6835):**

```lm2
crypto\libsodium\crypto_hash_sha3256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30b164620f72ae91"></a>
## `crypto_hash_sha3256_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha3256_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha3256_update ( crypto_hash_sha3256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3256_update`](../crypto.lm2#L5395):**

```lm2
crypto\libsodium\crypto_hash_sha3256_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L36) · [hash_sha3.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L140)


<a id="method-capi_0407636f120105f4"></a>
## `crypto_hash_sha3512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha3512_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha3512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3512`](../crypto.lm2#L2893):**

```lm2
crypto\libsodium\crypto_hash_sha3512(input_out input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L58) · [hash_sha3.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L199)


<a id="method-capi_22023f12c73f53f4"></a>
## `crypto_hash_sha3512_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3512_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha3512_bytes`](../crypto.lm2#L6840):**

```lm2
crypto\libsodium\crypto_hash_sha3512_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a0870bf61a990a1"></a>
## `crypto_hash_sha3512_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha3512_state` | [inout] State incremental hash calculation, завершаемого для получения digest. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha3512_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_hash_sha3512_final ( crypto_hash_sha3512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3512_final`](../crypto.lm2#L5433):**

```lm2
crypto\libsodium\crypto_hash_sha3512_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L72) · [hash_sha3.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L193)


<a id="method-capi_3305ed985fa3d92e"></a>
## `crypto_hash_sha3512_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha3512_state` | [out] Объект state, инициализируемый для нового incremental hash calculation. |

```c
SODIUM_EXPORT int crypto_hash_sha3512_init ( crypto_hash_sha3512_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3512_init`](../crypto.lm2#L7930):**

```lm2
crypto\libsodium\crypto_hash_sha3512_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L62) · [hash_sha3.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L178)


<a id="method-capi_8061f4dab2a138a5"></a>
## `crypto_hash_sha3512_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3512_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha3512_statebytes`](../crypto.lm2#L6845):**

```lm2
crypto\libsodium\crypto_hash_sha3512_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_868943eed543030f"></a>
## `crypto_hash_sha3512_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha3512_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha3512_update ( crypto_hash_sha3512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha3512_update`](../crypto.lm2#L5421):**

```lm2
crypto\libsodium\crypto_hash_sha3512_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L66) · [hash_sha3.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L186)


<a id="method-capi_e9838d728a64b785"></a>
## `crypto_hash_sha512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha512_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha512`](../crypto.lm2#L2900):**

```lm2
crypto\libsodium\crypto_hash_sha512(input_out input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L38) · [hash_sha512_cp.c:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L274)


<a id="method-capi_7f051f5c2bcd74c8"></a>
## `crypto_hash_sha512_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha512_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha512_bytes`](../crypto.lm2#L6850):**

```lm2
crypto\libsodium\crypto_hash_sha512_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha512.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e1756a23d8a7cec"></a>
## `crypto_hash_sha512_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha512_state` | [inout] State incremental hash calculation, завершаемого для получения digest. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для hash digest. Требуется crypto_hash_sha512_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_hash_sha512_final ( crypto_hash_sha512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha512_final`](../crypto.lm2#L5459):**

```lm2
crypto\libsodium\crypto_hash_sha512_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L52) · [hash_sha512_cp.c:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L261)


<a id="method-capi_3ef79d7b64756e47"></a>
## `crypto_hash_sha512_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha512_state` | [out] Объект state, инициализируемый для нового incremental hash calculation. |

```c
SODIUM_EXPORT int crypto_hash_sha512_init ( crypto_hash_sha512_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha512_init`](../crypto.lm2#L7940):**

```lm2
crypto\libsodium\crypto_hash_sha512_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L42) · [hash_sha512_cp.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L196)


<a id="method-capi_470548968e84e85f"></a>
## `crypto_hash_sha512_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha512_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_hash_sha512_statebytes`](../crypto.lm2#L6855):**

```lm2
crypto\libsodium\crypto_hash_sha512_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha512.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92a09b6955b1f336"></a>
## `crypto_hash_sha512_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_hash_sha512_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления hash. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_hash_sha512_update ( crypto_hash_sha512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_hash_sha512_update`](../crypto.lm2#L5447):**

```lm2
crypto\libsodium\crypto_hash_sha512_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L46) · [hash_sha512_cp.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L211)


<a id="method-capi_b591a47b11475341"></a>
## `crypto_ipcrypt_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_bytes`](../crypto.lm2#L6860):**

```lm2
crypto\libsodium\crypto_ipcrypt_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_180b17e032fbbb4d"></a>
## `crypto_ipcrypt_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_BYTES_f4744eaeb6` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_BYTES_7a443e4076` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_KEYBYTES_138cac12b2` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_decrypt ( unsigned char out [ crypto_ipcrypt_BYTES ] , const unsigned char in [ crypto_ipcrypt_BYTES ] , const unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_decrypt`](../crypto.lm2#L4750):**

```lm2
crypto\libsodium\crypto_ipcrypt_decrypt(input_out input_in input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7725907f9c1986f2"></a>
## `crypto_ipcrypt_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_BYTES_f4744eaeb6` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_BYTES_7a443e4076` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_KEYBYTES_138cac12b2` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_encrypt ( unsigned char out [ crypto_ipcrypt_BYTES ] , const unsigned char in [ crypto_ipcrypt_BYTES ] , const unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_encrypt`](../crypto.lm2#L4757):**

```lm2
crypto\libsodium\crypto_ipcrypt_encrypt(input_out input_in input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3397bcf2995b478"></a>
## `crypto_ipcrypt_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_keybytes`](../crypto.lm2#L6865):**

```lm2
crypto\libsodium\crypto_ipcrypt_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9dbeffaef6d6af8e"></a>
## `crypto_ipcrypt_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_KEYBYTES_7e6fd6b2fc` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_keygen ( unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_keygen`](../crypto.lm2#L1992):**

```lm2
crypto\libsodium\crypto_ipcrypt_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_908093c40f7c9ee1"></a>
## `crypto_ipcrypt_nd_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_ND_INPUTBYTES_b8be8029c9` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_ND_OUTPUTB_d9f0e34038` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_ND_KEYBYTE_748b4f1a23` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_nd_decrypt ( unsigned char out [ crypto_ipcrypt_ND_INPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_ND_OUTPUTBYTES ] , const unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_nd_decrypt`](../crypto.lm2#L4798):**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_decrypt(input_out input_in input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79ae2369ce33cd86"></a>
## `crypto_ipcrypt_nd_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_ND_OUTPUTBYTES_ba8493c3f6` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_ND_INPUTBY_4b948b6919` | — |
| `t` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_ND_TWEAKBY_fcbd250834` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_ND_KEYBYTE_748b4f1a23` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_nd_encrypt ( unsigned char out [ crypto_ipcrypt_ND_OUTPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_ND_INPUTBYTES ] , const unsigned char t [ crypto_ipcrypt_ND_TWEAKBYTES ] , const unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_nd_encrypt`](../crypto.lm2#L4813):**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_encrypt(input_out input_in input_t input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b6cf59d14627927"></a>
## `crypto_ipcrypt_nd_inputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_nd_inputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_nd_inputbytes`](../crypto.lm2#L6870):**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_inputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48090b2117914d19"></a>
## `crypto_ipcrypt_nd_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_nd_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_nd_keybytes`](../crypto.lm2#L6875):**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8cbc26f3cf5851d"></a>
## `crypto_ipcrypt_nd_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_ND_KEYBYTES_9083a01f7a` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_nd_keygen ( unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_nd_keygen`](../crypto.lm2#L2010):**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d306f5ff7a064a4c"></a>
## `crypto_ipcrypt_nd_outputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_nd_outputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_nd_outputbytes`](../crypto.lm2#L6880):**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1056380849142d95"></a>
## `crypto_ipcrypt_nd_tweakbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_nd_tweakbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_nd_tweakbytes`](../crypto.lm2#L6885):**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_tweakbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c078d34cbb36e4b"></a>
## `crypto_ipcrypt_ndx_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_NDX_INPUTBYTES_7b23b7893f` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_NDX_OUTPUT_9a05793479` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_NDX_KEYBYT_4c44aec335` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_ndx_decrypt ( unsigned char out [ crypto_ipcrypt_NDX_INPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_NDX_OUTPUTBYTES ] , const unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_ndx_decrypt`](../crypto.lm2#L4770):**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_decrypt(input_out input_in input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5848ac0a9e01802c"></a>
## `crypto_ipcrypt_ndx_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_NDX_OUTPUTBYTES_1dcdeff4f6` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_NDX_INPUTB_3786ed52bb` | — |
| `t` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_NDX_TWEAKB_1ad0b0302f` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_NDX_KEYBYT_4c44aec335` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_ndx_encrypt ( unsigned char out [ crypto_ipcrypt_NDX_OUTPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_NDX_INPUTBYTES ] , const unsigned char t [ crypto_ipcrypt_NDX_TWEAKBYTES ] , const unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_ndx_encrypt`](../crypto.lm2#L4785):**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_encrypt(input_out input_in input_t input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_531e3c5e9099bd8b"></a>
## `crypto_ipcrypt_ndx_inputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_ndx_inputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_ndx_inputbytes`](../crypto.lm2#L6890):**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_inputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a306db5f91d4c64b"></a>
## `crypto_ipcrypt_ndx_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_ndx_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_ndx_keybytes`](../crypto.lm2#L6895):**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7816aec9fbf3eee4"></a>
## `crypto_ipcrypt_ndx_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_NDX_KEYBYTES_826b93afb8` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_ndx_keygen ( unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_ndx_keygen`](../crypto.lm2#L2001):**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a77f84785069214a"></a>
## `crypto_ipcrypt_ndx_outputbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_ndx_outputbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_ndx_outputbytes`](../crypto.lm2#L6900):**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eff7ca2132b0c1fd"></a>
## `crypto_ipcrypt_ndx_tweakbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_ndx_tweakbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_ndx_tweakbytes`](../crypto.lm2#L6905):**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_tweakbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffb179dc66f4a731"></a>
## `crypto_ipcrypt_pfx_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_pfx_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_pfx_bytes`](../crypto.lm2#L6910):**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2858feb66334b31d"></a>
## `crypto_ipcrypt_pfx_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_PFX_BYTES_d7e5fc1267` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_PFX_BYTES_94880b9823` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_PFX_KEYBYT_7dfa76a412` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_pfx_decrypt ( unsigned char out [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char in [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_pfx_decrypt`](../crypto.lm2#L4826):**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_decrypt(input_out input_in input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_836944de67556f55"></a>
## `crypto_ipcrypt_pfx_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_PFX_BYTES_d7e5fc1267` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_PFX_BYTES_94880b9823` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_ipcrypt_PFX_KEYBYT_7dfa76a412` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_pfx_encrypt ( unsigned char out [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char in [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_pfx_encrypt`](../crypto.lm2#L4833):**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_encrypt(input_out input_in input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b78a2e4bbc6334bb"></a>
## `crypto_ipcrypt_pfx_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_pfx_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_ipcrypt_pfx_keybytes`](../crypto.lm2#L6915):**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8b665ff16308ba6"></a>
## `crypto_ipcrypt_pfx_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_ipcrypt_PFX_KEYBYTES_26d3773baa` | — |

```c
SODIUM_EXPORT void crypto_ipcrypt_pfx_keygen ( unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_ipcrypt_pfx_keygen`](../crypto.lm2#L2019):**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1619d7b83e6d8931"></a>
## `crypto_kdf_blake2b_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_blake2b_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_blake2b_bytes_max`](../crypto.lm2#L6920):**

```lm2
crypto\libsodium\crypto_kdf_blake2b_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_blake2b.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3fd4687f2599436"></a>
## `crypto_kdf_blake2b_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_blake2b_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_blake2b_bytes_min`](../crypto.lm2#L6925):**

```lm2
crypto\libsodium\crypto_kdf_blake2b_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_blake2b.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c071fd297575f50"></a>
## `crypto_kdf_blake2b_contextbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_blake2b_contextbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_blake2b_contextbytes`](../crypto.lm2#L6930):**

```lm2
crypto\libsodium\crypto_kdf_blake2b_contextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_blake2b.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7718089b83fb59d"></a>
## `crypto_kdf_blake2b_derive_from_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `subkey` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `subkey_len` | `size_t` | — |
| `subkey_id` | `c.uint64_t` | — |
| `ctx` | `c.lmx_base_libsodium_readonly_char_crypto_kdf_blake2b_CONTEXTBYTES_ae5e4202ac` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kdf_blake2b_KEYBYT_773ad53a65` | — |

```c
SODIUM_EXPORT int crypto_kdf_blake2b_derive_from_key ( unsigned char * subkey , size_t subkey_len , uint64_t subkey_id , const char ctx [ crypto_kdf_blake2b_CONTEXTBYTES ] , const unsigned char key [ crypto_kdf_blake2b_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_blake2b_derive_from_key`](../crypto.lm2#L4619):**

```lm2
crypto\libsodium\crypto_kdf_blake2b_derive_from_key(input_subkey input_subkey_len input_subkey_id input_ctx input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_blake2b.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c029dd1a84038832"></a>
## `crypto_kdf_blake2b_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_blake2b_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_blake2b_keybytes`](../crypto.lm2#L6935):**

```lm2
crypto\libsodium\crypto_kdf_blake2b_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_blake2b.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9e7d3cc37df892f"></a>
## `crypto_kdf_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_bytes_max`](../crypto.lm2#L6940):**

```lm2
crypto\libsodium\crypto_kdf_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1025be23f553c8a"></a>
## `crypto_kdf_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_bytes_min`](../crypto.lm2#L6945):**

```lm2
crypto\libsodium\crypto_kdf_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85567a7eda122d4e"></a>
## `crypto_kdf_contextbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_contextbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_contextbytes`](../crypto.lm2#L6950):**

```lm2
crypto\libsodium\crypto_kdf_contextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1263ef774ba3c78"></a>
## `crypto_kdf_derive_from_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `subkey` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `subkey_len` | `size_t` | — |
| `subkey_id` | `c.uint64_t` | — |
| `ctx` | `c.lmx_base_libsodium_readonly_char_crypto_kdf_CONTEXTBYTES_f150befbc9` | — |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kdf_KEYBYTES_f65864e8d4` | — |

```c
SODIUM_EXPORT int crypto_kdf_derive_from_key ( unsigned char * subkey , size_t subkey_len , uint64_t subkey_id , const char ctx [ crypto_kdf_CONTEXTBYTES ] , const unsigned char key [ crypto_kdf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_derive_from_key`](../crypto.lm2#L4601):**

```lm2
crypto\libsodium\crypto_kdf_derive_from_key(input_subkey input_subkey_len input_subkey_id input_ctx input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38d75f164add473a"></a>
## `crypto_kdf_hkdf_sha256_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha256_bytes_max`](../crypto.lm2#L6955):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8397e7828a74e6b"></a>
## `crypto_kdf_hkdf_sha256_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha256_bytes_min`](../crypto.lm2#L6960):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56e834be3ed0327a"></a>
## `crypto_kdf_hkdf_sha256_expand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `out_len` | `size_t` | — |
| `ctx` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `ctx_len` | `size_t` | — |
| `prk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kdf_hkdf_sha256_KE_19f829c176` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_expand ( unsigned char * out , size_t out_len , const char * ctx , size_t ctx_len , const unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha256_expand`](../crypto.lm2#L4522):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_expand(input_out input_out_len input_ctx input_ctx_len input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b94c12038119255"></a>
## `crypto_kdf_hkdf_sha256_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prk` | `c.lmx_base_libsodium_unsigned_char_crypto_kdf_hkdf_sha256_KEYBYTES_dfa8ce26d4` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `salt_len` | `size_t` | — |
| `ikm` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ikm_len` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract ( unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] , const unsigned char * salt , size_t salt_len , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ( 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha256_extract`](../crypto.lm2#L4851):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract(input_prk input_salt input_salt_len input_ikm input_ikm_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f65557ae95be84a"></a>
## `crypto_kdf_hkdf_sha256_extract_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_kdf_hkdf_sha256_state` | — |
| `prk` | `c.lmx_base_libsodium_unsigned_char_crypto_kdf_hkdf_sha256_KEYBYTES_dfa8ce26d4` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_final ( crypto_kdf_hkdf_sha256_state * state , unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha256_extract_final`](../crypto.lm2#L5498):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract_final(input_state input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b0a63c22483cabc"></a>
## `crypto_kdf_hkdf_sha256_extract_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_kdf_hkdf_sha256_state` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `salt_len` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_init ( crypto_kdf_hkdf_sha256_state * state , const unsigned char * salt , size_t salt_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha256_extract_init`](../crypto.lm2#L5486):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract_init(input_state input_salt input_salt_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eafab61bc37c5fac"></a>
## `crypto_kdf_hkdf_sha256_extract_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_kdf_hkdf_sha256_state` | — |
| `ikm` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ikm_len` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_update ( crypto_kdf_hkdf_sha256_state * state , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha256_extract_update`](../crypto.lm2#L5473):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract_update(input_state input_ikm input_ikm_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a9c67a15c857a86"></a>
## `crypto_kdf_hkdf_sha256_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha256_keybytes`](../crypto.lm2#L6965):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_431bfc436726991f"></a>
## `crypto_kdf_hkdf_sha256_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prk` | `c.lmx_base_libsodium_unsigned_char_crypto_kdf_hkdf_sha256_KEYBYTES_dfa8ce26d4` | — |

```c
SODIUM_EXPORT void crypto_kdf_hkdf_sha256_keygen ( unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] )
```

**Native result:** `void`.

**Форма вызова [`crypto_kdf_hkdf_sha256_keygen`](../crypto.lm2#L2037):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_keygen(input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1ff2d5696381dc2"></a>
## `crypto_kdf_hkdf_sha256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha256_statebytes`](../crypto.lm2#L6970):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha256.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_060e4e9b4ef52ee0"></a>
## `crypto_kdf_hkdf_sha512_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha512_bytes_max`](../crypto.lm2#L6975):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha512.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f1675d3b5b6b682"></a>
## `crypto_kdf_hkdf_sha512_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha512_bytes_min`](../crypto.lm2#L6980):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha512.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81291d6bfcce8a79"></a>
## `crypto_kdf_hkdf_sha512_expand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `out_len` | `size_t` | — |
| `ctx` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `ctx_len` | `size_t` | — |
| `prk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kdf_hkdf_sha512_KE_34c7be442e` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_expand ( unsigned char * out , size_t out_len , const char * ctx , size_t ctx_len , const unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha512_expand`](../crypto.lm2#L4583):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_expand(input_out input_out_len input_ctx input_ctx_len input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f291b5b86eade9f6"></a>
## `crypto_kdf_hkdf_sha512_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prk` | `c.lmx_base_libsodium_unsigned_char_crypto_kdf_hkdf_sha512_KEYBYTES_2d3e5a84af` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `salt_len` | `size_t` | — |
| `ikm` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ikm_len` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract ( unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] , const unsigned char * salt , size_t salt_len , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha512_extract`](../crypto.lm2#L4869):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract(input_prk input_salt input_salt_len input_ikm input_ikm_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a1a650d1b46a55c"></a>
## `crypto_kdf_hkdf_sha512_extract_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_kdf_hkdf_sha512_state` | — |
| `prk` | `c.lmx_base_libsodium_unsigned_char_crypto_kdf_hkdf_sha512_KEYBYTES_2d3e5a84af` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_final ( crypto_kdf_hkdf_sha512_state * state , unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha512_extract_final`](../crypto.lm2#L5537):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract_final(input_state input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47fa46365d384b3f"></a>
## `crypto_kdf_hkdf_sha512_extract_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_kdf_hkdf_sha512_state` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `salt_len` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_init ( crypto_kdf_hkdf_sha512_state * state , const unsigned char * salt , size_t salt_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha512_extract_init`](../crypto.lm2#L5525):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract_init(input_state input_salt input_salt_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c17e54670902303"></a>
## `crypto_kdf_hkdf_sha512_extract_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_kdf_hkdf_sha512_state` | — |
| `ikm` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `ikm_len` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_update ( crypto_kdf_hkdf_sha512_state * state , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kdf_hkdf_sha512_extract_update`](../crypto.lm2#L5512):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract_update(input_state input_ikm input_ikm_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e177a372776592ca"></a>
## `crypto_kdf_hkdf_sha512_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha512_keybytes`](../crypto.lm2#L6985):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d44998fee53d5486"></a>
## `crypto_kdf_hkdf_sha512_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prk` | `c.lmx_base_libsodium_unsigned_char_crypto_kdf_hkdf_sha512_KEYBYTES_2d3e5a84af` | — |

```c
SODIUM_EXPORT void crypto_kdf_hkdf_sha512_keygen ( unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_kdf_hkdf_sha512_keygen`](../crypto.lm2#L2046):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_keygen(input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06e37249b61f094d"></a>
## `crypto_kdf_hkdf_sha512_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_hkdf_sha512_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_hkdf_sha512_statebytes`](../crypto.lm2#L6990):**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha512.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b66efed617127f94"></a>
## `crypto_kdf_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kdf_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kdf_keybytes`](../crypto.lm2#L6995):**

```lm2
crypto\libsodium\crypto_kdf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d93ab2862c3b5409"></a>
## `crypto_kdf_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_kdf_KEYBYTES_b401ba71c3` | — |

```c
SODIUM_EXPORT void crypto_kdf_keygen ( unsigned char k [ crypto_kdf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_kdf_keygen`](../crypto.lm2#L2028):**

```lm2
crypto\libsodium\crypto_kdf_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bedff9519fb84c08"></a>
## `crypto_kdf_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_kdf_primitive ( void ) __attribute__ ( ( warn_unused_result ) )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_kdf_primitive`](../crypto.lm2#L6080):**

```lm2
crypto\libsodium\crypto_kdf_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed5b587a38202c0c"></a>
## `crypto_kem_ciphertextbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_ciphertextbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_ciphertextbytes`](../crypto.lm2#L7000):**

```lm2
crypto\libsodium\crypto_kem_ciphertextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf7dc0358fbc897f"></a>
## `crypto_kem_dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ss` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `ct` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_kem_dec ( unsigned char * ss , const unsigned char * ct , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_dec`](../crypto.lm2#L3295):**

```lm2
crypto\libsodium\crypto_kem_dec(input_ss input_ct input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ce5feaa4a4b782f"></a>
## `crypto_kem_enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ct` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `ss` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_kem_enc ( unsigned char * ct , unsigned char * ss , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_enc`](../crypto.lm2#L4402):**

```lm2
crypto\libsodium\crypto_kem_enc(input_ct input_ss input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5de46926a51e1e7f"></a>
## `crypto_kem_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT int crypto_kem_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_keypair`](../crypto.lm2#L1843):**

```lm2
crypto\libsodium\crypto_kem_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b748aa34f98f4f3d"></a>
## `crypto_kem_mlkem768_ciphertextbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_mlkem768_ciphertextbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_mlkem768_ciphertextbytes`](../crypto.lm2#L7005):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_ciphertextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_mlkem768.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a6c23682ed7acc3"></a>
## `crypto_kem_mlkem768_dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ss` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_SHAREDSECRETBY_9b1a6a88d4` | — |
| `ct` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_mlkem768_CIPHE_365f4df9ad` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_mlkem768_SECRE_35fec78acd` | — |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_dec ( unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , const unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_mlkem768_dec`](../crypto.lm2#L4939):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_dec(input_ss input_ct input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73cc8b943eab5831"></a>
## `crypto_kem_mlkem768_enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ct` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_CIPHERTEXTBYTE_4977e391bc` | — |
| `ss` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_SHAREDSECRETBY_9b1a6a88d4` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_mlkem768_PUBLI_865f815fff` | — |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_enc ( unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_mlkem768_enc`](../crypto.lm2#L4899):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_enc(input_ct input_ss input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_103a5f7c66edaf53"></a>
## `crypto_kem_mlkem768_enc_deterministic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ct` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_CIPHERTEXTBYTE_4977e391bc` | — |
| `ss` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_SHAREDSECRETBY_9b1a6a88d4` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_mlkem768_PUBLI_865f815fff` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_32_cf5a6358db` | — |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_enc_deterministic ( unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , const unsigned char seed [ 32 ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_mlkem768_enc_deterministic`](../crypto.lm2#L4885):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_enc_deterministic(input_ct input_ss input_pk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fdce1470adf3ae8"></a>
## `crypto_kem_mlkem768_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_PUBLICKEYBYTES_5d16663138` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_SECRETKEYBYTES_aa91c9eabd` | — |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_keypair ( unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_mlkem768_keypair`](../crypto.lm2#L4925):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c8c3cd9a31e69ae"></a>
## `crypto_kem_mlkem768_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_mlkem768_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_mlkem768_publickeybytes`](../crypto.lm2#L7010):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_mlkem768.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8596708f69e6302"></a>
## `crypto_kem_mlkem768_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_mlkem768_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_mlkem768_secretkeybytes`](../crypto.lm2#L7015):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_mlkem768.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f34c612a1c149b22"></a>
## `crypto_kem_mlkem768_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_PUBLICKEYBYTES_5d16663138` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_mlkem768_SECRETKEYBYTES_aa91c9eabd` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_mlkem768_SEEDB_861c79fbac` | — |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_seed_keypair ( unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kem_mlkem768_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_mlkem768_seed_keypair`](../crypto.lm2#L4913):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96bec7459757ed16"></a>
## `crypto_kem_mlkem768_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_mlkem768_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_mlkem768_seedbytes`](../crypto.lm2#L7020):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_mlkem768.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0608a8673f2283a"></a>
## `crypto_kem_mlkem768_sharedsecretbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_mlkem768_sharedsecretbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_mlkem768_sharedsecretbytes`](../crypto.lm2#L7025):**

```lm2
crypto\libsodium\crypto_kem_mlkem768_sharedsecretbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_mlkem768.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60c050c7625725ca"></a>
## `crypto_kem_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_kem_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_kem_primitive`](../crypto.lm2#L6085):**

```lm2
crypto\libsodium\crypto_kem_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26e1642efecc152f"></a>
## `crypto_kem_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_publickeybytes`](../crypto.lm2#L7030):**

```lm2
crypto\libsodium\crypto_kem_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4c08504ed965d12"></a>
## `crypto_kem_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_secretkeybytes`](../crypto.lm2#L7035):**

```lm2
crypto\libsodium\crypto_kem_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b8e12107d1e6f3b"></a>
## `crypto_kem_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_kem_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_seed_keypair`](../crypto.lm2#L4436):**

```lm2
crypto\libsodium\crypto_kem_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_baa304d239a9b5b6"></a>
## `crypto_kem_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_seedbytes`](../crypto.lm2#L7040):**

```lm2
crypto\libsodium\crypto_kem_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_386499b5508372e1"></a>
## `crypto_kem_sharedsecretbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_sharedsecretbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_sharedsecretbytes`](../crypto.lm2#L7045):**

```lm2
crypto\libsodium\crypto_kem_sharedsecretbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf8bf6376330ead4"></a>
## `crypto_kem_xwing_ciphertextbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_xwing_ciphertextbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_xwing_ciphertextbytes`](../crypto.lm2#L7050):**

```lm2
crypto\libsodium\crypto_kem_xwing_ciphertextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e249b994dbd2e30a"></a>
## `crypto_kem_xwing_dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ss` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_SHAREDSECRETBYTES_f283ff55c6` | — |
| `ct` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_xwing_CIPHERTE_a7533dd9dd` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_xwing_SECRETKE_572aeaca35` | — |

```c
SODIUM_EXPORT int crypto_kem_xwing_dec ( unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , const unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_xwing_dec`](../crypto.lm2#L5009):**

```lm2
crypto\libsodium\crypto_kem_xwing_dec(input_ss input_ct input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c14754f4454be148"></a>
## `crypto_kem_xwing_enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ct` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_CIPHERTEXTBYTES_d300b323b0` | — |
| `ss` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_SHAREDSECRETBYTES_f283ff55c6` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_xwing_PUBLICKE_571be8776e` | — |

```c
SODIUM_EXPORT int crypto_kem_xwing_enc ( unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_xwing_enc`](../crypto.lm2#L4969):**

```lm2
crypto\libsodium\crypto_kem_xwing_enc(input_ct input_ss input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_083a3b5cf25a3772"></a>
## `crypto_kem_xwing_enc_deterministic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ct` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_CIPHERTEXTBYTES_d300b323b0` | — |
| `ss` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_SHAREDSECRETBYTES_f283ff55c6` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_xwing_PUBLICKE_571be8776e` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_64_737f5f0609` | — |

```c
SODIUM_EXPORT int crypto_kem_xwing_enc_deterministic ( unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , const unsigned char seed [ 64 ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_xwing_enc_deterministic`](../crypto.lm2#L4955):**

```lm2
crypto\libsodium\crypto_kem_xwing_enc_deterministic(input_ct input_ss input_pk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_955b1af980cf9e49"></a>
## `crypto_kem_xwing_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_PUBLICKEYBYTES_ced2b8ae03` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_SECRETKEYBYTES_0595f1d800` | — |

```c
SODIUM_EXPORT int crypto_kem_xwing_keypair ( unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_xwing_keypair`](../crypto.lm2#L4995):**

```lm2
crypto\libsodium\crypto_kem_xwing_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f5bcde4486fcaab"></a>
## `crypto_kem_xwing_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_xwing_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_xwing_publickeybytes`](../crypto.lm2#L7055):**

```lm2
crypto\libsodium\crypto_kem_xwing_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_384428c86de8222f"></a>
## `crypto_kem_xwing_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_xwing_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_xwing_secretkeybytes`](../crypto.lm2#L7060):**

```lm2
crypto\libsodium\crypto_kem_xwing_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c44e11a3866f420b"></a>
## `crypto_kem_xwing_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_PUBLICKEYBYTES_ced2b8ae03` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_crypto_kem_xwing_SECRETKEYBYTES_0595f1d800` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kem_xwing_SEEDBYTE_f988ef1bae` | — |

```c
SODIUM_EXPORT int crypto_kem_xwing_seed_keypair ( unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kem_xwing_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kem_xwing_seed_keypair`](../crypto.lm2#L4983):**

```lm2
crypto\libsodium\crypto_kem_xwing_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93c3381bc75052d7"></a>
## `crypto_kem_xwing_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_xwing_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_xwing_seedbytes`](../crypto.lm2#L7065):**

```lm2
crypto\libsodium\crypto_kem_xwing_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39ab17741e8e32c1"></a>
## `crypto_kem_xwing_sharedsecretbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kem_xwing_sharedsecretbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kem_xwing_sharedsecretbytes`](../crypto.lm2#L7070):**

```lm2
crypto\libsodium\crypto_kem_xwing_sharedsecretbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71772a08077e8b9b"></a>
## `crypto_kx_client_session_keys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rx` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_SESSIONKEYBYTES_bb1fd281a1` | — |
| `tx` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_SESSIONKEYBYTES_bb1fd281a1` | — |
| `client_pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kx_PUBLICKEYBYTES_f56971af43` | — |
| `client_sk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kx_SECRETKEYBYTES_fe22834086` | — |
| `server_pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kx_PUBLICKEYBYTES_f56971af43` | — |

```c
SODIUM_EXPORT int crypto_kx_client_session_keys ( unsigned char rx [ crypto_kx_SESSIONKEYBYTES ] , unsigned char tx [ crypto_kx_SESSIONKEYBYTES ] , const unsigned char client_pk [ crypto_kx_PUBLICKEYBYTES ] , const unsigned char client_sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char server_pk [ crypto_kx_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kx_client_session_keys`](../crypto.lm2#L5053):**

```lm2
crypto\libsodium\crypto_kx_client_session_keys(input_rx input_tx input_client_pk input_client_sk input_server_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kx.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d50767ae7769312"></a>
## `crypto_kx_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_PUBLICKEYBYTES_b0e4b9b75e` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_SECRETKEYBYTES_622ba00228` | — |

```c
SODIUM_EXPORT int crypto_kx_keypair ( unsigned char pk [ crypto_kx_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kx_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kx_keypair`](../crypto.lm2#L5021):**

```lm2
crypto\libsodium\crypto_kx_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kx.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_151cc178675cf2b8"></a>
## `crypto_kx_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_kx_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_kx_primitive`](../crypto.lm2#L6090):**

```lm2
crypto\libsodium\crypto_kx_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8748a7d48209f00e"></a>
## `crypto_kx_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kx_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kx_publickeybytes`](../crypto.lm2#L7075):**

```lm2
crypto\libsodium\crypto_kx_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b776d79e737ce07"></a>
## `crypto_kx_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kx_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kx_secretkeybytes`](../crypto.lm2#L7080):**

```lm2
crypto\libsodium\crypto_kx_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea00f13feea4d622"></a>
## `crypto_kx_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_PUBLICKEYBYTES_b0e4b9b75e` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_SECRETKEYBYTES_622ba00228` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kx_SEEDBYTES_40a37144e9` | — |

```c
SODIUM_EXPORT int crypto_kx_seed_keypair ( unsigned char pk [ crypto_kx_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kx_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kx_seed_keypair`](../crypto.lm2#L5035):**

```lm2
crypto\libsodium\crypto_kx_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kx.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e9791bb3578b8af"></a>
## `crypto_kx_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kx_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kx_seedbytes`](../crypto.lm2#L7085):**

```lm2
crypto\libsodium\crypto_kx_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfdebc6301b469e8"></a>
## `crypto_kx_server_session_keys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rx` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_SESSIONKEYBYTES_bb1fd281a1` | — |
| `tx` | `c.lmx_base_libsodium_unsigned_char_crypto_kx_SESSIONKEYBYTES_bb1fd281a1` | — |
| `server_pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kx_PUBLICKEYBYTES_f56971af43` | — |
| `server_sk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kx_SECRETKEYBYTES_fe22834086` | — |
| `client_pk` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_kx_PUBLICKEYBYTES_f56971af43` | — |

```c
SODIUM_EXPORT int crypto_kx_server_session_keys ( unsigned char rx [ crypto_kx_SESSIONKEYBYTES ] , unsigned char tx [ crypto_kx_SESSIONKEYBYTES ] , const unsigned char server_pk [ crypto_kx_PUBLICKEYBYTES ] , const unsigned char server_sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char client_pk [ crypto_kx_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_kx_server_session_keys`](../crypto.lm2#L5070):**

```lm2
crypto\libsodium\crypto_kx_server_session_keys(input_rx input_tx input_server_pk input_server_sk input_client_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kx.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36e6b0a8f6c1d4d3"></a>
## `crypto_kx_sessionkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_kx_sessionkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_kx_sessionkeybytes`](../crypto.lm2#L7090):**

```lm2
crypto\libsodium\crypto_kx_sessionkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e0a08d902c238b9"></a>
## `crypto_onetimeauth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_onetimeauth_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Одноразовый secret key для authentication этого сообщения. Требуется crypto_onetimeauth_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth`](../crypto.lm2#L3698):**

```lm2
crypto\libsodium\crypto_onetimeauth(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L34) · [crypto_onetimeauth.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L24)


<a id="method-capi_0a742400fb68cc48"></a>
## `crypto_onetimeauth_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_onetimeauth_bytes`](../crypto.lm2#L7095):**

```lm2
crypto\libsodium\crypto_onetimeauth_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32d7ceed00ce6a7d"></a>
## `crypto_onetimeauth_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_onetimeauth_state` | [inout] State incremental authentication calculation, завершаемого для получения tag. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_onetimeauth_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth_final ( crypto_onetimeauth_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_final`](../crypto.lm2#L5613):**

```lm2
crypto\libsodium\crypto_onetimeauth_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L54) · [crypto_onetimeauth.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L55)


<a id="method-capi_d6461aa8bc98b8aa"></a>
## `crypto_onetimeauth_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_onetimeauth_state` | [out] Объект state, инициализируемый для нового incremental authentication calculation. |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] One-time authentication key для инициализации state. Требуется crypto_onetimeauth_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth_init ( crypto_onetimeauth_state * state , const unsigned char * key ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_init`](../crypto.lm2#L5587):**

```lm2
crypto\libsodium\crypto_onetimeauth_init(input_state input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L44) · [crypto_onetimeauth.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L38)


<a id="method-capi_31b504a35716f19b"></a>
## `crypto_onetimeauth_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_onetimeauth_keybytes`](../crypto.lm2#L7100):**

```lm2
crypto\libsodium\crypto_onetimeauth_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70e827b411095391"></a>
## `crypto_onetimeauth_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_onetimeauth_KEYBYTES_60342ad9bc` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_onetimeauth_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_onetimeauth_keygen ( unsigned char k [ crypto_onetimeauth_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_onetimeauth_keygen`](../crypto.lm2#L2055):**

```lm2
crypto\libsodium\crypto_onetimeauth_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L58) · [crypto_onetimeauth.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L68)


<a id="method-capi_6fba656353272e5c"></a>
## `crypto_onetimeauth_poly1305`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_onetimeauth_poly1305_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Одноразовый secret key для authentication этого сообщения. Требуется crypto_onetimeauth_poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_poly1305`](../crypto.lm2#L3706):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L35) · [onetimeauth_poly1305.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L18)


<a id="method-capi_3ac714b5a1391fe1"></a>
## `crypto_onetimeauth_poly1305_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_onetimeauth_poly1305_bytes`](../crypto.lm2#L7105):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth_poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a32bbdb92e5f34a"></a>
## `crypto_onetimeauth_poly1305_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_onetimeauth_poly1305_state` | [inout] State incremental authentication calculation, завершаемого для получения tag. |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag. Требуется crypto_onetimeauth_poly1305_BYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_final ( crypto_onetimeauth_poly1305_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_poly1305_final`](../crypto.lm2#L5575):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_final(input_state input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L60) · [onetimeauth_poly1305.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L49)


<a id="method-capi_33704822936188a7"></a>
## `crypto_onetimeauth_poly1305_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_onetimeauth_poly1305_state` | [out] Объект state, инициализируемый для нового incremental authentication calculation. |
| `key` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] One-time authentication key для инициализации state. Требуется crypto_onetimeauth_poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_init ( crypto_onetimeauth_poly1305_state * state , const unsigned char * key ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_poly1305_init`](../crypto.lm2#L5549):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_init(input_state input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L49) · [onetimeauth_poly1305.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L34)


<a id="method-capi_46921b4e2afd74a5"></a>
## `crypto_onetimeauth_poly1305_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_onetimeauth_poly1305_keybytes`](../crypto.lm2#L7110):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth_poly1305.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25cf44e617415305"></a>
## `crypto_onetimeauth_poly1305_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_onetimeauth_poly1305_KEYBYT_2ccc81dae7` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_onetimeauth_poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_onetimeauth_poly1305_keygen ( unsigned char k [ crypto_onetimeauth_poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_onetimeauth_poly1305_keygen`](../crypto.lm2#L2064):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L65) · [onetimeauth_poly1305.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L73)


<a id="method-capi_9a10a8278da76c41"></a>
## `crypto_onetimeauth_poly1305_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_onetimeauth_poly1305_statebytes`](../crypto.lm2#L7115):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth_poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a68eb2f1f134d535"></a>
## `crypto_onetimeauth_poly1305_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_onetimeauth_poly1305_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_update ( crypto_onetimeauth_poly1305_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_poly1305_update`](../crypto.lm2#L5563):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L54) · [onetimeauth_poly1305.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L41)


<a id="method-capi_55b5aa61e2facc05"></a>
## `crypto_onetimeauth_poly1305_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Ожидаемый authentication tag для сравнения с tag, вычисленным для сообщения. Требуется crypto_onetimeauth_poly1305_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Одноразовый secret key для authentication этого сообщения. Требуется crypto_onetimeauth_poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_poly1305_verify`](../crypto.lm2#L2483):**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_verify(input_h input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L42) · [onetimeauth_poly1305.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L25)


<a id="method-capi_96d99ddd863829df"></a>
## `crypto_onetimeauth_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_onetimeauth_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_onetimeauth_primitive`](../crypto.lm2#L6095):**

```lm2
crypto\libsodium\crypto_onetimeauth_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7552414123145dd1"></a>
## `crypto_onetimeauth_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_onetimeauth_statebytes`](../crypto.lm2#L7120):**

```lm2
crypto\libsodium\crypto_onetimeauth_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19ad26f4909f76bb"></a>
## `crypto_onetimeauth_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_onetimeauth_state` | [inout] State incremental calculation, обновляемый очередными bytes сообщения. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |

```c
SODIUM_EXPORT int crypto_onetimeauth_update ( crypto_onetimeauth_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_update`](../crypto.lm2#L5601):**

```lm2
crypto\libsodium\crypto_onetimeauth_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L48) · [crypto_onetimeauth.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L46)


<a id="method-capi_0d7a4634071b7538"></a>
## `crypto_onetimeauth_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Ожидаемый authentication tag для сравнения с tag, вычисленным для сообщения. Требуется crypto_onetimeauth_BYTES bytes. |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes сообщения для вычисления authentication tag. |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes для чтения из in. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Одноразовый secret key для authentication этого сообщения. Требуется crypto_onetimeauth_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_onetimeauth_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_onetimeauth_verify`](../crypto.lm2#L2491):**

```lm2
crypto\libsodium\crypto_onetimeauth_verify(input_h input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L39) · [crypto_onetimeauth.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L31)


<a id="method-capi_3e0d22a24ca60e8b"></a>
## `crypto_pwhash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_const_fb410c15f8` | — |
| `outlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_const_261bf34d7d` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |
| `alg` | `int` | — |

```c
SODIUM_EXPORT int crypto_pwhash ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

С помощью этой function не забудьте сохранить все parameter, включая идентификатор алгоритма, чтобы получить детерминированный результат. Определения crypto_pwhash_*, включая crypto_pwhash_ALG_DEFAULT, могут измениться.

**Native result:** `int`.

**Форма вызова [`crypto_pwhash`](../crypto.lm2#L4667):**

```lm2
crypto\libsodium\crypto_pwhash(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L97) · [crypto_pwhash.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L104)


<a id="method-capi_dcc24781dac94f5d"></a>
## `crypto_pwhash_alg_argon2i13`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int crypto_pwhash_alg_argon2i13 ( void )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_alg_argon2i13`](../crypto.lm2#L6201):**

```lm2
crypto\libsodium\crypto_pwhash_alg_argon2i13()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c60a76e3863a31bc"></a>
## `crypto_pwhash_alg_argon2id13`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int crypto_pwhash_alg_argon2id13 ( void )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_alg_argon2id13`](../crypto.lm2#L6206):**

```lm2
crypto\libsodium\crypto_pwhash_alg_argon2id13()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_462ebf0d292edb79"></a>
## `crypto_pwhash_alg_default`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int crypto_pwhash_alg_default ( void )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_alg_default`](../crypto.lm2#L6211):**

```lm2
crypto\libsodium\crypto_pwhash_alg_default()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b3b04342955c580"></a>
## `crypto_pwhash_argon2i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_const_fb410c15f8` | — |
| `outlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_const_261bf34d7d` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |
| `alg` | `int` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2i`](../crypto.lm2#L4679):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2i.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_395acf7fa0fb036a"></a>
## `crypto_pwhash_argon2i_alg_argon2i13`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int crypto_pwhash_argon2i_alg_argon2i13 ( void )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2i_alg_argon2i13`](../crypto.lm2#L6216):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_alg_argon2i13()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8598a375b1ee9722"></a>
## `crypto_pwhash_argon2i_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_bytes_max`](../crypto.lm2#L7125):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7227bc505a5cf7ad"></a>
## `crypto_pwhash_argon2i_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_bytes_min`](../crypto.lm2#L7130):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_583a4c9aae5d55e5"></a>
## `crypto_pwhash_argon2i_memlimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_memlimit_interactive`](../crypto.lm2#L7135):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_memlimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07be4f3a23c0f9c4"></a>
## `crypto_pwhash_argon2i_memlimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_memlimit_max`](../crypto.lm2#L7140):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_memlimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a746d5b651c5a43"></a>
## `crypto_pwhash_argon2i_memlimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_memlimit_min`](../crypto.lm2#L7145):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_memlimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f155883aac27aa83"></a>
## `crypto_pwhash_argon2i_memlimit_moderate`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_moderate ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_memlimit_moderate`](../crypto.lm2#L7150):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_memlimit_moderate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_911838eb5a2a225c"></a>
## `crypto_pwhash_argon2i_memlimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_memlimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_memlimit_sensitive`](../crypto.lm2#L7155):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_memlimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ad31b8bd742c2dd"></a>
## `crypto_pwhash_argon2i_opslimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_opslimit_interactive`](../crypto.lm2#L7160):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_opslimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_697526603beb562f"></a>
## `crypto_pwhash_argon2i_opslimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_opslimit_max`](../crypto.lm2#L7165):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_opslimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3150234ac34f0b9e"></a>
## `crypto_pwhash_argon2i_opslimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_opslimit_min`](../crypto.lm2#L7170):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_opslimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8745c2ce5ff3be4c"></a>
## `crypto_pwhash_argon2i_opslimit_moderate`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_moderate ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_opslimit_moderate`](../crypto.lm2#L7175):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_opslimit_moderate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da3e16fdd06cc600"></a>
## `crypto_pwhash_argon2i_opslimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_opslimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_opslimit_sensitive`](../crypto.lm2#L7180):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_opslimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3253e273c3409d40"></a>
## `crypto_pwhash_argon2i_passwd_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_passwd_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_passwd_max`](../crypto.lm2#L7185):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_passwd_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9defaa42f57fe75b"></a>
## `crypto_pwhash_argon2i_passwd_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_passwd_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_passwd_min`](../crypto.lm2#L7190):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_passwd_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21ea4b56c1dff81d"></a>
## `crypto_pwhash_argon2i_saltbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_saltbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_saltbytes`](../crypto.lm2#L7195):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e45c94511910ca69"></a>
## `crypto_pwhash_argon2i_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_char_crypto_pwhash_argon2i_STRBYTES_aa7b808e89` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i_str ( char out [ crypto_pwhash_argon2i_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2i_str`](../crypto.lm2#L2276):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2i.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_554bb3b02d59ee3e"></a>
## `crypto_pwhash_argon2i_str_needs_rehash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2i_str_needs_rehash`](../crypto.lm2#L2326):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_str_needs_rehash(input_str input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2i.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da1133c3298e42ef"></a>
## `crypto_pwhash_argon2i_str_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2i_str_verify`](../crypto.lm2#L2361):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_str_verify(input_str input_passwd input_passwdlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2i.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df799ca12c52ef72"></a>
## `crypto_pwhash_argon2i_strbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2i_strbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2i_strbytes`](../crypto.lm2#L7200):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_strbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9767667f50beb2e5"></a>
## `crypto_pwhash_argon2i_strprefix`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_pwhash_argon2i_strprefix ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_pwhash_argon2i_strprefix`](../crypto.lm2#L6100):**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_strprefix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5fee9e0711941ec0"></a>
## `crypto_pwhash_argon2id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_const_fb410c15f8` | — |
| `outlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_const_261bf34d7d` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |
| `alg` | `int` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2id`](../crypto.lm2#L4691):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2id.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c22c1891d171433"></a>
## `crypto_pwhash_argon2id_alg_argon2id13`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int crypto_pwhash_argon2id_alg_argon2id13 ( void )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2id_alg_argon2id13`](../crypto.lm2#L6221):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_alg_argon2id13()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13bb9553631dec1c"></a>
## `crypto_pwhash_argon2id_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_bytes_max`](../crypto.lm2#L7205):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16c40e0591b4c8f0"></a>
## `crypto_pwhash_argon2id_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_bytes_min`](../crypto.lm2#L7210):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8fead4cac59e58d0"></a>
## `crypto_pwhash_argon2id_memlimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_memlimit_interactive`](../crypto.lm2#L7215):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_memlimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4704c7f96beb590"></a>
## `crypto_pwhash_argon2id_memlimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_memlimit_max`](../crypto.lm2#L7220):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_memlimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d973cb2baad79e98"></a>
## `crypto_pwhash_argon2id_memlimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_memlimit_min`](../crypto.lm2#L7225):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_memlimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae8031a172111465"></a>
## `crypto_pwhash_argon2id_memlimit_moderate`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_moderate ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_memlimit_moderate`](../crypto.lm2#L7230):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_memlimit_moderate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8de48d923bf20e18"></a>
## `crypto_pwhash_argon2id_memlimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_memlimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_memlimit_sensitive`](../crypto.lm2#L7235):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_memlimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f87dd5bab364025"></a>
## `crypto_pwhash_argon2id_opslimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_opslimit_interactive`](../crypto.lm2#L7240):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_opslimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e338a175c96c300"></a>
## `crypto_pwhash_argon2id_opslimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_opslimit_max`](../crypto.lm2#L7245):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_opslimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d57359cd2e9417ec"></a>
## `crypto_pwhash_argon2id_opslimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_opslimit_min`](../crypto.lm2#L7250):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_opslimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_803061d855ed43a2"></a>
## `crypto_pwhash_argon2id_opslimit_moderate`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_moderate ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_opslimit_moderate`](../crypto.lm2#L7255):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_opslimit_moderate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5152039162c9f07d"></a>
## `crypto_pwhash_argon2id_opslimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_opslimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_opslimit_sensitive`](../crypto.lm2#L7260):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_opslimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dce9e92f2fa3e92a"></a>
## `crypto_pwhash_argon2id_passwd_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_passwd_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_passwd_max`](../crypto.lm2#L7265):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_passwd_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc958171ca833fb1"></a>
## `crypto_pwhash_argon2id_passwd_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_passwd_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_passwd_min`](../crypto.lm2#L7270):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_passwd_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_01e7a85deb6823f6"></a>
## `crypto_pwhash_argon2id_saltbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_saltbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_saltbytes`](../crypto.lm2#L7275):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_092e8b9e2219a0a2"></a>
## `crypto_pwhash_argon2id_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_char_crypto_pwhash_argon2id_STRBYTES_5bd07d2405` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id_str ( char out [ crypto_pwhash_argon2id_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2id_str`](../crypto.lm2#L2294):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2id.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_823c81712694244a"></a>
## `crypto_pwhash_argon2id_str_needs_rehash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2id_str_needs_rehash`](../crypto.lm2#L2333):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_str_needs_rehash(input_str input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2id.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e429f4ff4397af81"></a>
## `crypto_pwhash_argon2id_str_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_argon2id_str_verify`](../crypto.lm2#L2368):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_str_verify(input_str input_passwd input_passwdlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2id.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38876971f833cb8a"></a>
## `crypto_pwhash_argon2id_strbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_argon2id_strbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_argon2id_strbytes`](../crypto.lm2#L7280):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_strbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_230ffc520549a12a"></a>
## `crypto_pwhash_argon2id_strprefix`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_pwhash_argon2id_strprefix ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_pwhash_argon2id_strprefix`](../crypto.lm2#L6105):**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_strprefix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_641ab7449bbc48b6"></a>
## `crypto_pwhash_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_bytes_max`](../crypto.lm2#L7285):**

```lm2
crypto\libsodium\crypto_pwhash_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e47bc0e0fd235559"></a>
## `crypto_pwhash_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_bytes_min`](../crypto.lm2#L7290):**

```lm2
crypto\libsodium\crypto_pwhash_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b47549ead5916342"></a>
## `crypto_pwhash_memlimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_memlimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_memlimit_interactive`](../crypto.lm2#L7295):**

```lm2
crypto\libsodium\crypto_pwhash_memlimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3edc9818b711d4cb"></a>
## `crypto_pwhash_memlimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_memlimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_memlimit_max`](../crypto.lm2#L7300):**

```lm2
crypto\libsodium\crypto_pwhash_memlimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b3683bb6ef66d78"></a>
## `crypto_pwhash_memlimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_memlimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_memlimit_min`](../crypto.lm2#L7305):**

```lm2
crypto\libsodium\crypto_pwhash_memlimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_01ab61afd90aaba5"></a>
## `crypto_pwhash_memlimit_moderate`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_memlimit_moderate ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_memlimit_moderate`](../crypto.lm2#L7310):**

```lm2
crypto\libsodium\crypto_pwhash_memlimit_moderate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8aa12e6db681b50"></a>
## `crypto_pwhash_memlimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_memlimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_memlimit_sensitive`](../crypto.lm2#L7315):**

```lm2
crypto\libsodium\crypto_pwhash_memlimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_488a42e56b223b3c"></a>
## `crypto_pwhash_opslimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_opslimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_opslimit_interactive`](../crypto.lm2#L7320):**

```lm2
crypto\libsodium\crypto_pwhash_opslimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fdbd2235227aa1c"></a>
## `crypto_pwhash_opslimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_opslimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_opslimit_max`](../crypto.lm2#L7325):**

```lm2
crypto\libsodium\crypto_pwhash_opslimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54aad7121a08a62f"></a>
## `crypto_pwhash_opslimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_opslimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_opslimit_min`](../crypto.lm2#L7330):**

```lm2
crypto\libsodium\crypto_pwhash_opslimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48238ae2fec5fc08"></a>
## `crypto_pwhash_opslimit_moderate`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_opslimit_moderate ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_opslimit_moderate`](../crypto.lm2#L7335):**

```lm2
crypto\libsodium\crypto_pwhash_opslimit_moderate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a71ed2656325badf"></a>
## `crypto_pwhash_opslimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_opslimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_opslimit_sensitive`](../crypto.lm2#L7340):**

```lm2
crypto\libsodium\crypto_pwhash_opslimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b7f91844ec94b70"></a>
## `crypto_pwhash_passwd_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_passwd_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_passwd_max`](../crypto.lm2#L7345):**

```lm2
crypto\libsodium\crypto_pwhash_passwd_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed350b5cba3a1a2a"></a>
## `crypto_pwhash_passwd_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_passwd_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_passwd_min`](../crypto.lm2#L7350):**

```lm2
crypto\libsodium\crypto_pwhash_passwd_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71608ed385645ed9"></a>
## `crypto_pwhash_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_pwhash_primitive ( void ) __attribute__ ( ( warn_unused_result ) )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_pwhash_primitive`](../crypto.lm2#L6110):**

```lm2
crypto\libsodium\crypto_pwhash_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b0f4f2b473dc68f"></a>
## `crypto_pwhash_saltbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_saltbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_saltbytes`](../crypto.lm2#L7355):**

```lm2
crypto\libsodium\crypto_pwhash_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09add31a8de09e8d"></a>
## `crypto_pwhash_scryptsalsa208sha256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_const_fb410c15f8` | — |
| `outlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `salt` | `c.lmx_base_libsodium_readonly_unsigned_char_const_261bf34d7d` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256 ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256`](../crypto.lm2#L4713):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7139a1267eef2e0c"></a>
## `crypto_pwhash_scryptsalsa208sha256_bytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_bytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_bytes_max`](../crypto.lm2#L7360):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f350bb8da6bfa8c4"></a>
## `crypto_pwhash_scryptsalsa208sha256_bytes_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_bytes_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_bytes_min`](../crypto.lm2#L7365):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63fb6d1ef35a9559"></a>
## `crypto_pwhash_scryptsalsa208sha256_ll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `passwd` | `c.lmx_base_libsodium_readonly_uint8_t_5a2b066b65` | — |
| `passwdlen` | `size_t` | — |
| `salt` | `c.lmx_base_libsodium_readonly_uint8_t_5a2b066b65` | — |
| `saltlen` | `size_t` | — |
| `N` | `c.uint64_t` | — |
| `r` | `c.uint32_t` | — |
| `p` | `c.uint32_t` | — |
| `buf` | `@c.uint8_t` | — |
| `buflen` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_ll ( const uint8_t * passwd , size_t passwdlen , const uint8_t * salt , size_t saltlen , uint64_t N , uint32_t r , uint32_t p , uint8_t * buf , size_t buflen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_ll`](../crypto.lm2#L2435):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_ll(input_passwd input_passwdlen input_salt input_saltlen input_N input_r input_p input_buf input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac61a7386161c6df"></a>
## `crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../crypto.lm2#L7370):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c99ca2a6d79b330d"></a>
## `crypto_pwhash_scryptsalsa208sha256_memlimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../crypto.lm2#L7375):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4343603bd190822"></a>
## `crypto_pwhash_scryptsalsa208sha256_memlimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../crypto.lm2#L7380):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_860812f33189d01b"></a>
## `crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../crypto.lm2#L7385):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4c554f10bc4b504"></a>
## `crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_interactive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../crypto.lm2#L7390):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63275bc51d8461e6"></a>
## `crypto_pwhash_scryptsalsa208sha256_opslimit_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../crypto.lm2#L7395):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7aaf81cc09a39f20"></a>
## `crypto_pwhash_scryptsalsa208sha256_opslimit_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../crypto.lm2#L7400):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84fa5403bda99924"></a>
## `crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../crypto.lm2#L7405):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4faf2549121cccfa"></a>
## `crypto_pwhash_scryptsalsa208sha256_passwd_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_passwd_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_passwd_max`](../crypto.lm2#L7410):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3c090d0eafce45a"></a>
## `crypto_pwhash_scryptsalsa208sha256_passwd_min`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_passwd_min ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_passwd_min`](../crypto.lm2#L7415):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8cdd2e63dbd01d8"></a>
## `crypto_pwhash_scryptsalsa208sha256_saltbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_saltbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_saltbytes`](../crypto.lm2#L7420):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59713471c680310c"></a>
## `crypto_pwhash_scryptsalsa208sha256_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_char_crypto_pwhash_scryptsalsa208sha256_STRBYTES_e80efb1d87` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str ( char out [ crypto_pwhash_scryptsalsa208sha256_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_str`](../crypto.lm2#L2312):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf0c4b208d0812ef"></a>
## `crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../crypto.lm2#L2340):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash(input_str input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5563b58084b3cc2a"></a>
## `crypto_pwhash_scryptsalsa208sha256_str_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_str_verify`](../crypto.lm2#L2375):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_verify(input_str input_passwd input_passwdlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d24a59b115457b86"></a>
## `crypto_pwhash_scryptsalsa208sha256_strbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_scryptsalsa208sha256_strbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_strbytes`](../crypto.lm2#L7425):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_877eed32ca1de9ef"></a>
## `crypto_pwhash_scryptsalsa208sha256_strprefix`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_pwhash_scryptsalsa208sha256_strprefix ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_pwhash_scryptsalsa208sha256_strprefix`](../crypto.lm2#L6115):**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strprefix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa4a2d7eb34af807"></a>
## `crypto_pwhash_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_char_crypto_pwhash_STRBYTES_283ac46b80` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_str ( char out [ crypto_pwhash_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Выходная string уже содержит все необходимые parameter, включая идентификатор алгоритма. string — это все, что необходимо сохранить для проверки пароля.

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_str`](../crypto.lm2#L2258):**

```lm2
crypto\libsodium\crypto_pwhash_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L110) · [crypto_pwhash.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L116)


<a id="method-capi_c3d97821a6b58b39"></a>
## `crypto_pwhash_str_alg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_char_crypto_pwhash_STRBYTES_283ac46b80` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |
| `alg` | `int` | — |

```c
SODIUM_EXPORT int crypto_pwhash_str_alg ( char out [ crypto_pwhash_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_str_alg`](../crypto.lm2#L2238):**

```lm2
crypto\libsodium\crypto_pwhash_str_alg(input_out input_passwd input_passwdlen input_opslimit input_memlimit input_alg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5450c06c674d3172"></a>
## `crypto_pwhash_str_needs_rehash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `opslimit` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `memlimit` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_pwhash_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_str_needs_rehash`](../crypto.lm2#L2347):**

```lm2
crypto\libsodium\crypto_pwhash_str_needs_rehash(input_str input_opslimit input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ecd6e766b26d4b4"></a>
## `crypto_pwhash_str_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `passwd` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `passwdlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_pwhash_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_pwhash_str_verify`](../crypto.lm2#L2382):**

```lm2
crypto\libsodium\crypto_pwhash_str_verify(input_str input_passwd input_passwdlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efefb980a5ccbc1a"></a>
## `crypto_pwhash_strbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_pwhash_strbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_pwhash_strbytes`](../crypto.lm2#L7430):**

```lm2
crypto\libsodium\crypto_pwhash_strbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dafc0c6063816ab1"></a>
## `crypto_pwhash_strprefix`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_pwhash_strprefix ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_pwhash_strprefix`](../crypto.lm2#L6120):**

```lm2
crypto\libsodium\crypto_pwhash_strprefix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c4ccb01e98572c3"></a>
## `crypto_scalarmult`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult`](../crypto.lm2#L3217):**

```lm2
crypto\libsodium\crypto_scalarmult(input_q input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L29) · [crypto_scalarmult.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L38)


<a id="method-capi_4dbe1b778c7fc29e"></a>
## `crypto_scalarmult_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_base`](../crypto.lm2#L3557):**

```lm2
crypto\libsodium\crypto_scalarmult_base(input_q input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e9209d0ac8436cc"></a>
## `crypto_scalarmult_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_bytes`](../crypto.lm2#L7435):**

```lm2
crypto\libsodium\crypto_scalarmult_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81ff33abd79bf195"></a>
## `crypto_scalarmult_curve25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_curve25519 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_curve25519`](../crypto.lm2#L3225):**

```lm2
crypto\libsodium\crypto_scalarmult_curve25519(input_q input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_curve25519.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L20) · [crypto_scalarmult_curve25519.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L29)


<a id="method-capi_906ae1f67710f387"></a>
## `crypto_scalarmult_curve25519_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_curve25519_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_curve25519_base`](../crypto.lm2#L3563):**

```lm2
crypto\libsodium\crypto_scalarmult_curve25519_base(input_q input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_curve25519.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03d04b6964d23d99"></a>
## `crypto_scalarmult_curve25519_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_curve25519_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_curve25519_bytes`](../crypto.lm2#L7440):**

```lm2
crypto\libsodium\crypto_scalarmult_curve25519_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_curve25519.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4107c57c416e135"></a>
## `crypto_scalarmult_curve25519_scalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_curve25519_scalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_curve25519_scalarbytes`](../crypto.lm2#L7445):**

```lm2
crypto\libsodium\crypto_scalarmult_curve25519_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_curve25519.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8be56e6988ce8d9"></a>
## `crypto_scalarmult_ed25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_ed25519`](../crypto.lm2#L3233):**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519(input_q input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L21) · [crypto_scalarmult_ed25519.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L30)


<a id="method-capi_b524a891e1e09077"></a>
## `crypto_scalarmult_ed25519_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_ed25519_base`](../crypto.lm2#L3569):**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_base(input_q input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8893937c329d29f"></a>
## `crypto_scalarmult_ed25519_base_noclamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519_base_noclamp ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_ed25519_base_noclamp`](../crypto.lm2#L3575):**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_base_noclamp(input_q input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ed25519.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_775d9a54866f5668"></a>
## `crypto_scalarmult_ed25519_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_ed25519_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_ed25519_bytes`](../crypto.lm2#L7450):**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_ed25519.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_173817948c980ff9"></a>
## `crypto_scalarmult_ed25519_noclamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519_noclamp ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_ed25519_noclamp`](../crypto.lm2#L3240):**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_noclamp(input_q input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ed25519.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bb96ad1865c21c7"></a>
## `crypto_scalarmult_ed25519_scalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_ed25519_scalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_ed25519_scalarbytes`](../crypto.lm2#L7455):**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_ed25519.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_260a04dcca335ace"></a>
## `crypto_scalarmult_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_scalarmult_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_scalarmult_primitive`](../crypto.lm2#L6125):**

```lm2
crypto\libsodium\crypto_scalarmult_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb11abe146ab3a3b"></a>
## `crypto_scalarmult_ristretto255`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `p` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_ristretto255 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_ristretto255`](../crypto.lm2#L3248):**

```lm2
crypto\libsodium\crypto_scalarmult_ristretto255(input_q input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ristretto255.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L21) · [crypto_scalarmult_ristretto255.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L30)


<a id="method-capi_6b794fc5e2f7d5ea"></a>
## `crypto_scalarmult_ristretto255_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_scalarmult_ristretto255_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_scalarmult_ristretto255_base`](../crypto.lm2#L3581):**

```lm2
crypto\libsodium\crypto_scalarmult_ristretto255_base(input_q input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ristretto255.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33e7500d6061f8f0"></a>
## `crypto_scalarmult_ristretto255_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_ristretto255_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_ristretto255_bytes`](../crypto.lm2#L7460):**

```lm2
crypto\libsodium\crypto_scalarmult_ristretto255_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_ristretto255.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7da76e9c4f5ec47"></a>
## `crypto_scalarmult_ristretto255_scalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_ristretto255_scalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_ristretto255_scalarbytes`](../crypto.lm2#L7465):**

```lm2
crypto\libsodium\crypto_scalarmult_ristretto255_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_ristretto255.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ca5b40ff9e44101"></a>
## `crypto_scalarmult_scalarbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_scalarmult_scalarbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_scalarmult_scalarbytes`](../crypto.lm2#L7470):**

```lm2
crypto\libsodium\crypto_scalarmult_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f10e1bec0a0c406"></a>
## `crypto_secretbox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer ciphertext с padding; сначала BOXZEROBYTES zero bytes, затем authentication tag и зашифрованные данные. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer plaintext с обязательным начальным zero padding длиной ZEROBYTES. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в m, включая обязательный начальный zero padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox`](../crypto.lm2#L2653):**

```lm2
crypto\libsodium\crypto_secretbox(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L79) · [crypto_secretbox.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L48)


<a id="method-capi_f1c42a2e6bfe928e"></a>
## `crypto_secretbox_boxzerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_boxzerobytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_boxzerobytes`](../crypto.lm2#L7475):**

```lm2
crypto\libsodium\crypto_secretbox_boxzerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f76ba4d2ebabf72a"></a>
## `crypto_secretbox_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_secretbox_MACBYTES bytes. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_detached`](../crypto.lm2#L4145):**

```lm2
crypto\libsodium\crypto_secretbox_detached(input_c input_mac input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L48) · [crypto_secretbox_easy.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L17)


<a id="method-capi_ec4583545c41e0fe"></a>
## `crypto_secretbox_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag, за которым следует ciphertext. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_easy`](../crypto.lm2#L2662):**

```lm2
crypto\libsodium\crypto_secretbox_easy(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L37) · [crypto_secretbox_easy.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L71)


<a id="method-capi_4e3c943d64ee5de6"></a>
## `crypto_secretbox_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_keybytes`](../crypto.lm2#L7480):**

```lm2
crypto\libsodium\crypto_secretbox_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e5f28845d38ea58"></a>
## `crypto_secretbox_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_secretbox_KEYBYTES_6c277525e6` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_secretbox_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_secretbox_keygen ( unsigned char k [ crypto_secretbox_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_secretbox_keygen`](../crypto.lm2#L2073):**

```lm2
crypto\libsodium\crypto_secretbox_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L65) · [crypto_secretbox.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L63)


<a id="method-capi_892145b3988c65f1"></a>
## `crypto_secretbox_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_macbytes`](../crypto.lm2#L7485):**

```lm2
crypto\libsodium\crypto_secretbox_macbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_adf7766535931a6c"></a>
## `crypto_secretbox_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_messagebytes_max`](../crypto.lm2#L7490):**

```lm2
crypto\libsodium\crypto_secretbox_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a932b334201e64dd"></a>
## `crypto_secretbox_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_noncebytes`](../crypto.lm2#L7495):**

```lm2
crypto\libsodium\crypto_secretbox_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1889b68b0fbca317"></a>
## `crypto_secretbox_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer plaintext с сохранённым начальным zero padding длиной ZEROBYTES. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer ciphertext с padding, включая начальные BOXZEROBYTES zero bytes и authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в buffer ciphertext c с padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_open`](../crypto.lm2#L2805):**

```lm2
crypto\libsodium\crypto_secretbox_open(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L84) · [crypto_secretbox.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L56)


<a id="method-capi_9f91ce49971552f1"></a>
## `crypto_secretbox_open_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; tag передаётся отдельно. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_secretbox_MACBYTES bytes. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельного tag. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_open_detached`](../crypto.lm2#L3164):**

```lm2
crypto\libsodium\crypto_secretbox_open_detached(input_m input_c input_mac input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L56) · [crypto_secretbox_easy.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L83)


<a id="method-capi_ac9f204d57e340d5"></a>
## `crypto_secretbox_open_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной authentication tag, за которым следует ciphertext. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число входных bytes, включая authentication tag перед ciphertext. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_open_easy`](../crypto.lm2#L2814):**

```lm2
crypto\libsodium\crypto_secretbox_open_easy(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L42) · [crypto_secretbox_easy.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L138)


<a id="method-capi_443ecbd2bfb9e203"></a>
## `crypto_secretbox_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_secretbox_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_secretbox_primitive`](../crypto.lm2#L6130):**

```lm2
crypto\libsodium\crypto_secretbox_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90adee2b03990c5b"></a>
## `crypto_secretbox_xchacha20poly1305_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для ciphertext; tag записывается отдельно. |
| `mac` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для отдельного authentication tag. Требуется crypto_secretbox_xchacha20poly1305_MACBYTES bytes. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_xchacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_detached`](../crypto.lm2#L4155):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L49) · [secretbox_xchacha20poly1305.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L19)


<a id="method-capi_acbaf4d945e6004a"></a>
## `crypto_secretbox_xchacha20poly1305_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для authentication tag, за которым следует ciphertext. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext для encryption и authentication. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes plaintext в m. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_xchacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_easy`](../crypto.lm2#L2671):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_easy(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L33) · [secretbox_xchacha20poly1305.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L75)


<a id="method-capi_ec2818a1186acc56"></a>
## `crypto_secretbox_xchacha20poly1305_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_keybytes`](../crypto.lm2#L7500):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xchacha20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f81f4e6582f5ed2"></a>
## `crypto_secretbox_xchacha20poly1305_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_macbytes`](../crypto.lm2#L7505):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_macbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05d0d678723038d0"></a>
## `crypto_secretbox_xchacha20poly1305_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_messagebytes_max`](../crypto.lm2#L7510):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2da6d858905c496d"></a>
## `crypto_secretbox_xchacha20poly1305_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_noncebytes`](../crypto.lm2#L7515):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xchacha20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c378a6708ba4044e"></a>
## `crypto_secretbox_xchacha20poly1305_open_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной ciphertext; tag передаётся отдельно. |
| `mac` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Отдельный authentication tag для проверки. Требуется crypto_secretbox_xchacha20poly1305_MACBYTES bytes. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes ciphertext без отдельного tag. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_xchacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_open_detached`](../crypto.lm2#L3174):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L58) · [secretbox_xchacha20poly1305.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L89)


<a id="method-capi_6b91931ceab6b49a"></a>
## `crypto_secretbox_xchacha20poly1305_open_easy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для plaintext после проверки authentication. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной authentication tag, за которым следует ciphertext. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число входных bytes, включая authentication tag перед ciphertext. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_xchacha20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_xchacha20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_xchacha20poly1305_open_easy`](../crypto.lm2#L2823):**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L41) · [secretbox_xchacha20poly1305.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L144)


<a id="method-capi_04f9902e451073bc"></a>
## `crypto_secretbox_xsalsa20poly1305`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer ciphertext с padding; сначала BOXZEROBYTES zero bytes, затем authentication tag и зашифрованные данные. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer plaintext с обязательным начальным zero padding длиной ZEROBYTES. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в m, включая обязательный начальный zero padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_xsalsa20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_xsalsa20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_xsalsa20poly1305 ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305`](../crypto.lm2#L2680):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xsalsa20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L34) · [secretbox_xsalsa20poly1305.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L8)


<a id="method-capi_2a00a65d01672793"></a>
## `crypto_secretbox_xsalsa20poly1305_boxzerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_boxzerobytes ( void )
```

-- Интерфейс совместимости с NaCl ; Требует заполнения -

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../crypto.lm2#L7521):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_boxzerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L53) · [crypto_secretbox_xsalsa20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L57)


<a id="method-capi_30b06352fbb6d978"></a>
## `crypto_secretbox_xsalsa20poly1305_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_keybytes`](../crypto.lm2#L7526):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d1155d5b06310e4"></a>
## `crypto_secretbox_xsalsa20poly1305_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_secretbox_xsalsa20poly1305__7dc7caeacc` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_secretbox_xsalsa20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_secretbox_xsalsa20poly1305_keygen ( unsigned char k [ crypto_secretbox_xsalsa20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_keygen`](../crypto.lm2#L2082):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xsalsa20poly1305.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L50) · [secretbox_xsalsa20poly1305.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L87)


<a id="method-capi_6290ff64d5d84300"></a>
## `crypto_secretbox_xsalsa20poly1305_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_macbytes`](../crypto.lm2#L7531):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_macbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de64e3701bbda3a1"></a>
## `crypto_secretbox_xsalsa20poly1305_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../crypto.lm2#L7536):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ffb4bf0d877aebc"></a>
## `crypto_secretbox_xsalsa20poly1305_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_noncebytes`](../crypto.lm2#L7541):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df53f2eedb95e476"></a>
## `crypto_secretbox_xsalsa20poly1305_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer plaintext с сохранённым начальным zero padding длиной ZEROBYTES. |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входной buffer ciphertext с padding, включая начальные BOXZEROBYTES zero bytes и authentication tag. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Общее число bytes в buffer ciphertext c с padding. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_secretbox_xsalsa20poly1305_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_secretbox_xsalsa20poly1305_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_secretbox_xsalsa20poly1305_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_open`](../crypto.lm2#L2832):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_open(input_m input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xsalsa20poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L42) · [secretbox_xsalsa20poly1305.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L27)


<a id="method-capi_21db877a58a73f53"></a>
## `crypto_secretbox_xsalsa20poly1305_zerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_zerobytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_xsalsa20poly1305_zerobytes`](../crypto.lm2#L7546):**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_zerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dee361a7066b698f"></a>
## `crypto_secretbox_zerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_zerobytes ( void )
```

-- Интерфейс совместимости с NaCl ; Требует заполнения -

**Native result:** `size_t`.

**Форма вызова [`crypto_secretbox_zerobytes`](../crypto.lm2#L7552):**

```lm2
crypto\libsodium\crypto_secretbox_zerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L68) · [crypto_secretbox.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L72)


<a id="method-capi_129ebac4408885bd"></a>
## `crypto_secretstream_xchacha20poly1305_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_abytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_abytes`](../crypto.lm2#L7557):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2626b7d5dec43b92"></a>
## `crypto_secretstream_xchacha20poly1305_headerbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_headerbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_headerbytes`](../crypto.lm2#L7562):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53d0f60891f050ae"></a>
## `crypto_secretstream_xchacha20poly1305_init_pull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_secretstream_xchacha20poly1305_state` | — |
| `header` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_secretstream_xchac_031501c585` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_secretstream_xchac_2a4d704473` | — |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_init_pull ( crypto_secretstream_xchacha20poly1305_state * state , const unsigned char header [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ] , const unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_init_pull`](../crypto.lm2#L5665):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_pull(input_state input_header input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b64db7543d27a40d"></a>
## `crypto_secretstream_xchacha20poly1305_init_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_secretstream_xchacha20poly1305_state` | — |
| `header` | `c.lmx_base_libsodium_unsigned_char_crypto_secretstream_xchacha20poly1_c3f72fc475` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_crypto_secretstream_xchac_2a4d704473` | — |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_init_push ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char header [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ] , const unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_init_push`](../crypto.lm2#L5627):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_push(input_state input_header input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94231f0d2a95bb91"></a>
## `crypto_secretstream_xchacha20poly1305_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_keybytes`](../crypto.lm2#L7567):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7e41a104bdb9b2b"></a>
## `crypto_secretstream_xchacha20poly1305_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_secretstream_xchacha20poly1_751f08d272` | — |

```c
SODIUM_EXPORT void crypto_secretstream_xchacha20poly1305_keygen ( unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_keygen`](../crypto.lm2#L2091):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a015ac5d27bc007"></a>
## `crypto_secretstream_xchacha20poly1305_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_messagebytes_max`](../crypto.lm2#L7572):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_152e09fea7aeacef"></a>
## `crypto_secretstream_xchacha20poly1305_pull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_secretstream_xchacha20poly1305_state` | — |
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `tag_p` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `c` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_pull ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char * m , unsigned long long * mlen_p , unsigned char * tag_p , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_pull`](../crypto.lm2#L5689):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_pull(input_state input_m input_mlen_p input_tag_p input_c input_clen input_ad input_adlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b24ee97ff44b32cc"></a>
## `crypto_secretstream_xchacha20poly1305_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_secretstream_xchacha20poly1305_state` | — |
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `clen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `ad` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `adlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `tag` | `c.lmx_base_libsodium_unsigned_char_6c1fd41977` | — |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_push ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , unsigned char tag ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_push`](../crypto.lm2#L5651):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_push(input_state input_c input_clen_p input_m input_mlen input_ad input_adlen input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca372a9e9888eb6f"></a>
## `crypto_secretstream_xchacha20poly1305_rekey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_secretstream_xchacha20poly1305_state` | — |

```c
SODIUM_EXPORT void crypto_secretstream_xchacha20poly1305_rekey ( crypto_secretstream_xchacha20poly1305_state * state )
```

**Native result:** `void`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_rekey`](../crypto.lm2#L7949):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_rekey(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9803c6142137e14e"></a>
## `crypto_secretstream_xchacha20poly1305_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretstream_xchacha20poly1305_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_statebytes`](../crypto.lm2#L7577):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9df39aa25ba84d7d"></a>
## `crypto_secretstream_xchacha20poly1305_tag_final`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_final ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_final`](../crypto.lm2#L6153):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_final()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_922c8d4c5faac1d5"></a>
## `crypto_secretstream_xchacha20poly1305_tag_message`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_message ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_message`](../crypto.lm2#L6158):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_message()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8c73247af09ee71"></a>
## `crypto_secretstream_xchacha20poly1305_tag_push`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_push ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_push`](../crypto.lm2#L6163):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_push()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac611aa1cc7f12b6"></a>
## `crypto_secretstream_xchacha20poly1305_tag_rekey`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_secretstream_xchacha20poly1305_tag_rekey ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_rekey`](../crypto.lm2#L6168):**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1382e5ff597851f8"></a>
## `crypto_shorthash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_shorthash ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_shorthash`](../crypto.lm2#L3714):**

```lm2
crypto\libsodium\crypto_shorthash(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_shorthash.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_adbf3548fef99c63"></a>
## `crypto_shorthash_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_shorthash_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_shorthash_bytes`](../crypto.lm2#L7582):**

```lm2
crypto\libsodium\crypto_shorthash_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_401e4b237c1345b7"></a>
## `crypto_shorthash_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_shorthash_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_shorthash_keybytes`](../crypto.lm2#L7587):**

```lm2
crypto\libsodium\crypto_shorthash_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94ae35f17f5baa62"></a>
## `crypto_shorthash_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_shorthash_KEYBYTES_54400c6b47` | — |

```c
SODIUM_EXPORT void crypto_shorthash_keygen ( unsigned char k [ crypto_shorthash_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_shorthash_keygen`](../crypto.lm2#L2100):**

```lm2
crypto\libsodium\crypto_shorthash_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_shorthash.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_183f7e2526bf8917"></a>
## `crypto_shorthash_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_shorthash_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_shorthash_primitive`](../crypto.lm2#L6135):**

```lm2
crypto\libsodium\crypto_shorthash_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bb7ee347a69aeee"></a>
## `crypto_shorthash_siphash24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_shorthash_siphash24 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_shorthash_siphash24`](../crypto.lm2#L3722):**

```lm2
crypto\libsodium\crypto_shorthash_siphash24(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_shorthash_siphash24.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22acf1124dc20a15"></a>
## `crypto_shorthash_siphash24_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_shorthash_siphash24_bytes ( void )
```

-- 64-битовый вывод --

**Native result:** `size_t`.

**Форма вызова [`crypto_shorthash_siphash24_bytes`](../crypto.lm2#L7593):**

```lm2
crypto\libsodium\crypto_shorthash_siphash24_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash_siphash24.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L14) · [crypto_shorthash_siphash24.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L18)


<a id="method-capi_ed5a34d677bc745e"></a>
## `crypto_shorthash_siphash24_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_shorthash_siphash24_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_shorthash_siphash24_keybytes`](../crypto.lm2#L7598):**

```lm2
crypto\libsodium\crypto_shorthash_siphash24_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash_siphash24.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b01501328ec63eb3"></a>
## `crypto_shorthash_siphashx24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_shorthash_siphashx24 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_shorthash_siphashx24`](../crypto.lm2#L3730):**

```lm2
crypto\libsodium\crypto_shorthash_siphashx24(input_out input_in input_inlen input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_shorthash_siphash24.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61db3ef0fcc848b9"></a>
## `crypto_shorthash_siphashx24_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_shorthash_siphashx24_bytes ( void )
```

-- 128-битовый вывод --

**Native result:** `size_t`.

**Форма вызова [`crypto_shorthash_siphashx24_bytes`](../crypto.lm2#L7604):**

```lm2
crypto\libsodium\crypto_shorthash_siphashx24_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash_siphash24.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L30) · [crypto_shorthash_siphash24.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L34)


<a id="method-capi_ab59f782e415a476"></a>
## `crypto_shorthash_siphashx24_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_shorthash_siphashx24_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_shorthash_siphashx24_keybytes`](../crypto.lm2#L7609):**

```lm2
crypto\libsodium\crypto_shorthash_siphashx24_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash_siphash24.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf6466e23bdff68b"></a>
## `crypto_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sm` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `smlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign`](../crypto.lm2#L3970):**

```lm2
crypto\libsodium\crypto_sign(input_sm input_smlen_p input_m input_mlen input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a501c1cdc87c9eb"></a>
## `crypto_sign_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_bytes`](../crypto.lm2#L7614):**

```lm2
crypto\libsodium\crypto_sign_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62635e0dd688d303"></a>
## `crypto_sign_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sig` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `siglen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_detached ( unsigned char * sig , unsigned long long * siglen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_detached`](../crypto.lm2#L3944):**

```lm2
crypto\libsodium\crypto_sign_detached(input_sig input_siglen_p input_m input_mlen input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_afb45f8c4158ed9d"></a>
## `crypto_sign_ed25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sm` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `smlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519 ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519`](../crypto.lm2#L3979):**

```lm2
crypto\libsodium\crypto_sign_ed25519(input_sm input_smlen_p input_m input_mlen input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_794507d2d698b7fa"></a>
## `crypto_sign_ed25519_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_ed25519_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_ed25519_bytes`](../crypto.lm2#L7619):**

```lm2
crypto\libsodium\crypto_sign_ed25519_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4242ee3164ed2ec"></a>
## `crypto_sign_ed25519_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sig` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `siglen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_detached ( unsigned char * sig , unsigned long long * siglen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_detached`](../crypto.lm2#L3953):**

```lm2
crypto\libsodium\crypto_sign_ed25519_detached(input_sig input_siglen_p input_m input_mlen input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_453ab15a2dc30db0"></a>
## `crypto_sign_ed25519_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_keypair`](../crypto.lm2#L1849):**

```lm2
crypto\libsodium\crypto_sign_ed25519_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b60dd59bd05c47fc"></a>
## `crypto_sign_ed25519_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_ed25519_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_ed25519_messagebytes_max`](../crypto.lm2#L7624):**

```lm2
crypto\libsodium\crypto_sign_ed25519_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98819c66a57a5d7d"></a>
## `crypto_sign_ed25519_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `sm` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `smlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_open`](../crypto.lm2#L3909):**

```lm2
crypto\libsodium\crypto_sign_ed25519_open(input_m input_mlen_p input_sm input_smlen input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67897461798d4aa7"></a>
## `crypto_sign_ed25519_pk_to_curve25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curve25519_pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `ed25519_pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_pk_to_curve25519 ( unsigned char * curve25519_pk , const unsigned char * ed25519_pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_pk_to_curve25519`](../crypto.lm2#L3477):**

```lm2
crypto\libsodium\crypto_sign_ed25519_pk_to_curve25519(input_curve25519_pk input_ed25519_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f65d935006711180"></a>
## `crypto_sign_ed25519_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_ed25519_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_ed25519_publickeybytes`](../crypto.lm2#L7629):**

```lm2
crypto\libsodium\crypto_sign_ed25519_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff03864e6c86360f"></a>
## `crypto_sign_ed25519_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_ed25519_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_ed25519_secretkeybytes`](../crypto.lm2#L7634):**

```lm2
crypto\libsodium\crypto_sign_ed25519_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a66c83e5362cc0e"></a>
## `crypto_sign_ed25519_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_seed_keypair`](../crypto.lm2#L4443):**

```lm2
crypto\libsodium\crypto_sign_ed25519_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2a5d48b54ba8861"></a>
## `crypto_sign_ed25519_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_ed25519_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_ed25519_seedbytes`](../crypto.lm2#L7639):**

```lm2
crypto\libsodium\crypto_sign_ed25519_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56d8d936ef8e13f7"></a>
## `crypto_sign_ed25519_sk_to_curve25519`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `curve25519_sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `ed25519_sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_sk_to_curve25519 ( unsigned char * curve25519_sk , const unsigned char * ed25519_sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_sk_to_curve25519`](../crypto.lm2#L3488):**

```lm2
crypto\libsodium\crypto_sign_ed25519_sk_to_curve25519(input_curve25519_sk input_ed25519_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0425c29ebd86f96"></a>
## `crypto_sign_ed25519_sk_to_pk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_sk_to_pk ( unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_sk_to_pk`](../crypto.lm2#L3527):**

```lm2
crypto\libsodium\crypto_sign_ed25519_sk_to_pk(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18ded24660b15fb5"></a>
## `crypto_sign_ed25519_sk_to_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_sk_to_seed ( unsigned char * seed , const unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_sk_to_seed`](../crypto.lm2#L3627):**

```lm2
crypto\libsodium\crypto_sign_ed25519_sk_to_seed(input_seed input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0787149371a62cf"></a>
## `crypto_sign_ed25519_verify_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sig` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519_verify_detached ( const unsigned char * sig , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519_verify_detached`](../crypto.lm2#L2506):**

```lm2
crypto\libsodium\crypto_sign_ed25519_verify_detached(input_sig input_m input_mlen input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e28b01c0acb6ee09"></a>
## `crypto_sign_ed25519ph_final_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_ed25519ph_state` | — |
| `sig` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `siglen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_final_create ( crypto_sign_ed25519ph_state * state , unsigned char * sig , unsigned long long * siglen_p , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 2 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519ph_final_create`](../crypto.lm2#L5733):**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_final_create(input_state input_sig input_siglen_p input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30034df8d6261474"></a>
## `crypto_sign_ed25519ph_final_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_ed25519ph_state` | — |
| `sig` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_final_verify ( crypto_sign_ed25519ph_state * state , const unsigned char * sig , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519ph_final_verify`](../crypto.lm2#L5717):**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_final_verify(input_state input_sig input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a7161a5250e1262"></a>
## `crypto_sign_ed25519ph_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_ed25519ph_state` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_init ( crypto_sign_ed25519ph_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519ph_init`](../crypto.lm2#L7959):**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55c5e740b23b148d"></a>
## `crypto_sign_ed25519ph_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_ed25519ph_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_ed25519ph_statebytes`](../crypto.lm2#L7644):**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbde8dc087dfe443"></a>
## `crypto_sign_ed25519ph_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_ed25519ph_state` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_update ( crypto_sign_ed25519ph_state * state , const unsigned char * m , unsigned long long mlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_ed25519ph_update`](../crypto.lm2#L5703):**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_update(input_state input_m input_mlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd9152bd04129abf"></a>
## `crypto_sign_edwards25519sha512batch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sm` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `smlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_edwards25519sha512batch ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_edwards25519sha512batch`](../crypto.lm2#L3988):**

```lm2
crypto\libsodium\crypto_sign_edwards25519sha512batch(input_sm input_smlen_p input_m input_mlen input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_edwards25519sha512batch.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_809d4cb687597562"></a>
## `crypto_sign_edwards25519sha512batch_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT int crypto_sign_edwards25519sha512batch_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова [`crypto_sign_edwards25519sha512batch_keypair`](../crypto.lm2#L1856):**

```lm2
crypto\libsodium\crypto_sign_edwards25519sha512batch_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [obsolete.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_sign/ed25519/ref10/obsolete.c#L13) · [crypto_sign_edwards25519sha512batch.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L47)


<a id="method-capi_067601e59ab7bcf8"></a>
## `crypto_sign_edwards25519sha512batch_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `sm` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `smlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_edwards25519sha512batch_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_edwards25519sha512batch_open`](../crypto.lm2#L3918):**

```lm2
crypto\libsodium\crypto_sign_edwards25519sha512batch_open(input_m input_mlen_p input_sm input_smlen input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_edwards25519sha512batch.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c811036db2bdf5d0"></a>
## `crypto_sign_final_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_state` | — |
| `sig` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `siglen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `sk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_final_create ( crypto_sign_state * state , unsigned char * sig , unsigned long long * siglen_p , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 2 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_final_create`](../crypto.lm2#L5777):**

```lm2
crypto\libsodium\crypto_sign_final_create(input_state input_sig input_siglen_p input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acab75be5cc25759"></a>
## `crypto_sign_final_verify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_state` | — |
| `sig` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_final_verify ( crypto_sign_state * state , const unsigned char * sig , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_final_verify`](../crypto.lm2#L5761):**

```lm2
crypto\libsodium\crypto_sign_final_verify(input_state input_sig input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d47244f4a9a9459c"></a>
## `crypto_sign_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_state` | — |

```c
SODIUM_EXPORT int crypto_sign_init ( crypto_sign_state * state )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_init`](../crypto.lm2#L7969):**

```lm2
crypto\libsodium\crypto_sign_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec4aa024b096adb7"></a>
## `crypto_sign_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |

```c
SODIUM_EXPORT int crypto_sign_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_keypair`](../crypto.lm2#L1862):**

```lm2
crypto\libsodium\crypto_sign_keypair(input_pk input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_353e847bfb09d589"></a>
## `crypto_sign_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_messagebytes_max`](../crypto.lm2#L7649):**

```lm2
crypto\libsodium\crypto_sign_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f2eec9bf3d88508"></a>
## `crypto_sign_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `mlen_p` | `c.lmx_base_libsodium_unsigned_long_long_885cf7e976` | — |
| `sm` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `smlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_open`](../crypto.lm2#L3927):**

```lm2
crypto\libsodium\crypto_sign_open(input_m input_mlen_p input_sm input_smlen input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75239c7e6dfd8d2b"></a>
## `crypto_sign_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_sign_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_sign_primitive`](../crypto.lm2#L6140):**

```lm2
crypto\libsodium\crypto_sign_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9d638df1f19722b"></a>
## `crypto_sign_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_publickeybytes`](../crypto.lm2#L7654):**

```lm2
crypto\libsodium\crypto_sign_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93cae8478e61b619"></a>
## `crypto_sign_secretkeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_secretkeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_secretkeybytes`](../crypto.lm2#L7659):**

```lm2
crypto\libsodium\crypto_sign_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e08f7d33e339091"></a>
## `crypto_sign_seed_keypair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `sk` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_seed_keypair`](../crypto.lm2#L4450):**

```lm2
crypto\libsodium\crypto_sign_seed_keypair(input_pk input_sk input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e0dbffbcb135965"></a>
## `crypto_sign_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_seedbytes`](../crypto.lm2#L7664):**

```lm2
crypto\libsodium\crypto_sign_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_534ff95bdb5404a6"></a>
## `crypto_sign_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_sign_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_sign_statebytes`](../crypto.lm2#L7669):**

```lm2
crypto\libsodium\crypto_sign_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0baf56c99e9c5675"></a>
## `crypto_sign_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_sign_state` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_sign_update ( crypto_sign_state * state , const unsigned char * m , unsigned long long mlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_update`](../crypto.lm2#L5747):**

```lm2
crypto\libsodium\crypto_sign_update(input_state input_m input_mlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_070adc1cf1742d75"></a>
## `crypto_sign_verify_detached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sig` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |
| `pk` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_sign_verify_detached ( const unsigned char * sig , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_sign_verify_detached`](../crypto.lm2#L2514):**

```lm2
crypto\libsodium\crypto_sign_verify_detached(input_sig input_m input_mlen input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e96bfbf04d6e3d84"></a>
## `crypto_stream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream`](../crypto.lm2#L2916):**

```lm2
crypto\libsodium\crypto_stream(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L41) · [crypto_stream.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/crypto_stream.c#L30)


<a id="method-capi_bc64b56d7f4d306c"></a>
## `crypto_stream_chacha20`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_chacha20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_chacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_chacha20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

ChaCha20 с одноразовым номером 64 и счетчиком 64, как это было изначально задумано.

**Native result:** `int`.

**Форма вызова [`crypto_stream_chacha20`](../crypto.lm2#L2925):**

```lm2
crypto\libsodium\crypto_stream_chacha20(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L35) · [crypto_stream_chacha20.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L38) · [stream_chacha20.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L60)


<a id="method-capi_d7242f529a0e2c55"></a>
## `crypto_stream_chacha20_ietf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_chacha20_ietf_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_chacha20_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_ietf ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_chacha20_ietf`](../crypto.lm2#L2933):**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L75) · [stream_chacha20.c:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L126)


<a id="method-capi_04fb3d65982a0ea6"></a>
## `crypto_stream_chacha20_ietf_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_keybytes ( void )
```

ChaCha20 с одноразовым номером 96 и счетчиком 32 (IETF)

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_chacha20_ietf_keybytes`](../crypto.lm2#L7675):**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L59) · [crypto_stream_chacha20.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L63)


<a id="method-capi_f2bc6d32c93487a0"></a>
## `crypto_stream_chacha20_ietf_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_chacha20_ietf_KEYBYT_3dc7ee46c2` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_chacha20_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_chacha20_ietf_keygen ( unsigned char k [ crypto_stream_chacha20_ietf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_chacha20_ietf_keygen`](../crypto.lm2#L2127):**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L93) · [stream_chacha20.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L159)


<a id="method-capi_c9e237a2e9300137"></a>
## `crypto_stream_chacha20_ietf_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_chacha20_ietf_messagebytes_max`](../crypto.lm2#L7680):**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_012e45976910afea"></a>
## `crypto_stream_chacha20_ietf_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_chacha20_ietf_noncebytes`](../crypto.lm2#L7685):**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f2c83ecd18380a7"></a>
## `crypto_stream_chacha20_ietf_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_chacha20_ietf_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_chacha20_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_ietf_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_chacha20_ietf_xor`](../crypto.lm2#L2689):**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L80) · [stream_chacha20.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L149)


<a id="method-capi_6855d3d0f9239fd2"></a>
## `crypto_stream_chacha20_ietf_xor_ic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_chacha20_ietf_NONCEBYTES bytes. |
| `ic` | `c.uint32_t` | [in] Начальное значение stream block counter; это index блока, а не byte offset. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_chacha20_ietf_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_ietf_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint32_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_chacha20_ietf_xor_ic`](../crypto.lm2#L3449):**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L86) · [stream_chacha20.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L136)


<a id="method-capi_bdc39adb65838817"></a>
## `crypto_stream_chacha20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_chacha20_keybytes`](../crypto.lm2#L7690):**

```lm2
crypto\libsodium\crypto_stream_chacha20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c603cdfcc8b93a8"></a>
## `crypto_stream_chacha20_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_chacha20_KEYBYTES_6368347d73` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_chacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_chacha20_keygen ( unsigned char k [ crypto_stream_chacha20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_chacha20_keygen`](../crypto.lm2#L2118):**

```lm2
crypto\libsodium\crypto_stream_chacha20_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L56) · [stream_chacha20.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L165)


<a id="method-capi_2f98c8ae0ce2057c"></a>
## `crypto_stream_chacha20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_chacha20_messagebytes_max`](../crypto.lm2#L7695):**

```lm2
crypto\libsodium\crypto_stream_chacha20_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e56f4f2b10b0379"></a>
## `crypto_stream_chacha20_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_chacha20_noncebytes`](../crypto.lm2#L7700):**

```lm2
crypto\libsodium\crypto_stream_chacha20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a6dce278186bbe7"></a>
## `crypto_stream_chacha20_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_chacha20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_chacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_chacha20_xor`](../crypto.lm2#L2698):**

```lm2
crypto\libsodium\crypto_stream_chacha20_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L43) · [stream_chacha20.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L82)


<a id="method-capi_08cd364944ae1414"></a>
## `crypto_stream_chacha20_xor_ic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_chacha20_NONCEBYTES bytes. |
| `ic` | `c.uint64_t` | [in] Начальное значение stream block counter; это index блока, а не byte offset. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_chacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_chacha20_xor_ic`](../crypto.lm2#L3861):**

```lm2
crypto\libsodium\crypto_stream_chacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L49) · [stream_chacha20.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/chacha20/stream_chacha20.c#L70)


<a id="method-capi_f293857cdcc5cce1"></a>
## `crypto_stream_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_keybytes`](../crypto.lm2#L7705):**

```lm2
crypto\libsodium\crypto_stream_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56570987913717a4"></a>
## `crypto_stream_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_KEYBYTES_54d574dfd0` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_keygen ( unsigned char k [ crypto_stream_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_keygen`](../crypto.lm2#L2109):**

```lm2
crypto\libsodium\crypto_stream_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L52) · [crypto_stream.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/crypto_stream.c#L45)


<a id="method-capi_d05b46461c71c201"></a>
## `crypto_stream_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_messagebytes_max`](../crypto.lm2#L7710):**

```lm2
crypto\libsodium\crypto_stream_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03fe4c3df302fa53"></a>
## `crypto_stream_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_noncebytes`](../crypto.lm2#L7715):**

```lm2
crypto\libsodium\crypto_stream_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_758f32917bb28931"></a>
## `crypto_stream_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_stream_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова [`crypto_stream_primitive`](../crypto.lm2#L6145):**

```lm2
crypto\libsodium\crypto_stream_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c2e3e83075b992a"></a>
## `crypto_stream_salsa20`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_salsa20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_salsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_salsa20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_salsa20`](../crypto.lm2#L2941):**

```lm2
crypto\libsodium\crypto_stream_salsa20(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L36) · [stream_salsa20.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa20/stream_salsa20.c#L53)


<a id="method-capi_72b7f4ea5564347c"></a>
## `crypto_stream_salsa2012`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_salsa2012_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_salsa2012_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_salsa2012 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

версия 20140420 DJ Bernstein Общественное достояние.

**Native result:** `int`.

**Форма вызова [`crypto_stream_salsa2012`](../crypto.lm2#L2950):**

```lm2
crypto\libsodium\crypto_stream_salsa2012(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stream_salsa2012_ref.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa2012/ref/stream_salsa2012_ref.c#L1) · [crypto_stream_salsa2012.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L35) · [stream_salsa2012_ref.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa2012/ref/stream_salsa2012_ref.c#L14)


<a id="method-capi_e9ce3af841caef74"></a>
## `crypto_stream_salsa2012_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa2012_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa2012_keybytes`](../crypto.lm2#L7720):**

```lm2
crypto\libsodium\crypto_stream_salsa2012_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa2012.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b261ded5f138e606"></a>
## `crypto_stream_salsa2012_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_salsa2012_KEYBYTES_9a45ec4eac` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_salsa2012_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_salsa2012_keygen ( unsigned char k [ crypto_stream_salsa2012_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_salsa2012_keygen`](../crypto.lm2#L2136):**

```lm2
crypto\libsodium\crypto_stream_salsa2012_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa2012.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L46) · [stream_salsa2012.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa2012/stream_salsa2012.c#L22)


<a id="method-capi_8e12a0172e22f536"></a>
## `crypto_stream_salsa2012_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa2012_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa2012_messagebytes_max`](../crypto.lm2#L7725):**

```lm2
crypto\libsodium\crypto_stream_salsa2012_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa2012.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eecabb60d1829637"></a>
## `crypto_stream_salsa2012_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa2012_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa2012_noncebytes`](../crypto.lm2#L7730):**

```lm2
crypto\libsodium\crypto_stream_salsa2012_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa2012.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b157686558d233bc"></a>
## `crypto_stream_salsa2012_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_salsa2012_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_salsa2012_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_salsa2012_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_salsa2012_xor`](../crypto.lm2#L2707):**

```lm2
crypto\libsodium\crypto_stream_salsa2012_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa2012.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L40) · [stream_salsa2012_ref.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa2012/ref/stream_salsa2012_ref.c#L59)


<a id="method-capi_7906d9610e000348"></a>
## `crypto_stream_salsa208`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_salsa208_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_salsa208_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_salsa208 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова [`crypto_stream_salsa208`](../crypto.lm2#L2959):**

```lm2
crypto\libsodium\crypto_stream_salsa208(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stream_salsa208_ref.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/ref/stream_salsa208_ref.c#L13) · [crypto_stream_salsa208.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L38) · [stream_salsa208_ref.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/ref/stream_salsa208_ref.c#L16)


<a id="method-capi_47edd2f31d67d4c3"></a>
## `crypto_stream_salsa208_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa208_keybytes ( void ) __attribute__ ( ( deprecated ) )
```

LCOV_EXCL_START

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa208_keybytes`](../crypto.lm2#L7736):**

```lm2
crypto\libsodium\crypto_stream_salsa208_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stream_salsa208.c:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/stream_salsa208.c#L4) · [crypto_stream_salsa208.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L24)


<a id="method-capi_4df8cba490295d0d"></a>
## `crypto_stream_salsa208_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_salsa208_KEYBYTES_95d3e3dc57` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_salsa208_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_salsa208_keygen ( unsigned char k [ crypto_stream_salsa208_KEYBYTES ] ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_salsa208_keygen`](../crypto.lm2#L2145):**

```lm2
crypto\libsodium\crypto_stream_salsa208_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa208.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L49) · [stream_salsa208.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/stream_salsa208.c#L24)


<a id="method-capi_a155bdcc4d6a7146"></a>
## `crypto_stream_salsa208_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa208_messagebytes_max ( void ) __attribute__ ( ( deprecated ) )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa208_messagebytes_max`](../crypto.lm2#L7741):**

```lm2
crypto\libsodium\crypto_stream_salsa208_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa208.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92d2beb187843869"></a>
## `crypto_stream_salsa208_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa208_noncebytes ( void ) __attribute__ ( ( deprecated ) )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa208_noncebytes`](../crypto.lm2#L7746):**

```lm2
crypto\libsodium\crypto_stream_salsa208_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa208.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99a03131d0fc3b0d"></a>
## `crypto_stream_salsa208_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_salsa208_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_salsa208_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_salsa208_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_salsa208_xor`](../crypto.lm2#L2716):**

```lm2
crypto\libsodium\crypto_stream_salsa208_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa208.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L43) · [stream_salsa208_ref.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/ref/stream_salsa208_ref.c#L61)


<a id="method-capi_61814b008aef9b96"></a>
## `crypto_stream_salsa20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa20_keybytes`](../crypto.lm2#L7751):**

```lm2
crypto\libsodium\crypto_stream_salsa20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb35c69ad7695ce3"></a>
## `crypto_stream_salsa20_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_salsa20_KEYBYTES_fe2f507d90` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_salsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_salsa20_keygen ( unsigned char k [ crypto_stream_salsa20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_salsa20_keygen`](../crypto.lm2#L2154):**

```lm2
crypto\libsodium\crypto_stream_salsa20_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L54) · [stream_salsa20.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa20/stream_salsa20.c#L76)


<a id="method-capi_98d478dfe647e7f0"></a>
## `crypto_stream_salsa20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa20_messagebytes_max`](../crypto.lm2#L7756):**

```lm2
crypto\libsodium\crypto_stream_salsa20_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bc12eb32e1860a7"></a>
## `crypto_stream_salsa20_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa20_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_salsa20_noncebytes`](../crypto.lm2#L7761):**

```lm2
crypto\libsodium\crypto_stream_salsa20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a258c60c035ea761"></a>
## `crypto_stream_salsa20_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_salsa20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_salsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_salsa20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_salsa20_xor`](../crypto.lm2#L2725):**

```lm2
crypto\libsodium\crypto_stream_salsa20_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L41) · [stream_salsa20.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa20/stream_salsa20.c#L69)


<a id="method-capi_aaf1bc3caad986ce"></a>
## `crypto_stream_salsa20_xor_ic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_salsa20_NONCEBYTES bytes. |
| `ic` | `c.uint64_t` | [in] Начальное значение stream block counter; это index блока, а не byte offset. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_salsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_salsa20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_salsa20_xor_ic`](../crypto.lm2#L3871):**

```lm2
crypto\libsodium\crypto_stream_salsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L47) · [stream_salsa20.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa20/stream_salsa20.c#L60)


<a id="method-capi_8ebc10ecdff6a2d8"></a>
## `crypto_stream_xchacha20`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_xchacha20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_xchacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_xchacha20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_xchacha20`](../crypto.lm2#L2967):**

```lm2
crypto\libsodium\crypto_stream_xchacha20(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L36) · [stream_xchacha20.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xchacha20/stream_xchacha20.c#L29)


<a id="method-capi_f7b7e64153d553da"></a>
## `crypto_stream_xchacha20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xchacha20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_xchacha20_keybytes`](../crypto.lm2#L7766):**

```lm2
crypto\libsodium\crypto_stream_xchacha20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xchacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ceb4864399c58710"></a>
## `crypto_stream_xchacha20_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_xchacha20_KEYBYTES_8a36c20cce` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_xchacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_xchacha20_keygen ( unsigned char k [ crypto_stream_xchacha20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_xchacha20_keygen`](../crypto.lm2#L2163):**

```lm2
crypto\libsodium\crypto_stream_xchacha20_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L54) · [stream_xchacha20.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xchacha20/stream_xchacha20.c#L64)


<a id="method-capi_aea88c8a30be51ca"></a>
## `crypto_stream_xchacha20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xchacha20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_xchacha20_messagebytes_max`](../crypto.lm2#L7771):**

```lm2
crypto\libsodium\crypto_stream_xchacha20_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xchacha20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b679bdc788a652f"></a>
## `crypto_stream_xchacha20_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xchacha20_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_xchacha20_noncebytes`](../crypto.lm2#L7776):**

```lm2
crypto\libsodium\crypto_stream_xchacha20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xchacha20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_819352fda1fcf165"></a>
## `crypto_stream_xchacha20_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_xchacha20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_xchacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_xchacha20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_xchacha20_xor`](../crypto.lm2#L2734):**

```lm2
crypto\libsodium\crypto_stream_xchacha20_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L41) · [stream_xchacha20.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xchacha20/stream_xchacha20.c#L57)


<a id="method-capi_20679c5c83c220a6"></a>
## `crypto_stream_xchacha20_xor_ic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_xchacha20_NONCEBYTES bytes. |
| `ic` | `c.uint64_t` | [in] Начальное значение stream block counter; это index блока, а не byte offset. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_xchacha20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_xchacha20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_xchacha20_xor_ic`](../crypto.lm2#L3881):**

```lm2
crypto\libsodium\crypto_stream_xchacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L47) · [stream_xchacha20.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xchacha20/stream_xchacha20.c#L45)


<a id="method-capi_a6d2bf04cf9b6cf2"></a>
## `crypto_stream_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_xor`](../crypto.lm2#L2743):**

```lm2
crypto\libsodium\crypto_stream_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L46) · [crypto_stream.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/crypto_stream.c#L38)


<a id="method-capi_f66d96d5d562ffe9"></a>
## `crypto_stream_xsalsa20`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для сгенерированного keystream. |
| `clen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes keystream, создаваемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_xsalsa20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_xsalsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_xsalsa20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_xsalsa20`](../crypto.lm2#L2975):**

```lm2
crypto\libsodium\crypto_stream_xsalsa20(input_c input_clen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L36) · [stream_xsalsa20.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xsalsa20/stream_xsalsa20.c#L8)


<a id="method-capi_e7e30a3b856fe0ed"></a>
## `crypto_stream_xsalsa20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xsalsa20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_xsalsa20_keybytes`](../crypto.lm2#L7781):**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xsalsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_847fef1b6787e704"></a>
## `crypto_stream_xsalsa20_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `c.lmx_base_libsodium_unsigned_char_crypto_stream_xsalsa20_KEYBYTES_f087699e48` | [out] Output buffer для случайно сгенерированного secret key. Требуется crypto_stream_xsalsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT void crypto_stream_xsalsa20_keygen ( unsigned char k [ crypto_stream_xsalsa20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`crypto_stream_xsalsa20_keygen`](../crypto.lm2#L2172):**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_keygen(input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L54) · [stream_xsalsa20.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xsalsa20/stream_xsalsa20.c#L62)


<a id="method-capi_e2c8a55e1e4e2557"></a>
## `crypto_stream_xsalsa20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xsalsa20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_xsalsa20_messagebytes_max`](../crypto.lm2#L7786):**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xsalsa20.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9a5557eb144c791"></a>
## `crypto_stream_xsalsa20_noncebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xsalsa20_noncebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_stream_xsalsa20_noncebytes`](../crypto.lm2#L7791):**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xsalsa20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a347cd530edef59"></a>
## `crypto_stream_xsalsa20_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_xsalsa20_NONCEBYTES bytes. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_xsalsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_xsalsa20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_xsalsa20_xor`](../crypto.lm2#L2752):**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_xor(input_c input_m input_mlen input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L41) · [stream_xsalsa20.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xsalsa20/stream_xsalsa20.c#L37)


<a id="method-capi_0dbc69dc8e510604"></a>
## `crypto_stream_xsalsa20_xor_ic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | [out] Output buffer для результата XOR входных bytes и keystream. |
| `m` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Входные bytes plaintext или ciphertext для XOR с keystream. |
| `mlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | [in] Число bytes, обрабатываемых из m и записываемых в c. |
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Nonce для этой операции. Требуется crypto_stream_xsalsa20_NONCEBYTES bytes. |
| `ic` | `c.uint64_t` | [in] Начальное значение stream block counter; это index блока, а не byte offset. |
| `k` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | [in] Secret key для этой операции. Требуется crypto_stream_xsalsa20_KEYBYTES bytes. |

```c
SODIUM_EXPORT int crypto_stream_xsalsa20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_stream_xsalsa20_xor_ic`](../crypto.lm2#L3891):**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L47) · [stream_xsalsa20.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/xsalsa20/stream_xsalsa20.c#L22)


<a id="method-capi_b6c75ca8553a4d67"></a>
## `crypto_verify_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_verify_16 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_verify_16`](../crypto.lm2#L1787):**

```lm2
crypto\libsodium\crypto_verify_16(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_verify_16.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_16.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea70b7ae1d6ad8db"></a>
## `crypto_verify_16_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_verify_16_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_verify_16_bytes`](../crypto.lm2#L7796):**

```lm2
crypto\libsodium\crypto_verify_16_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_verify_16.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_16.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38bdeb86fed346cb"></a>
## `crypto_verify_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_verify_32 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_verify_32`](../crypto.lm2#L1793):**

```lm2
crypto\libsodium\crypto_verify_32(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_verify_32.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_32.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4888334451b8e5b"></a>
## `crypto_verify_32_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_verify_32_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_verify_32_bytes`](../crypto.lm2#L7801):**

```lm2
crypto\libsodium\crypto_verify_32_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_verify_32.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_32.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d563051360da473e"></a>
## `crypto_verify_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `y` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |

```c
SODIUM_EXPORT int crypto_verify_64 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_verify_64`](../crypto.lm2#L1799):**

```lm2
crypto\libsodium\crypto_verify_64(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_verify_64.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_64.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86e069041f382bba"></a>
## `crypto_verify_64_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_verify_64_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_verify_64_bytes`](../crypto.lm2#L7806):**

```lm2
crypto\libsodium\crypto_verify_64_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_verify_64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_64.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93a836c5988702f1"></a>
## `crypto_xof_shake128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_shake128 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake128`](../crypto.lm2#L4538):**

```lm2
crypto\libsodium\crypto_xof_shake128(input_out input_outlen input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e644f993f2530e0d"></a>
## `crypto_xof_shake128_blockbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_shake128_blockbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_shake128_blockbytes`](../crypto.lm2#L7811):**

```lm2
crypto\libsodium\crypto_xof_shake128_blockbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake128.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79ea91219824f03f"></a>
## `crypto_xof_shake128_domain_standard`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_xof_shake128_domain_standard ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_xof_shake128_domain_standard`](../crypto.lm2#L6173):**

```lm2
crypto\libsodium\crypto_xof_shake128_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake128.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa465ecf37413e94"></a>
## `crypto_xof_shake128_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake128_state` | — |

```c
SODIUM_EXPORT int crypto_xof_shake128_init ( crypto_xof_shake128_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake128_init`](../crypto.lm2#L7979):**

```lm2
crypto\libsodium\crypto_xof_shake128_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57982193ec5716dd"></a>
## `crypto_xof_shake128_init_with_domain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake128_state` | — |
| `domain` | `c.lmx_base_libsodium_unsigned_char_6c1fd41977` | — |

```c
SODIUM_EXPORT int crypto_xof_shake128_init_with_domain ( crypto_xof_shake128_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake128_init_with_domain`](../crypto.lm2#L5817):**

```lm2
crypto\libsodium\crypto_xof_shake128_init_with_domain(input_state input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ff996e491230b8c"></a>
## `crypto_xof_shake128_squeeze`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake128_state` | — |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_xof_shake128_squeeze ( crypto_xof_shake128_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake128_squeeze`](../crypto.lm2#L5805):**

```lm2
crypto\libsodium\crypto_xof_shake128_squeeze(input_state input_out input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56c9e7bf4e8f431d"></a>
## `crypto_xof_shake128_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_shake128_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_shake128_statebytes`](../crypto.lm2#L7816):**

```lm2
crypto\libsodium\crypto_xof_shake128_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b66edf1330c0f2f"></a>
## `crypto_xof_shake128_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake128_state` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_shake128_update ( crypto_xof_shake128_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake128_update`](../crypto.lm2#L5791):**

```lm2
crypto\libsodium\crypto_xof_shake128_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3783f8d2f82e4bd6"></a>
## `crypto_xof_shake256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_shake256 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Одноразовый API

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake256`](../crypto.lm2#L4547):**

```lm2
crypto\libsodium\crypto_xof_shake256(input_out input_outlen input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L27) · [crypto_xof_shake256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L29)


<a id="method-capi_2e97c50700611d79"></a>
## `crypto_xof_shake256_blockbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_shake256_blockbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_shake256_blockbytes`](../crypto.lm2#L7821):**

```lm2
crypto\libsodium\crypto_xof_shake256_blockbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake256.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a259f870aec4a94"></a>
## `crypto_xof_shake256_domain_standard`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_xof_shake256_domain_standard ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_xof_shake256_domain_standard`](../crypto.lm2#L6178):**

```lm2
crypto\libsodium\crypto_xof_shake256_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8264828249d86d9f"></a>
## `crypto_xof_shake256_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake256_state` | — |

```c
SODIUM_EXPORT int crypto_xof_shake256_init ( crypto_xof_shake256_state * state ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API со стандартным доменом

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake256_init`](../crypto.lm2#L7990):**

```lm2
crypto\libsodium\crypto_xof_shake256_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L32) · [crypto_xof_shake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L34)


<a id="method-capi_a5d959876c1caa51"></a>
## `crypto_xof_shake256_init_with_domain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake256_state` | — |
| `domain` | `c.lmx_base_libsodium_unsigned_char_6c1fd41977` | — |

```c
SODIUM_EXPORT int crypto_xof_shake256_init_with_domain ( crypto_xof_shake256_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API с личным доменом

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake256_init_with_domain`](../crypto.lm2#L5858):**

```lm2
crypto\libsodium\crypto_xof_shake256_init_with_domain(input_state input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L36) · [crypto_xof_shake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L38)


<a id="method-capi_30de41b83d1de438"></a>
## `crypto_xof_shake256_squeeze`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake256_state` | — |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_xof_shake256_squeeze ( crypto_xof_shake256_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake256_squeeze`](../crypto.lm2#L5845):**

```lm2
crypto\libsodium\crypto_xof_shake256_squeeze(input_state input_out input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ecc471b820c0130"></a>
## `crypto_xof_shake256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_shake256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_shake256_statebytes`](../crypto.lm2#L7826):**

```lm2
crypto\libsodium\crypto_xof_shake256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21a66c96a811a4b6"></a>
## `crypto_xof_shake256_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_shake256_state` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_shake256_update ( crypto_xof_shake256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_shake256_update`](../crypto.lm2#L5831):**

```lm2
crypto\libsodium\crypto_xof_shake256_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e908d5477c3661cf"></a>
## `crypto_xof_turboshake128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake128 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Одноразовый API

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake128`](../crypto.lm2#L4556):**

```lm2
crypto\libsodium\crypto_xof_turboshake128(input_out input_outlen input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L27) · [crypto_xof_turboshake128.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L29)


<a id="method-capi_f41998f4f8ab1c89"></a>
## `crypto_xof_turboshake128_blockbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_turboshake128_blockbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_turboshake128_blockbytes`](../crypto.lm2#L7831):**

```lm2
crypto\libsodium\crypto_xof_turboshake128_blockbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake128.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f3184d46e464c7f"></a>
## `crypto_xof_turboshake128_domain_standard`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_xof_turboshake128_domain_standard ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_xof_turboshake128_domain_standard`](../crypto.lm2#L6183):**

```lm2
crypto\libsodium\crypto_xof_turboshake128_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_326fdb0e88f76312"></a>
## `crypto_xof_turboshake128_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake128_state` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_init ( crypto_xof_turboshake128_state * state ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API со стандартным доменом

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake128_init`](../crypto.lm2#L8001):**

```lm2
crypto\libsodium\crypto_xof_turboshake128_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L32) · [crypto_xof_turboshake128.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L34)


<a id="method-capi_8d21f64eb02fb234"></a>
## `crypto_xof_turboshake128_init_with_domain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake128_state` | — |
| `domain` | `c.lmx_base_libsodium_unsigned_char_6c1fd41977` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_init_with_domain ( crypto_xof_turboshake128_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API с личным доменом

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake128_init_with_domain`](../crypto.lm2#L5899):**

```lm2
crypto\libsodium\crypto_xof_turboshake128_init_with_domain(input_state input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L36) · [crypto_xof_turboshake128.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L38)


<a id="method-capi_d273fac014618487"></a>
## `crypto_xof_turboshake128_squeeze`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake128_state` | — |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_squeeze ( crypto_xof_turboshake128_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake128_squeeze`](../crypto.lm2#L5886):**

```lm2
crypto\libsodium\crypto_xof_turboshake128_squeeze(input_state input_out input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a60dc5e9a26c7a50"></a>
## `crypto_xof_turboshake128_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_turboshake128_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_turboshake128_statebytes`](../crypto.lm2#L7836):**

```lm2
crypto\libsodium\crypto_xof_turboshake128_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake128.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7507491dfbbd387e"></a>
## `crypto_xof_turboshake128_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake128_state` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_update ( crypto_xof_turboshake128_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake128_update`](../crypto.lm2#L5872):**

```lm2
crypto\libsodium\crypto_xof_turboshake128_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38fe4972efe96d07"></a>
## `crypto_xof_turboshake256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake256 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Одноразовый API

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake256`](../crypto.lm2#L4565):**

```lm2
crypto\libsodium\crypto_xof_turboshake256(input_out input_outlen input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L27) · [crypto_xof_turboshake256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L29)


<a id="method-capi_b0ddad6d96311bc2"></a>
## `crypto_xof_turboshake256_blockbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_turboshake256_blockbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_turboshake256_blockbytes`](../crypto.lm2#L7841):**

```lm2
crypto\libsodium\crypto_xof_turboshake256_blockbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake256.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd0eb82f2ac1d396"></a>
## `crypto_xof_turboshake256_domain_standard`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT unsigned char crypto_xof_turboshake256_domain_standard ( void )
```

**Native result:** `unsigned char`.

**Форма вызова [`crypto_xof_turboshake256_domain_standard`](../crypto.lm2#L6188):**

```lm2
crypto\libsodium\crypto_xof_turboshake256_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fcaf065b23f19f7"></a>
## `crypto_xof_turboshake256_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake256_state` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_init ( crypto_xof_turboshake256_state * state ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API со стандартным доменом

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake256_init`](../crypto.lm2#L8012):**

```lm2
crypto\libsodium\crypto_xof_turboshake256_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L32) · [crypto_xof_turboshake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L34)


<a id="method-capi_51dde345cd220eb3"></a>
## `crypto_xof_turboshake256_init_with_domain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake256_state` | — |
| `domain` | `c.lmx_base_libsodium_unsigned_char_6c1fd41977` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_init_with_domain ( crypto_xof_turboshake256_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API с личным доменом

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake256_init_with_domain`](../crypto.lm2#L5940):**

```lm2
crypto\libsodium\crypto_xof_turboshake256_init_with_domain(input_state input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L36) · [crypto_xof_turboshake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L38)


<a id="method-capi_848f1f02a905bfeb"></a>
## `crypto_xof_turboshake256_squeeze`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake256_state` | — |
| `out` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `outlen` | `size_t` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_squeeze ( crypto_xof_turboshake256_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake256_squeeze`](../crypto.lm2#L5927):**

```lm2
crypto\libsodium\crypto_xof_turboshake256_squeeze(input_state input_out input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_507d295a6f5a4429"></a>
## `crypto_xof_turboshake256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_xof_turboshake256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`crypto_xof_turboshake256_statebytes`](../crypto.lm2#L7846):**

```lm2
crypto\libsodium\crypto_xof_turboshake256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91153fc25fc102bc"></a>
## `crypto_xof_turboshake256_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@c.crypto_xof_turboshake256_state` | — |
| `in` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `inlen` | `c.lmx_base_libsodium_unsigned_long_long_c932660570` | — |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_update ( crypto_xof_turboshake256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`crypto_xof_turboshake256_update`](../crypto.lm2#L5913):**

```lm2
crypto\libsodium\crypto_xof_turboshake256_update(input_state input_in input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b510d3d3aada5a0"></a>
## `randombytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `c.lmx_base_libsodium_unsigned_char_const_fb410c15f8` | — |
| `buf_len` | `c.lmx_base_libsodium_readonly_unsigned_long_long_0fab5cba91` | — |

```c
SODIUM_EXPORT void randombytes ( unsigned char * const buf , const unsigned long long buf_len ) __attribute__ ( ( nonnull ) )
```

-- Интерфейс совместимости с NaCl --

**Native result:** `void`.

**Форма вызова [`randombytes`](../random.lm2#L355):**

```lm2
random\libsodium\randombytes(input_buf input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L62) · [randombytes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L65)


<a id="method-capi_74b85365313baa3d"></a>
## `randombytes_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `c.lmx_base_libsodium_void_const_b5a97409db` | — |
| `size` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT void randombytes_buf ( void * const buf , const size_t size ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`randombytes_buf`](../random.lm2#L366):**

```lm2
random\libsodium\randombytes_buf(input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc17fa4684b3cc68"></a>
## `randombytes_buf_deterministic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `c.lmx_base_libsodium_void_const_b5a97409db` | — |
| `size` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `seed` | `c.lmx_base_libsodium_readonly_unsigned_char_randombytes_SEEDBYTES_2f8342ffb0` | — |

```c
SODIUM_EXPORT void randombytes_buf_deterministic ( void * const buf , const size_t size , const unsigned char seed [ randombytes_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова [`randombytes_buf_deterministic`](../random.lm2#L379):**

```lm2
random\libsodium\randombytes_buf_deterministic(input_buf input_size input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7ffeccd4b7a8b99"></a>
## `randombytes_close`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int randombytes_close ( void )
```

**Native result:** `int`.

**Форма вызова [`randombytes_close`](../random.lm2#L404):**

```lm2
random\libsodium\randombytes_close()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [randombytes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb11e2acdde2aa59"></a>
## `randombytes_implementation_name`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * randombytes_implementation_name ( void )
```

**Native result:** `const char *`.

**Форма вызова [`randombytes_implementation_name`](../random.lm2#L388):**

```lm2
random\libsodium\randombytes_implementation_name()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [randombytes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7bc7907883e6a844"></a>
## `randombytes_random`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT uint32_t randombytes_random ( void )
```

**Native result:** `uint32_t`.

**Форма вызова [`randombytes_random`](../random.lm2#L396):**

```lm2
random\libsodium\randombytes_random()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [randombytes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f32bb24173b1fc87"></a>
## `randombytes_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t randombytes_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова [`randombytes_seedbytes`](../random.lm2#L412):**

```lm2
random\libsodium\randombytes_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [randombytes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6d31744785b325a"></a>
## `randombytes_set_implementation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `impl` | `c.lmx_base_libsodium_readonly_randombytes_implementation_67d697d769` | — |

```c
SODIUM_EXPORT int randombytes_set_implementation ( const randombytes_implementation * impl ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`randombytes_set_implementation`](../random.lm2#L333):**

```lm2
random\libsodium\randombytes_set_implementation(input_impl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48a83c6137a1c246"></a>
## `randombytes_stir`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT void randombytes_stir ( void )
```

**Native result:** `void`.

**Форма вызова [`randombytes_stir`](../random.lm2#L419):**

```lm2
random\libsodium\randombytes_stir()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [randombytes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e4b0ab1000ae1ad"></a>
## `randombytes_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `upper_bound` | `c.lmx_base_libsodium_readonly_uint32_t_c02f5ef615` | — |

```c
SODIUM_EXPORT uint32_t randombytes_uniform ( const uint32_t upper_bound )
```

**Native result:** `uint32_t`.

**Форма вызова [`randombytes_uniform`](../random.lm2#L343):**

```lm2
random\libsodium\randombytes_uniform(input_upper_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b343b2679054f5b6"></a>
## `sodium_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `b` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT void sodium_add ( unsigned char * a , const unsigned char * b , const size_t len )
```

**Native result:** `void`.

**Форма вызова [`sodium_add`](../crypto.lm2#L3743):**

```lm2
crypto\libsodium\add(input_a input_b input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bdc4cae31a5f6ab"></a>
## `sodium_allocarray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `size_t` | — |
| `size` | `size_t` | — |

```c
SODIUM_EXPORT void * sodium_allocarray ( size_t count , size_t size ) __attribute__ ( ( malloc ) )
```

**Native result:** `void *`.

**Форма вызова [`sodium_allocarray`](../crypto.lm2#L8024):**

```lm2
crypto\libsodium\allocarray(input_count input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6f8421c3e9b7cc4"></a>
## `sodium_base642bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bin` | `c.lmx_base_libsodium_unsigned_char_const_fb410c15f8` | — |
| `bin_maxlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `b64` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `b64_len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `ignore` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `bin_len` | `c.lmx_base_libsodium_size_t_const_6caff87430` | — |
| `b64_end` | `c.lmx_base_libsodium_readonly_char_const_0957d678ee` | — |
| `variant` | `c.lmx_base_libsodium_readonly_int_cc8eb533e5` | — |

```c
SODIUM_EXPORT int sodium_base642bin ( unsigned char * const bin , const size_t bin_maxlen , const char * const b64 , const size_t b64_len , const char * const ignore , size_t * const bin_len , const char * * const b64_end , const int variant ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_base642bin`](../crypto.lm2#L4737):**

```lm2
crypto\libsodium\base642bin(input_bin input_bin_maxlen input_b64 input_b64_len input_ignore input_bin_len input_b64_end input_variant)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_877015e106ee25e7"></a>
## `sodium_base64_encoded_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bin_len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `variant` | `c.lmx_base_libsodium_readonly_int_cc8eb533e5` | — |

```c
SODIUM_EXPORT size_t sodium_base64_encoded_len ( const size_t bin_len , const int variant )
```

**Native result:** `size_t`.

**Форма вызова [`sodium_base64_encoded_len`](../crypto.lm2#L2409):**

```lm2
crypto\libsodium\base64_encoded_len(input_bin_len input_variant)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81e4990d27c77c73"></a>
## `sodium_bin2base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b64` | `c.lmx_base_libsodium_char_const_5e35992f87` | — |
| `b64_maxlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `bin` | `c.lmx_base_libsodium_readonly_unsigned_char_const_261bf34d7d` | — |
| `bin_len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `variant` | `c.lmx_base_libsodium_readonly_int_cc8eb533e5` | — |

```c
SODIUM_EXPORT char * sodium_bin2base64 ( char * const b64 , const size_t b64_maxlen , const unsigned char * const bin , const size_t bin_len , const int variant ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `char *`.

**Форма вызова [`sodium_bin2base64`](../crypto.lm2#L2201):**

```lm2
crypto\libsodium\bin2base64(input_b64 input_b64_maxlen input_bin input_bin_len input_variant)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ee23b0a0163d6d9"></a>
## `sodium_bin2hex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hex` | `c.lmx_base_libsodium_char_const_5e35992f87` | — |
| `hex_maxlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `bin` | `c.lmx_base_libsodium_readonly_unsigned_char_const_261bf34d7d` | — |
| `bin_len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT char * sodium_bin2hex ( char * const hex , const size_t hex_maxlen , const unsigned char * const bin , const size_t bin_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получено из исходного кода CodesInChaos.

**Native result:** `char *`.

**Форма вызова [`sodium_bin2hex`](../crypto.lm2#L2218):**

```lm2
crypto\libsodium\bin2hex(input_hex input_hex_maxlen input_bin input_bin_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codecs.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/codecs.c#L13) · [utils.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L62)


<a id="method-capi_67d48b9107110418"></a>
## `sodium_bin2ip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `@char` | — |
| `ip_maxlen` | `size_t` | — |
| `bin` | `c.lmx_base_libsodium_readonly_unsigned_char_16_4bae3cd534` | — |

```c
SODIUM_EXPORT char * sodium_bin2ip ( char * ip , size_t ip_maxlen , const unsigned char bin [ 16 ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `char *`.

**Форма вызова [`sodium_bin2ip`](../crypto.lm2#L5954):**

```lm2
crypto\libsodium\bin2ip(input_ip input_ip_maxlen input_bin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3048d654678ee29"></a>
## `sodium_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b1_` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `b2_` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `len` | `size_t` | — |

```c
SODIUM_EXPORT int sodium_compare ( const unsigned char * b1_ , const unsigned char * b2_ , size_t len ) __attribute__ ( ( warn_unused_result ) )
```

sodium_compare() возвращает -1, если b1_ < b2_, 1 , если b1_ > b2_  и 0, если b1_ == b2_ . Он подходит для лексикографических сравнений или для сравнения одноразовых номеров и счетчиков, хранящихся в format с прямым порядком байтов. Однако он медленнее, чем sodium_memcmp().

**Native result:** `int`.

**Форма вызова [`sodium_compare`](../crypto.lm2#L2531):**

```lm2
crypto\libsodium\compare(input_b1_ input_b2_ input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L39) · [utils.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L46)


<a id="method-capi_9324cacd5eb5c486"></a>
## `sodium_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | — |

```c
SODIUM_EXPORT void sodium_free ( void * ptr )
```

**Native result:** `void`.

**Форма вызова [`sodium_free`](../crypto.lm2#L7881):**

```lm2
crypto\libsodium\free(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c902136004ea86d1"></a>
## `sodium_hex2bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bin` | `c.lmx_base_libsodium_unsigned_char_const_fb410c15f8` | — |
| `bin_maxlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `hex` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `hex_len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |
| `ignore` | `c.lmx_base_libsodium_readonly_char_const_5fe743e24c` | — |
| `bin_len` | `c.lmx_base_libsodium_size_t_const_6caff87430` | — |
| `hex_end` | `c.lmx_base_libsodium_readonly_char_const_0957d678ee` | — |

```c
SODIUM_EXPORT int sodium_hex2bin ( unsigned char * const bin , const size_t bin_maxlen , const char * const hex , const size_t hex_len , const char * const ignore , size_t * const bin_len , const char * * const hex_end ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_hex2bin`](../crypto.lm2#L4641):**

```lm2
crypto\libsodium\hex2bin(input_bin input_bin_maxlen input_hex input_hex_len input_ignore input_bin_len input_hex_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e95343e13602e7d8"></a>
## `sodium_increment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `nlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT void sodium_increment ( unsigned char * n , const size_t nlen )
```

**Native result:** `void`.

**Форма вызова [`sodium_increment`](../crypto.lm2#L4264):**

```lm2
crypto\libsodium\increment(input_n input_nlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_868b576cb986a044"></a>
## `sodium_init`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT int sodium_init ( void ) __attribute__ ( ( warn_unused_result ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_init`](../crypto.lm2#L6226):**

```lm2
crypto\libsodium\init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [core.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d54bcb671634013"></a>
## `sodium_ip2bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bin` | `c.lmx_base_libsodium_unsigned_char_16_0353fa6f17` | — |
| `ip` | `c.lmx_base_libsodium_readonly_char_08ed7024d0` | — |
| `ip_len_` | `size_t` | — |

```c
SODIUM_EXPORT int sodium_ip2bin ( unsigned char bin [ 16 ] , const char * ip , size_t ip_len_ ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_ip2bin`](../crypto.lm2#L2573):**

```lm2
crypto\libsodium\ip2bin(input_bin input_ip input_ip_len_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b7fa8c38651c23e"></a>
## `sodium_is_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `nlen` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT int sodium_is_zero ( const unsigned char * n , const size_t nlen )
```

**Native result:** `int`.

**Форма вызова [`sodium_is_zero`](../crypto.lm2#L2543):**

```lm2
crypto\libsodium\is_zero(input_n input_nlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b457e144ef0bce0e"></a>
## `sodium_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT void * sodium_malloc ( const size_t size ) __attribute__ ( ( malloc ) )
```

предупреждение: sodium_malloc() и sodium_allocarray() не являются function распределения общего назначения.

Они возвращают pointer на область, заполненную byte 0xd0, за которой сразу следует защитная страница. В результате доступ к одному byte после запрошенного размера выделения намеренно вызовет ошибку сегментации.

Канарейка и дополнительная защитная страница, помещенная перед началом региона, также могут завершить процесс, если обнаружено опустошение buffer.

Схема memory такая:
[размер незащищенной области (только чтение)][защитная страница (нет доступа)][незащищенные страницы (чтение/запись)][защитная страница (нет доступа)]

Расположение незащищенных страниц следующее:
[необязательное заполнение][16-byte канарейка][регион пользователя]

Важные ограничения:
— Эти function значительно медленнее стандартных function распределения.
- Для каждого распределения требуются дополнительные страницы 3 или 4.
— Возвращенный адрес не будет выровнен, если размер выделения не кратен требуемому alignment. По этой причине эти function предназначены для хранения таких данных, как secret key и сообщения.

sodium_malloc() можно использовать для размещения любой structure данных libsodium.

structure crypto_generichash_state упакована, ее длина равна 357 или 361 byte. При использовании sodium_malloc() для выделения structure crypto_generichash_state необходимо добавить заполнение, чтобы обеспечить правильное alignment. Используйте crypto_generichash_statebytes() вместо sizeof():

состояние = sodium_malloc(crypto_generichash_statebytes());

**Native result:** `void *`.

**Форма вызова [`sodium_malloc`](../crypto.lm2#L1761):**

```lm2
crypto\libsodium\malloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L116) · [utils.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L151)


<a id="method-capi_e4ae2c1100fa775e"></a>
## `sodium_memcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b1_` | `c.lmx_base_libsodium_readonly_void_const_ac36329343` | — |
| `b2_` | `c.lmx_base_libsodium_readonly_void_const_ac36329343` | — |
| `len` | `size_t` | — |

```c
SODIUM_EXPORT int sodium_memcmp ( const void * const b1_ , const void * const b2_ , size_t len ) __attribute__ ( ( warn_unused_result ) )
```

предупреждение: sodium_memcmp() необходимо использовать для проверки равенства двух secret key за постоянное время. Он возвращает 0, если ключи равны, и -1, если они различаются. Эта function не предназначена для лексикографических сравнений.

**Native result:** `int`.

**Форма вызова [`sodium_memcmp`](../crypto.lm2#L2559):**

```lm2
crypto\libsodium\memcmp(input_b1_ input_b2_ input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L29) · [utils.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L36)


<a id="method-capi_389c19e5a11ae6ca"></a>
## `sodium_memzero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pnt` | `c.lmx_base_libsodium_void_const_b5a97409db` | — |
| `len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT void sodium_memzero ( void * const pnt , const size_t len )
```

LCOV_EXCL_STOP

**Native result:** `void`.

**Форма вызова [`sodium_memzero`](../crypto.lm2#L5099):**

```lm2
crypto\libsodium\memzero(input_pnt input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/utils.c#L120) · [utils.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L24)


<a id="method-capi_b6e9e06b2fbae2d6"></a>
## `sodium_misuse`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT void sodium_misuse ( void ) __attribute__ ( ( noreturn ) )
```

**Native result:** `void`.

**Форма вызова [`sodium_misuse`](../crypto.lm2#L7853):**

```lm2
crypto\libsodium\misuse()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [core.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03697c8e597209c5"></a>
## `sodium_mlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `c.lmx_base_libsodium_void_const_b5a97409db` | — |
| `len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT int sodium_mlock ( void * const addr , const size_t len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_mlock`](../crypto.lm2#L5082):**

```lm2
crypto\libsodium\mlock(input_addr input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69ee2d858cbb870a"></a>
## `sodium_mprotect_noaccess`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | — |

```c
SODIUM_EXPORT int sodium_mprotect_noaccess ( void * ptr ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_mprotect_noaccess`](../crypto.lm2#L7863):**

```lm2
crypto\libsodium\mprotect_noaccess(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73035ab3af21ae9d"></a>
## `sodium_mprotect_readonly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | — |

```c
SODIUM_EXPORT int sodium_mprotect_readonly ( void * ptr ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_mprotect_readonly`](../crypto.lm2#L7868):**

```lm2
crypto\libsodium\mprotect_readonly(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0bbf7e9dc7fcec4"></a>
## `sodium_mprotect_readwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | — |

```c
SODIUM_EXPORT int sodium_mprotect_readwrite ( void * ptr ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_mprotect_readwrite`](../crypto.lm2#L7873):**

```lm2
crypto\libsodium\mprotect_readwrite(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_014c5d752a960059"></a>
## `sodium_munlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `c.lmx_base_libsodium_void_const_b5a97409db` | — |
| `len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT int sodium_munlock ( void * const addr , const size_t len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_munlock`](../crypto.lm2#L5088):**

```lm2
crypto\libsodium\munlock(input_addr input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a453fb7e01628caa"></a>
## `sodium_pad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `padded_buflen_p` | `@size_t` | — |
| `buf` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `unpadded_buflen` | `size_t` | — |
| `blocksize` | `size_t` | — |
| `max_buflen` | `size_t` | — |

```c
SODIUM_EXPORT int sodium_pad ( size_t * padded_buflen_p , unsigned char * buf , size_t unpadded_buflen , size_t blocksize , size_t max_buflen ) __attribute__ ( ( nonnull ( 2 ) ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_pad`](../crypto.lm2#L5988):**

```lm2
crypto\libsodium\pad(input_padded_buflen_p input_buf input_unpadded_buflen input_blocksize input_max_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3989f537c8a1c9a"></a>
## `sodium_runtime_has_aesni`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_aesni ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_aesni`](../crypto.lm2#L5997):**

```lm2
crypto\libsodium\runtime_has_aesni()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b86173be463e3863"></a>
## `sodium_runtime_has_armcrypto`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_armcrypto ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_armcrypto`](../crypto.lm2#L6002):**

```lm2
crypto\libsodium\runtime_has_armcrypto()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0acb62567b9b5e24"></a>
## `sodium_runtime_has_avx`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_avx ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_avx`](../crypto.lm2#L6007):**

```lm2
crypto\libsodium\runtime_has_avx()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3319ddff1a1b6cd7"></a>
## `sodium_runtime_has_avx2`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_avx2 ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_avx2`](../crypto.lm2#L6012):**

```lm2
crypto\libsodium\runtime_has_avx2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23f4c5c1d34583dc"></a>
## `sodium_runtime_has_avx512f`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_avx512f ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_avx512f`](../crypto.lm2#L6017):**

```lm2
crypto\libsodium\runtime_has_avx512f()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d11267ce918bf82"></a>
## `sodium_runtime_has_neon`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_neon ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_neon`](../crypto.lm2#L6022):**

```lm2
crypto\libsodium\runtime_has_neon()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4270b6461070611c"></a>
## `sodium_runtime_has_pclmul`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_pclmul ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_pclmul`](../crypto.lm2#L6027):**

```lm2
crypto\libsodium\runtime_has_pclmul()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2df2816a3a1b38a0"></a>
## `sodium_runtime_has_rdrand`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_rdrand ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_rdrand`](../crypto.lm2#L6032):**

```lm2
crypto\libsodium\runtime_has_rdrand()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a1c33c4928cdcb4"></a>
## `sodium_runtime_has_sse2`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_sse2 ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_sse2`](../crypto.lm2#L6037):**

```lm2
crypto\libsodium\runtime_has_sse2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad4b527602306498"></a>
## `sodium_runtime_has_sse3`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_sse3 ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_sse3`](../crypto.lm2#L6042):**

```lm2
crypto\libsodium\runtime_has_sse3()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4dbae95d4824451f"></a>
## `sodium_runtime_has_sse41`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_sse41 ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_sse41`](../crypto.lm2#L6047):**

```lm2
crypto\libsodium\runtime_has_sse41()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf18d33646c49e2c"></a>
## `sodium_runtime_has_ssse3`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT_WEAK int sodium_runtime_has_ssse3 ( void )
```

**Native result:** `SODIUM_EXPORT_WEAK int`.

**Форма вызова [`sodium_runtime_has_ssse3`](../crypto.lm2#L6052):**

```lm2
crypto\libsodium\runtime_has_ssse3()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39977212e73887f4"></a>
## `sodium_set_misuse_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handler` | `c.lmx_base_libsodium_void_void_b3ff9afba6` | — |

```c
SODIUM_EXPORT int sodium_set_misuse_handler ( void ( * handler ) ( void ) )
```

LCOV_EXCL_STOP

**Native result:** `int`.

**Форма вызова [`sodium_set_misuse_handler`](../crypto.lm2#L2183):**

```lm2
crypto\libsodium\set_misuse_handler(input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/core.c#L206) · [core.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L18)


<a id="method-capi_9d01efda56ef8ca4"></a>
## `sodium_stackzero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT void sodium_stackzero ( const size_t len )
```

**Native result:** `void`.

**Форма вызова [`sodium_stackzero`](../crypto.lm2#L1751):**

```lm2
crypto\libsodium\stackzero(input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b308f12298b51f7"></a>
## `sodium_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_base_libsodium_unsigned_char_a0f1b73eb7` | — |
| `b` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `len` | `c.lmx_base_libsodium_readonly_size_t_44d085b502` | — |

```c
SODIUM_EXPORT void sodium_sub ( unsigned char * a , const unsigned char * b , const size_t len )
```

**Native result:** `void`.

**Форма вызова [`sodium_sub`](../crypto.lm2#L3750):**

```lm2
crypto\libsodium\sub(input_a input_b input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a251d085ed9225b6"></a>
## `sodium_unpad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `unpadded_buflen_p` | `@size_t` | — |
| `buf` | `c.lmx_base_libsodium_readonly_unsigned_char_936083e7cc` | — |
| `padded_buflen` | `size_t` | — |
| `blocksize` | `size_t` | — |

```c
SODIUM_EXPORT int sodium_unpad ( size_t * unpadded_buflen_p , const unsigned char * buf , size_t padded_buflen , size_t blocksize ) __attribute__ ( ( nonnull ( 2 ) ) )
```

**Native result:** `int`.

**Форма вызова [`sodium_unpad`](../crypto.lm2#L5970):**

```lm2
crypto\libsodium\unpad(input_unpadded_buflen_p input_buf input_padded_buflen input_blocksize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
