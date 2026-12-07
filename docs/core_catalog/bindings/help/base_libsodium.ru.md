# base:libsodium — справка по методам

Закреплённая версия исходников: `1.0.22-stable`. Лицензия: ISC.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis128l.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb2f9da6d4c0f428"></a>
## `crypto_aead_aegis128l_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_234561cac11a3d0a"></a>
## `crypto_aead_aegis128l_decrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6aaebc68b25450fb"></a>
## `crypto_aead_aegis128l_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7255e8edc44b6748"></a>
## `crypto_aead_aegis128l_encrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `maclen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis128l_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2154608646f83f89"></a>
## `crypto_aead_aegis128l_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis128l_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis128l.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de6a1d52380ed173"></a>
## `crypto_aead_aegis128l_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_aead_aegis128l_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_aead_aegis128l_keygen ( unsigned char k [ crypto_aead_aegis128l_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis128l_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis128l.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fef71fa88ace208b"></a>
## `crypto_aead_aegis128l_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis128l_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis256_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_814b28e26d3a9c7d"></a>
## `crypto_aead_aegis256_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis256_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_117aacd77d669751"></a>
## `crypto_aead_aegis256_decrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis256_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08e00cdf68ae9da6"></a>
## `crypto_aead_aegis256_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis256_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_020973d48fb59b38"></a>
## `crypto_aead_aegis256_encrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `maclen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aegis256_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis256_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c0408165a18996b"></a>
## `crypto_aead_aegis256_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis256_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aegis256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_729726f8cfa5fa76"></a>
## `crypto_aead_aegis256_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_aead_aegis256_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_aead_aegis256_keygen ( unsigned char k [ crypto_aead_aegis256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aegis256_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aegis256.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50180cee47645ce1"></a>
## `crypto_aead_aegis256_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aegis256_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1a782b1d1592e1a"></a>
## `crypto_aead_aes256gcm_beforenm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx_` | `crypto_aead_aes256gcm_state *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_beforenm ( crypto_aead_aes256gcm_state * ctx_ , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

-- Интерфейс предварительных вычислений --

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_beforenm(ctx_ := input_ctx_; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L115) · [crypto_aead_aes256gcm.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L118)


<a id="method-capi_452a85bc83404297"></a>
## `crypto_aead_aes256gcm_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55449e33353daba1"></a>
## `crypto_aead_aes256gcm_decrypt_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ctx_` | `const crypto_aead_aes256gcm_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt_afternm ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt_afternm(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; ctx_ := input_ctx_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7e54e538c7886dba"></a>
## `crypto_aead_aes256gcm_decrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_350e1a52217d7469"></a>
## `crypto_aead_aes256gcm_decrypt_detached_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ctx_` | `const crypto_aead_aes256gcm_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_decrypt_detached_afternm ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; ctx_ := input_ctx_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d467006fe7aaf24"></a>
## `crypto_aead_aes256gcm_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2750d89a355efd84"></a>
## `crypto_aead_aes256gcm_encrypt_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ctx_` | `const crypto_aead_aes256gcm_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt_afternm ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt_afternm(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; ctx_ := input_ctx_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b464d8ca7acf549c"></a>
## `crypto_aead_aes256gcm_encrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `maclen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34de0f0bf802107f"></a>
## `crypto_aead_aes256gcm_encrypt_detached_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `maclen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ctx_` | `const crypto_aead_aes256gcm_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_aes256gcm_encrypt_detached_afternm ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const crypto_aead_aes256gcm_state * ctx_ ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; ctx_ := input_ctx_)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_aes256gcm.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5add172d04cf8753"></a>
## `crypto_aead_aes256gcm_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_aead_aes256gcm_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_aead_aes256gcm_keygen ( unsigned char k [ crypto_aead_aes256gcm_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_aes256gcm_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_aes256gcm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12161dbaef549de4"></a>
## `crypto_aead_aes256gcm_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_aes256gcm_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b7373d84e33805e"></a>
## `crypto_aead_chacha20poly1305_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00a8cb4abd18f3be"></a>
## `crypto_aead_chacha20poly1305_decrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ceba091c0f8ab8aa"></a>
## `crypto_aead_chacha20poly1305_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ca1f5f2c43f85f2"></a>
## `crypto_aead_chacha20poly1305_encrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `maclen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e07036557a8bbd2"></a>
## `crypto_aead_chacha20poly1305_ietf_abytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_abytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd0e8b1931f5a43c"></a>
## `crypto_aead_chacha20poly1305_ietf_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c57a7db260736bf5"></a>
## `crypto_aead_chacha20poly1305_ietf_decrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cedb5d10010128c"></a>
## `crypto_aead_chacha20poly1305_ietf_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f177981f2947abb"></a>
## `crypto_aead_chacha20poly1305_ietf_encrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `maclen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_chacha20poly1305_ietf_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4760d4992a0c11b3"></a>
## `crypto_aead_chacha20poly1305_ietf_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_keybytes ( void )
```

-- Конструкция IETF ChaCha20-Poly1305 с одноразовым номером 96 и внутренним счетчиком 32 --

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L14) · [crypto_aead_chacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L18)


<a id="method-capi_ef5575b85e0ed58f"></a>
## `crypto_aead_chacha20poly1305_ietf_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_aead_chacha20poly1305_ietf_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_aead_chacha20poly1305_ietf_keygen ( unsigned char k [ crypto_aead_chacha20poly1305_ietf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0acf9f8bb81a184e"></a>
## `crypto_aead_chacha20poly1305_ietf_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_ietf_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_chacha20poly1305.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L92) · [crypto_aead_chacha20poly1305.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L96)


<a id="method-capi_8c3d884aa974354e"></a>
## `crypto_aead_chacha20poly1305_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_aead_chacha20poly1305_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_aead_chacha20poly1305_keygen ( unsigned char k [ crypto_aead_chacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_chacha20poly1305_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_chacha20poly1305.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L165)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32a4e02e87c4643f"></a>
## `crypto_aead_chacha20poly1305_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_chacha20poly1305_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1ebe79f80a49c2d"></a>
## `crypto_aead_xchacha20poly1305_ietf_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_decrypt ( unsigned char * m , unsigned long long * mlen_p , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 4 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(m := input_m; mlen_p := input_mlen_p; nsec := input_nsec; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6696d433f10c6184"></a>
## `crypto_aead_xchacha20poly1305_ietf_decrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `nsec` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_decrypt_detached ( unsigned char * m , unsigned char * nsec , const unsigned char * c , unsigned long long clen , const unsigned char * mac , const unsigned char * ad , unsigned long long adlen , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(m := input_m; nsec := input_nsec; c := input_c; clen := input_clen; mac := input_mac; ad := input_ad; adlen := input_adlen; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_428380fd298fb245"></a>
## `crypto_aead_xchacha20poly1305_ietf_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_encrypt ( unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 8 , 9 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43e86c805b324b8c"></a>
## `crypto_aead_xchacha20poly1305_ietf_encrypt_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `maclen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `nsec` | `const unsigned char *` | Параметр исходного C-объявления. |
| `npub` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_aead_xchacha20poly1305_ietf_encrypt_detached ( unsigned char * c , unsigned char * mac , unsigned long long * maclen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , const unsigned char * nsec , const unsigned char * npub , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 9 , 10 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(c := input_c; mac := input_mac; maclen_p := input_maclen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; nsec := input_nsec; npub := input_npub; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_736ce6f9652cffca"></a>
## `crypto_aead_xchacha20poly1305_ietf_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_xchacha20poly1305_ietf_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_163470819bd10f6a"></a>
## `crypto_aead_xchacha20poly1305_ietf_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_aead_xchacha20poly1305_ietf_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_aead_xchacha20poly1305_ietf_keygen ( unsigned char k [ crypto_aead_xchacha20poly1305_ietf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_aead_xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7476a5909975ffaf"></a>
## `crypto_aead_xchacha20poly1305_ietf_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_aead_xchacha20poly1305_ietf_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_aead_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0ba52ce84984f2c"></a>
## `crypto_auth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26e022e0ce201d66"></a>
## `crypto_auth_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15608a5ff450979b"></a>
## `crypto_auth_hmacsha256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb479689fe7f751f"></a>
## `crypto_auth_hmacsha256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8eefc3d4e6e8e138"></a>
## `crypto_auth_hmacsha256_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha256_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_final ( crypto_auth_hmacsha256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c57e05a076ff78e"></a>
## `crypto_auth_hmacsha256_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha256_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_init ( crypto_auth_hmacsha256_state * state , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_init(state := input_state; key := input_key; keylen := input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e083b2c7e1c12b4"></a>
## `crypto_auth_hmacsha256_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha256_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af1b42114e9ab769"></a>
## `crypto_auth_hmacsha256_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_auth_hmacsha256_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_auth_hmacsha256_keygen ( unsigned char k [ crypto_auth_hmacsha256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96b912fbd8710d7d"></a>
## `crypto_auth_hmacsha256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af8d29ede30e8ba5"></a>
## `crypto_auth_hmacsha256_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha256_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_update ( crypto_auth_hmacsha256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d46596dc5f5c23c9"></a>
## `crypto_auth_hmacsha256_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `const unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha256_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha256_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_194eab06bed6c0fb"></a>
## `crypto_auth_hmacsha512`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_154adb4b3bae77f3"></a>
## `crypto_auth_hmacsha512256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91dbbb81c5de9ef4"></a>
## `crypto_auth_hmacsha512256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4274a469239859c"></a>
## `crypto_auth_hmacsha512256_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha512256_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_final ( crypto_auth_hmacsha512256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8eaaff07c0867f23"></a>
## `crypto_auth_hmacsha512256_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha512256_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_init ( crypto_auth_hmacsha512256_state * state , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_init(state := input_state; key := input_key; keylen := input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_035a9201a5bde98b"></a>
## `crypto_auth_hmacsha512256_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512256_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b8db7c5fdf895ec"></a>
## `crypto_auth_hmacsha512256_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_auth_hmacsha512256_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_auth_hmacsha512256_keygen ( unsigned char k [ crypto_auth_hmacsha512256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24b60472dcd94627"></a>
## `crypto_auth_hmacsha512256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d401919d355cdf1"></a>
## `crypto_auth_hmacsha512256_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha512256_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_update ( crypto_auth_hmacsha512256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec45865cab411620"></a>
## `crypto_auth_hmacsha512256_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `const unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512256_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512256_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8f4657e08dbc7f9"></a>
## `crypto_auth_hmacsha512_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a896eb390c4b60af"></a>
## `crypto_auth_hmacsha512_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha512_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_final ( crypto_auth_hmacsha512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4e15ae7dbe53b0c"></a>
## `crypto_auth_hmacsha512_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha512_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_init ( crypto_auth_hmacsha512_state * state , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_init(state := input_state; key := input_key; keylen := input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_710cae41e80c3892"></a>
## `crypto_auth_hmacsha512_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cf75ed2c27946a2"></a>
## `crypto_auth_hmacsha512_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_auth_hmacsha512_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_auth_hmacsha512_keygen ( unsigned char k [ crypto_auth_hmacsha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f57a9f719c7bf6bb"></a>
## `crypto_auth_hmacsha512_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_hmacsha512_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth_hmacsha512.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ccfb3e0fc234ed0f"></a>
## `crypto_auth_hmacsha512_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_auth_hmacsha512_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_update ( crypto_auth_hmacsha512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5854a33ab64cf428"></a>
## `crypto_auth_hmacsha512_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `const unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_hmacsha512_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_hmacsha512_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth_hmacsha512.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f957b926af37c02a"></a>
## `crypto_auth_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_auth_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e85cab647dfbc680"></a>
## `crypto_auth_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_auth_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_auth_keygen ( unsigned char k [ crypto_auth_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bb59685766adba9"></a>
## `crypto_auth_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_auth_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_auth.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f6a07b9818f271c"></a>
## `crypto_auth_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `const unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_auth_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_auth_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_auth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7ea63dae2d65a18"></a>
## `crypto_box`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box(c := input_c; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25341e770e5b0e77"></a>
## `crypto_box_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_afternm(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdf9fa6e3640be40"></a>
## `crypto_box_beforenm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_beforenm ( unsigned char * k , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_beforenm(k := input_k; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96a8fd1c9797f2dc"></a>
## `crypto_box_beforenmbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_beforenmbytes ( void )
```

-- Интерфейс предварительных вычислений --

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_boxzerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41dcaa3eab80c653"></a>
## `crypto_box_curve25519xchacha20poly1305_beforenm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_beforenm ( unsigned char * k , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

-- Интерфейс предварительных вычислений --

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenm(k := input_k; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L94) · [crypto_box_curve25519xchacha20poly1305.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L97)


<a id="method-capi_2c67e4ab2f235cfc"></a>
## `crypto_box_curve25519xchacha20poly1305_beforenmbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_beforenmbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenmbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d45aa3c512685a1d"></a>
## `crypto_box_curve25519xchacha20poly1305_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d799db22ce972c0"></a>
## `crypto_box_curve25519xchacha20poly1305_detached_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_detached_afternm ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached_afternm(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be437771e8fa0d5b"></a>
## `crypto_box_curve25519xchacha20poly1305_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy(c := input_c; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63030973f7b3de83"></a>
## `crypto_box_curve25519xchacha20poly1305_easy_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_easy_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy_afternm(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e226c1c08335c0cc"></a>
## `crypto_box_curve25519xchacha20poly1305_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_keypair(pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a7ec65a5ae04e80"></a>
## `crypto_box_curve25519xchacha20poly1305_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e706948ccd5dcc2"></a>
## `crypto_box_curve25519xchacha20poly1305_open_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ff4f378d382be1a"></a>
## `crypto_box_curve25519xchacha20poly1305_open_detached_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_detached_afternm ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached_afternm(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c86433b427f9950"></a>
## `crypto_box_curve25519xchacha20poly1305_open_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy(m := input_m; c := input_c; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03dd7d2e601bd5bb"></a>
## `crypto_box_curve25519xchacha20poly1305_open_easy_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_open_easy_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy_afternm(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33736fcbab0ae76f"></a>
## `crypto_box_curve25519xchacha20poly1305_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_659a4df01dede12b"></a>
## `crypto_box_curve25519xchacha20poly1305_seal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_seal ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal(c := input_c; m := input_m; mlen := input_mlen; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a43699e8e2c3c758"></a>
## `crypto_box_curve25519xchacha20poly1305_seal_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_seal_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal_open(m := input_m; c := input_c; clen := input_clen; pk := input_pk; sk := input_sk)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0918f49e4a3f42c"></a>
## `crypto_box_curve25519xchacha20poly1305_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xchacha20poly1305_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xchacha20poly1305.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9bdc843978416e5"></a>
## `crypto_box_curve25519xchacha20poly1305_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xchacha20poly1305_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xchacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xchacha20poly1305.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80fa07e9c5887cac"></a>
## `crypto_box_curve25519xsalsa20poly1305`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305 ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305(c := input_c; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d54e27c6bb58565"></a>
## `crypto_box_curve25519xsalsa20poly1305_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_afternm(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3366708b2ccf973a"></a>
## `crypto_box_curve25519xsalsa20poly1305_beforenm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_beforenm ( unsigned char * k , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_beforenm(k := input_k; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40484ea358fb6f45"></a>
## `crypto_box_curve25519xsalsa20poly1305_beforenmbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_beforenmbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L62) · [crypto_box_curve25519xsalsa20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L66)


<a id="method-capi_b97195cdce7d0e58"></a>
## `crypto_box_curve25519xsalsa20poly1305_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_keypair(pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28b74d98f44e99ff"></a>
## `crypto_box_curve25519xsalsa20poly1305_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5b760a9e7fbb651"></a>
## `crypto_box_curve25519xsalsa20poly1305_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open(m := input_m; c := input_c; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e63569c31022dede"></a>
## `crypto_box_curve25519xsalsa20poly1305_open_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_open_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open_afternm(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a24c0e4da2500fc0"></a>
## `crypto_box_curve25519xsalsa20poly1305_publickeybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_publickeybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c231c86d93785601"></a>
## `crypto_box_curve25519xsalsa20poly1305_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_curve25519xsalsa20poly1305_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_488be996e0cb2de9"></a>
## `crypto_box_curve25519xsalsa20poly1305_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_curve25519xsalsa20poly1305_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_zerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box_curve25519xsalsa20poly1305.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box_curve25519xsalsa20poly1305.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84443439cbccdad9"></a>
## `crypto_box_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_detached(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef569d53e6e290da"></a>
## `crypto_box_detached_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_detached_afternm ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_detached_afternm(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61dfce327634c93c"></a>
## `crypto_box_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_easy(c := input_c; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb36dd3c87632f7d"></a>
## `crypto_box_easy_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_easy_afternm ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_easy_afternm(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8880c0e4885b1f72"></a>
## `crypto_box_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_keypair(pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5677616029ea101c"></a>
## `crypto_box_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ede653abf675cd3e"></a>
## `crypto_box_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_open(m := input_m; c := input_c; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e599498ea4abe2aa"></a>
## `crypto_box_open_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_open_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_open_afternm(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23c0782bfa09636a"></a>
## `crypto_box_open_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 , 7 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_open_detached(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d89f88b5f169fb6a"></a>
## `crypto_box_open_detached_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_open_detached_afternm ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_open_detached_afternm(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a2749c1c87cd27d"></a>
## `crypto_box_open_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_open_easy(m := input_m; c := input_c; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e72706bb6d951477"></a>
## `crypto_box_open_easy_afternm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_open_easy_afternm ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_open_easy_afternm(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63329f1af3265a81"></a>
## `crypto_box_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_box_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_publickeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f90dc5fe63b38a0"></a>
## `crypto_box_seal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_seal ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_seal(c := input_c; m := input_m; mlen := input_mlen; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e770a2403075e51c"></a>
## `crypto_box_seal_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_seal_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_seal_open(m := input_m; c := input_c; clen := input_clen; pk := input_pk; sk := input_sk)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9e73ef4971ef6e6"></a>
## `crypto_box_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_box_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_box.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_604567f425eeb66d"></a>
## `crypto_box_seedbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_box_seedbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_box_zerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_box.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L140) · [crypto_box.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L144)


<a id="method-capi_1edd54cdf12b2223"></a>
## `crypto_core_ed25519_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |
| `q` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ed25519_add ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_add(r := input_r; p := input_p; q := input_q)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e339f142f3fe12b"></a>
## `crypto_core_ed25519_from_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `unsigned char *` | Параметр исходного C-объявления. |
| `h` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ed25519_from_hash ( unsigned char * p , const unsigned char * h ) __attribute__ ( ( nonnull ) ) __attribute__ ( ( deprecated ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_from_hash(p := input_p; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_ed25519.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L73) · [crypto_core_ed25519.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L54)


<a id="method-capi_9566338db6c46a1d"></a>
## `crypto_core_ed25519_from_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `unsigned char *` | Параметр исходного C-объявления. |
| `r` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ed25519_from_uniform ( unsigned char * p , const unsigned char * r ) __attribute__ ( ( nonnull ) )
```

Уведомление об удалении: эта function недокументирована и помечена как устаревшая начиная с 2019. Оно будет удалено. binding не должны ссылаться на него.

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_from_uniform(p := input_p; r := input_r)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_hashbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28b967732bb4b42f"></a>
## `crypto_core_ed25519_is_valid_point`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ed25519_is_valid_point ( const unsigned char * p ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_is_valid_point(p := input_p)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_nonreducedscalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8985f5e5fc4263ad"></a>
## `crypto_core_ed25519_random`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_random ( unsigned char * p ) __attribute__ ( ( nonnull ) )
```

LCOV_EXCL_STOP

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_random(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_ed25519.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L81) · [crypto_core_ed25519.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L58)


<a id="method-capi_fa38461222462ad6"></a>
## `crypto_core_ed25519_scalar_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `unsigned char *` | Параметр исходного C-объявления. |
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_add ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_add(z := input_z; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4ce162dd678d5ff"></a>
## `crypto_core_ed25519_scalar_complement`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `comp` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_complement ( unsigned char * comp , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_complement(comp := input_comp; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76421f214fef5522"></a>
## `crypto_core_ed25519_scalar_invert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `recip` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ed25519_scalar_invert ( unsigned char * recip , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_invert(recip := input_recip; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cf363b04ce9f88d"></a>
## `crypto_core_ed25519_scalar_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `unsigned char *` | Параметр исходного C-объявления. |
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_mul ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_mul(z := input_z; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efd1119ea003e1cf"></a>
## `crypto_core_ed25519_scalar_negate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `neg` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_negate ( unsigned char * neg , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_negate(neg := input_neg; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_defca0679ddc5cc2"></a>
## `crypto_core_ed25519_scalar_random`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_random ( unsigned char * r ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_random(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00db3485b0d7759e"></a>
## `crypto_core_ed25519_scalar_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_reduce ( unsigned char * r , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

Интервал `s`, из которого производится выборка, должен содержать не менее 317 bit, чтобы обеспечить почти единообразие `r` по сравнению с `L`.

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_reduce(r := input_r; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ed25519.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L92) · [crypto_core_ed25519.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L97)


<a id="method-capi_a67842aa64e5e04b"></a>
## `crypto_core_ed25519_scalar_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `unsigned char *` | Параметр исходного C-объявления. |
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ed25519_scalar_sub ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalar_sub(z := input_z; x := input_x; y := input_y)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_067129486c90a05a"></a>
## `crypto_core_ed25519_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |
| `q` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ed25519_sub ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_sub(r := input_r; p := input_p; q := input_q)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ed25519_uniformbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ed25519.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f3b1bfa47d9649d"></a>
## `crypto_core_hchacha20`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_hchacha20 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_hchacha20(out := input_out; in := input_in; k := input_k; c := input_c)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_hchacha20_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hchacha20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hchacha20.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a9a5444b7022c9a"></a>
## `crypto_core_hsalsa20`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_hsalsa20 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

версия 20080912 DJ Bernstein Общественное достояние.

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_hsalsa20(out := input_out; in := input_in; k := input_k; c := input_c)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_hsalsa20_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_hsalsa20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_hsalsa20.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd746443603983d8"></a>
## `crypto_core_keccak1600_extract_bytes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const crypto_core_keccak1600_state *` | Параметр исходного C-объявления. |
| `bytes` | `unsigned char *` | Параметр исходного C-объявления. |
| `offset` | `size_t` | Параметр исходного C-объявления. |
| `length` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_keccak1600_extract_bytes ( const crypto_core_keccak1600_state * state , unsigned char * bytes , size_t offset , size_t length ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_keccak1600_extract_bytes(state := input_state; bytes := input_bytes; offset := input_offset; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_807fd9887812d7b3"></a>
## `crypto_core_keccak1600_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_core_keccak1600_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_keccak1600_init ( crypto_core_keccak1600_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_keccak1600_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77de5e3beb292894"></a>
## `crypto_core_keccak1600_permute_12`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_core_keccak1600_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_keccak1600_permute_12 ( crypto_core_keccak1600_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_keccak1600_permute_12(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2fba2af27313a62"></a>
## `crypto_core_keccak1600_permute_24`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_core_keccak1600_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_keccak1600_permute_24 ( crypto_core_keccak1600_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_keccak1600_permute_24(state := input_state)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_keccak1600_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_keccak1600.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f97ea33bfc7bf0d5"></a>
## `crypto_core_keccak1600_xor_bytes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_core_keccak1600_state *` | Параметр исходного C-объявления. |
| `bytes` | `const unsigned char *` | Параметр исходного C-объявления. |
| `offset` | `size_t` | Параметр исходного C-объявления. |
| `length` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_keccak1600_xor_bytes ( crypto_core_keccak1600_state * state , const unsigned char * bytes , size_t offset , size_t length ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_keccak1600_xor_bytes(state := input_state; bytes := input_bytes; offset := input_offset; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_keccak1600.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa09f55e4f29a9af"></a>
## `crypto_core_ristretto255_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |
| `q` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ristretto255_add ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_add(r := input_r; p := input_p; q := input_q)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4f00f67c2fa2cc5"></a>
## `crypto_core_ristretto255_from_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `unsigned char *` | Параметр исходного C-объявления. |
| `r` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ristretto255_from_hash ( unsigned char * p , const unsigned char * r ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_from_hash(p := input_p; r := input_r)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_hashbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1428480f3d53039"></a>
## `crypto_core_ristretto255_is_valid_point`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ristretto255_is_valid_point ( const unsigned char * p ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_is_valid_point(p := input_p)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_nonreducedscalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6aa843818e6bbff"></a>
## `crypto_core_ristretto255_random`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_random ( unsigned char * p ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_random(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8aefb97de31e4e12"></a>
## `crypto_core_ristretto255_scalar_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `unsigned char *` | Параметр исходного C-объявления. |
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_add ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_add(z := input_z; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34a1560d42fd138d"></a>
## `crypto_core_ristretto255_scalar_complement`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `comp` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_complement ( unsigned char * comp , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_complement(comp := input_comp; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb9613ab41f1c34a"></a>
## `crypto_core_ristretto255_scalar_invert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `recip` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ristretto255_scalar_invert ( unsigned char * recip , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_invert(recip := input_recip; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99289ff30783b5cc"></a>
## `crypto_core_ristretto255_scalar_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `unsigned char *` | Параметр исходного C-объявления. |
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_mul ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_mul(z := input_z; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6575a66e45724680"></a>
## `crypto_core_ristretto255_scalar_negate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `neg` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_negate ( unsigned char * neg , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_negate(neg := input_neg; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f18b096d42366ae8"></a>
## `crypto_core_ristretto255_scalar_random`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_random ( unsigned char * r ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_random(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d11dfc02f116f33"></a>
## `crypto_core_ristretto255_scalar_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |
| `s` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_reduce ( unsigned char * r , const unsigned char * s ) __attribute__ ( ( nonnull ) )
```

Интервал `s`, из которого производится выборка, должен содержать не менее 317 bit, чтобы обеспечить почти единообразие `r` по сравнению с `L`.

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_reduce(r := input_r; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L87) · [crypto_core_ristretto255.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L92)


<a id="method-capi_35d8a7241f35facd"></a>
## `crypto_core_ristretto255_scalar_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `unsigned char *` | Параметр исходного C-объявления. |
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_core_ristretto255_scalar_sub ( unsigned char * z , const unsigned char * x , const unsigned char * y ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalar_sub(z := input_z; x := input_x; y := input_y)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_ristretto255.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71473e681d50c944"></a>
## `crypto_core_ristretto255_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |
| `q` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_ristretto255_sub ( unsigned char * r , const unsigned char * p , const unsigned char * q ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_ristretto255_sub(r := input_r; p := input_p; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_ristretto255.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18a9331a30457c7f"></a>
## `crypto_core_salsa20`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_salsa20 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_salsa20(out := input_out; in := input_in; k := input_k; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_core_salsa20.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d136b21fcc90c73"></a>
## `crypto_core_salsa2012`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_salsa2012 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_salsa2012(out := input_out; in := input_in; k := input_k; c := input_c)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_salsa2012_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa2012.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa2012.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0adbd05d22354684"></a>
## `crypto_core_salsa208`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_core_salsa208 ( unsigned char * out , const unsigned char * in , const unsigned char * k , const unsigned char * c ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_salsa208(out := input_out; in := input_in; k := input_k; c := input_c)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_core_salsa20_outputbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_core_salsa20.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_salsa20.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8a6c632c84db84a"></a>
## `crypto_generichash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen; key := input_key; keylen := input_keylen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d806aa9ec556a34b"></a>
## `crypto_generichash_blake2b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_blake2b ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen; key := input_key; keylen := input_keylen)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f4abf1f7e8a0eb3"></a>
## `crypto_generichash_blake2b_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_generichash_blake2b_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_final ( crypto_generichash_blake2b_state * state , unsigned char * out , const size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_final(state := input_state; out := input_out; outlen := input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48d556df15562733"></a>
## `crypto_generichash_blake2b_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_generichash_blake2b_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `const size_t` | Параметр исходного C-объявления. |
| `outlen` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_init ( crypto_generichash_blake2b_state * state , const unsigned char * key , const size_t keylen , const size_t outlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_init(state := input_state; key := input_key; keylen := input_keylen; outlen := input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash_blake2b.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09290d29072afe9d"></a>
## `crypto_generichash_blake2b_init_salt_personal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_generichash_blake2b_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `const size_t` | Параметр исходного C-объявления. |
| `outlen` | `const size_t` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char *` | Параметр исходного C-объявления. |
| `personal` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_init_salt_personal ( crypto_generichash_blake2b_state * state , const unsigned char * key , const size_t keylen , const size_t outlen , const unsigned char * salt , const unsigned char * personal ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_init_salt_personal(state := input_state; key := input_key; keylen := input_keylen; outlen := input_outlen; salt := input_salt; personal := input_personal)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_keybytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2df59edb54659bf3"></a>
## `crypto_generichash_blake2b_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_generichash_blake2b_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_generichash_blake2b_keygen ( unsigned char k [ crypto_generichash_blake2b_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_keygen(k := input_k)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_personalbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4063df9357bae65c"></a>
## `crypto_generichash_blake2b_salt_personal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `size_t` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char *` | Параметр исходного C-объявления. |
| `personal` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_salt_personal ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen , const unsigned char * key , size_t keylen , const unsigned char * salt , const unsigned char * personal ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_salt_personal(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen; key := input_key; keylen := input_keylen; salt := input_salt; personal := input_personal)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash_blake2b.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54f52e316d308e19"></a>
## `crypto_generichash_blake2b_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_generichash_blake2b_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_blake2b_update ( crypto_generichash_blake2b_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_blake2b_update(state := input_state; in := input_in; inlen := input_inlen)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55211ebc650d742e"></a>
## `crypto_generichash_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_generichash_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_final ( crypto_generichash_state * state , unsigned char * out , const size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_final(state := input_state; out := input_out; outlen := input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae3b449211c373f6"></a>
## `crypto_generichash_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_generichash_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |
| `keylen` | `const size_t` | Параметр исходного C-объявления. |
| `outlen` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_init ( crypto_generichash_state * state , const unsigned char * key , const size_t keylen , const size_t outlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_init(state := input_state; key := input_key; keylen := input_keylen; outlen := input_outlen)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_keybytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de3b10edf5ccb5fc"></a>
## `crypto_generichash_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_generichash_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_generichash_keygen ( unsigned char k [ crypto_generichash_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_keygen(k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_generichash.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a56ccc7ef5044c09"></a>
## `crypto_generichash_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_generichash_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_generichash_update ( crypto_generichash_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_generichash_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_generichash.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d8e52e8566b5e2b"></a>
## `crypto_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash(out := input_out; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00579edfd8132c1d"></a>
## `crypto_hash_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95f857204b37b4fc"></a>
## `crypto_hash_sha256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha256(out := input_out; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b69266aa468fc95e"></a>
## `crypto_hash_sha256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha256.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea5d2941a3f7f43c"></a>
## `crypto_hash_sha256_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha256_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha256_final ( crypto_hash_sha256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha256_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f366ff213529d8d2"></a>
## `crypto_hash_sha256_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha256_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha256_init ( crypto_hash_sha256_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha256_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f0c8c4409573354"></a>
## `crypto_hash_sha256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha256.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df6c8df17efedd20"></a>
## `crypto_hash_sha256_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha256_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha256_update ( crypto_hash_sha256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha256_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha256.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d57bb3043ad5fbe9"></a>
## `crypto_hash_sha3256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3256 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3256(out := input_out; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1170f6d3d2021fea"></a>
## `crypto_hash_sha3256_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3256_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3256_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89104bc4c8b0a7df"></a>
## `crypto_hash_sha3256_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha3256_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3256_final ( crypto_hash_sha3256_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3256_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_086b121892e32ee7"></a>
## `crypto_hash_sha3256_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha3256_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3256_init ( crypto_hash_sha3256_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3256_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a69894b7b3632f56"></a>
## `crypto_hash_sha3256_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3256_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30b164620f72ae91"></a>
## `crypto_hash_sha3256_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha3256_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3256_update ( crypto_hash_sha3256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3256_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0407636f120105f4"></a>
## `crypto_hash_sha3512`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3512(out := input_out; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22023f12c73f53f4"></a>
## `crypto_hash_sha3512_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3512_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3512_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a0870bf61a990a1"></a>
## `crypto_hash_sha3512_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha3512_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3512_final ( crypto_hash_sha3512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3512_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3305ed985fa3d92e"></a>
## `crypto_hash_sha3512_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha3512_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3512_init ( crypto_hash_sha3512_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3512_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8061f4dab2a138a5"></a>
## `crypto_hash_sha3512_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha3512_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3512_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha3.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_868943eed543030f"></a>
## `crypto_hash_sha3512_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha3512_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha3512_update ( crypto_hash_sha3512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha3512_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha3.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9838d728a64b785"></a>
## `crypto_hash_sha512`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha512 ( unsigned char * out , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha512(out := input_out; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f051f5c2bcd74c8"></a>
## `crypto_hash_sha512_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha512_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha512_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha512.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e1756a23d8a7cec"></a>
## `crypto_hash_sha512_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha512_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha512_final ( crypto_hash_sha512_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha512_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ef79d7b64756e47"></a>
## `crypto_hash_sha512_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha512_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha512_init ( crypto_hash_sha512_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha512_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_470548968e84e85f"></a>
## `crypto_hash_sha512_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_hash_sha512_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha512_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_hash_sha512.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92a09b6955b1f336"></a>
## `crypto_hash_sha512_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_hash_sha512_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_hash_sha512_update ( crypto_hash_sha512_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_hash_sha512_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_hash_sha512.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b591a47b11475341"></a>
## `crypto_ipcrypt_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_ipcrypt_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_180b17e032fbbb4d"></a>
## `crypto_ipcrypt_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_BYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_BYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_decrypt ( unsigned char out [ crypto_ipcrypt_BYTES ] , const unsigned char in [ crypto_ipcrypt_BYTES ] , const unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_decrypt(out := input_out; in := input_in; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7725907f9c1986f2"></a>
## `crypto_ipcrypt_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_BYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_BYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_encrypt ( unsigned char out [ crypto_ipcrypt_BYTES ] , const unsigned char in [ crypto_ipcrypt_BYTES ] , const unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_encrypt(out := input_out; in := input_in; k := input_k)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9dbeffaef6d6af8e"></a>
## `crypto_ipcrypt_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_ipcrypt_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_keygen ( unsigned char k [ crypto_ipcrypt_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_908093c40f7c9ee1"></a>
## `crypto_ipcrypt_nd_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_ND_INPUTBYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_ND_OUTPUTBYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_ND_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_nd_decrypt ( unsigned char out [ crypto_ipcrypt_ND_INPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_ND_OUTPUTBYTES ] , const unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_decrypt(out := input_out; in := input_in; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79ae2369ce33cd86"></a>
## `crypto_ipcrypt_nd_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_ND_OUTPUTBYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_ND_INPUTBYTES ]` | Параметр исходного C-объявления. |
| `t` | `const unsigned char [ crypto_ipcrypt_ND_TWEAKBYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_ND_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_nd_encrypt ( unsigned char out [ crypto_ipcrypt_ND_OUTPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_ND_INPUTBYTES ] , const unsigned char t [ crypto_ipcrypt_ND_TWEAKBYTES ] , const unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_encrypt(out := input_out; in := input_in; t := input_t; k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8cbc26f3cf5851d"></a>
## `crypto_ipcrypt_nd_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_ipcrypt_ND_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_nd_keygen ( unsigned char k [ crypto_ipcrypt_ND_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_keygen(k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_nd_tweakbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c078d34cbb36e4b"></a>
## `crypto_ipcrypt_ndx_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_NDX_INPUTBYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_NDX_OUTPUTBYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_NDX_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_ndx_decrypt ( unsigned char out [ crypto_ipcrypt_NDX_INPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_NDX_OUTPUTBYTES ] , const unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_decrypt(out := input_out; in := input_in; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5848ac0a9e01802c"></a>
## `crypto_ipcrypt_ndx_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_NDX_OUTPUTBYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_NDX_INPUTBYTES ]` | Параметр исходного C-объявления. |
| `t` | `const unsigned char [ crypto_ipcrypt_NDX_TWEAKBYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_NDX_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_ndx_encrypt ( unsigned char out [ crypto_ipcrypt_NDX_OUTPUTBYTES ] , const unsigned char in [ crypto_ipcrypt_NDX_INPUTBYTES ] , const unsigned char t [ crypto_ipcrypt_NDX_TWEAKBYTES ] , const unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_encrypt(out := input_out; in := input_in; t := input_t; k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7816aec9fbf3eee4"></a>
## `crypto_ipcrypt_ndx_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_ipcrypt_NDX_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_ndx_keygen ( unsigned char k [ crypto_ipcrypt_NDX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_ndx_keygen(k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2858feb66334b31d"></a>
## `crypto_ipcrypt_pfx_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_PFX_BYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_PFX_BYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_PFX_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_pfx_decrypt ( unsigned char out [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char in [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_decrypt(out := input_out; in := input_in; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_ipcrypt.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_836944de67556f55"></a>
## `crypto_ipcrypt_pfx_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ crypto_ipcrypt_PFX_BYTES ]` | Параметр исходного C-объявления. |
| `in` | `const unsigned char [ crypto_ipcrypt_PFX_BYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_ipcrypt_PFX_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_pfx_encrypt ( unsigned char out [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char in [ crypto_ipcrypt_PFX_BYTES ] , const unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_encrypt(out := input_out; in := input_in; k := input_k)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_ipcrypt.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_ipcrypt.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8b665ff16308ba6"></a>
## `crypto_ipcrypt_pfx_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_ipcrypt_PFX_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_ipcrypt_pfx_keygen ( unsigned char k [ crypto_ipcrypt_PFX_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_ipcrypt_pfx_keygen(k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_blake2b_contextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_blake2b.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7718089b83fb59d"></a>
## `crypto_kdf_blake2b_derive_from_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `subkey` | `unsigned char *` | Параметр исходного C-объявления. |
| `subkey_len` | `size_t` | Параметр исходного C-объявления. |
| `subkey_id` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const char [ crypto_kdf_blake2b_CONTEXTBYTES ]` | Параметр исходного C-объявления. |
| `key` | `const unsigned char [ crypto_kdf_blake2b_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_blake2b_derive_from_key ( unsigned char * subkey , size_t subkey_len , uint64_t subkey_id , const char ctx [ crypto_kdf_blake2b_CONTEXTBYTES ] , const unsigned char key [ crypto_kdf_blake2b_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_blake2b_derive_from_key(subkey := input_subkey; subkey_len := input_subkey_len; subkey_id := input_subkey_id; ctx := input_ctx; key := input_key)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_contextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1263ef774ba3c78"></a>
## `crypto_kdf_derive_from_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `subkey` | `unsigned char *` | Параметр исходного C-объявления. |
| `subkey_len` | `size_t` | Параметр исходного C-объявления. |
| `subkey_id` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const char [ crypto_kdf_CONTEXTBYTES ]` | Параметр исходного C-объявления. |
| `key` | `const unsigned char [ crypto_kdf_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_derive_from_key ( unsigned char * subkey , size_t subkey_len , uint64_t subkey_id , const char ctx [ crypto_kdf_CONTEXTBYTES ] , const unsigned char key [ crypto_kdf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_derive_from_key(subkey := input_subkey; subkey_len := input_subkey_len; subkey_id := input_subkey_id; ctx := input_ctx; key := input_key)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56e834be3ed0327a"></a>
## `crypto_kdf_hkdf_sha256_expand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_len` | `size_t` | Параметр исходного C-объявления. |
| `ctx` | `const char *` | Параметр исходного C-объявления. |
| `ctx_len` | `size_t` | Параметр исходного C-объявления. |
| `prk` | `const unsigned char [ crypto_kdf_hkdf_sha256_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_expand ( unsigned char * out , size_t out_len , const char * ctx , size_t ctx_len , const unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_expand(out := input_out; out_len := input_out_len; ctx := input_ctx; ctx_len := input_ctx_len; prk := input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b94c12038119255"></a>
## `crypto_kdf_hkdf_sha256_extract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prk` | `unsigned char [ crypto_kdf_hkdf_sha256_KEYBYTES ]` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char *` | Параметр исходного C-объявления. |
| `salt_len` | `size_t` | Параметр исходного C-объявления. |
| `ikm` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ikm_len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract ( unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] , const unsigned char * salt , size_t salt_len , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ( 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract(prk := input_prk; salt := input_salt; salt_len := input_salt_len; ikm := input_ikm; ikm_len := input_ikm_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f65557ae95be84a"></a>
## `crypto_kdf_hkdf_sha256_extract_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_kdf_hkdf_sha256_state *` | Параметр исходного C-объявления. |
| `prk` | `unsigned char [ crypto_kdf_hkdf_sha256_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_final ( crypto_kdf_hkdf_sha256_state * state , unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract_final(state := input_state; prk := input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b0a63c22483cabc"></a>
## `crypto_kdf_hkdf_sha256_extract_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_kdf_hkdf_sha256_state *` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char *` | Параметр исходного C-объявления. |
| `salt_len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_init ( crypto_kdf_hkdf_sha256_state * state , const unsigned char * salt , size_t salt_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract_init(state := input_state; salt := input_salt; salt_len := input_salt_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha256.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eafab61bc37c5fac"></a>
## `crypto_kdf_hkdf_sha256_extract_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_kdf_hkdf_sha256_state *` | Параметр исходного C-объявления. |
| `ikm` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ikm_len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha256_extract_update ( crypto_kdf_hkdf_sha256_state * state , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_extract_update(state := input_state; ikm := input_ikm; ikm_len := input_ikm_len)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_431bfc436726991f"></a>
## `crypto_kdf_hkdf_sha256_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prk` | `unsigned char [ crypto_kdf_hkdf_sha256_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_kdf_hkdf_sha256_keygen ( unsigned char prk [ crypto_kdf_hkdf_sha256_KEYBYTES ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha256_keygen(prk := input_prk)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha512.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81291d6bfcce8a79"></a>
## `crypto_kdf_hkdf_sha512_expand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `out_len` | `size_t` | Параметр исходного C-объявления. |
| `ctx` | `const char *` | Параметр исходного C-объявления. |
| `ctx_len` | `size_t` | Параметр исходного C-объявления. |
| `prk` | `const unsigned char [ crypto_kdf_hkdf_sha512_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_expand ( unsigned char * out , size_t out_len , const char * ctx , size_t ctx_len , const unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_expand(out := input_out; out_len := input_out_len; ctx := input_ctx; ctx_len := input_ctx_len; prk := input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f291b5b86eade9f6"></a>
## `crypto_kdf_hkdf_sha512_extract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prk` | `unsigned char [ crypto_kdf_hkdf_sha512_KEYBYTES ]` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char *` | Параметр исходного C-объявления. |
| `salt_len` | `size_t` | Параметр исходного C-объявления. |
| `ikm` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ikm_len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract ( unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] , const unsigned char * salt , size_t salt_len , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract(prk := input_prk; salt := input_salt; salt_len := input_salt_len; ikm := input_ikm; ikm_len := input_ikm_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a1a650d1b46a55c"></a>
## `crypto_kdf_hkdf_sha512_extract_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_kdf_hkdf_sha512_state *` | Параметр исходного C-объявления. |
| `prk` | `unsigned char [ crypto_kdf_hkdf_sha512_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_final ( crypto_kdf_hkdf_sha512_state * state , unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract_final(state := input_state; prk := input_prk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47fa46365d384b3f"></a>
## `crypto_kdf_hkdf_sha512_extract_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_kdf_hkdf_sha512_state *` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char *` | Параметр исходного C-объявления. |
| `salt_len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_init ( crypto_kdf_hkdf_sha512_state * state , const unsigned char * salt , size_t salt_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract_init(state := input_state; salt := input_salt; salt_len := input_salt_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kdf_hkdf_sha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c17e54670902303"></a>
## `crypto_kdf_hkdf_sha512_extract_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_kdf_hkdf_sha512_state *` | Параметр исходного C-объявления. |
| `ikm` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ikm_len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kdf_hkdf_sha512_extract_update ( crypto_kdf_hkdf_sha512_state * state , const unsigned char * ikm , size_t ikm_len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_extract_update(state := input_state; ikm := input_ikm; ikm_len := input_ikm_len)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf_hkdf_sha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d44998fee53d5486"></a>
## `crypto_kdf_hkdf_sha512_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prk` | `unsigned char [ crypto_kdf_hkdf_sha512_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_kdf_hkdf_sha512_keygen ( unsigned char prk [ crypto_kdf_hkdf_sha512_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_hkdf_sha512_keygen(prk := input_prk)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kdf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d93ab2862c3b5409"></a>
## `crypto_kdf_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_kdf_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_kdf_keygen ( unsigned char k [ crypto_kdf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kdf_keygen(k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_ciphertextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf7dc0358fbc897f"></a>
## `crypto_kem_dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ss` | `unsigned char *` | Параметр исходного C-объявления. |
| `ct` | `const unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_dec ( unsigned char * ss , const unsigned char * ct , const unsigned char * sk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_dec(ss := input_ss; ct := input_ct; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ce5feaa4a4b782f"></a>
## `crypto_kem_enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ct` | `unsigned char *` | Параметр исходного C-объявления. |
| `ss` | `unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_enc ( unsigned char * ct , unsigned char * ss , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_enc(ct := input_ct; ss := input_ss; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5de46926a51e1e7f"></a>
## `crypto_kem_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_keypair(pk := input_pk; sk := input_sk)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_mlkem768_ciphertextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_mlkem768.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a6c23682ed7acc3"></a>
## `crypto_kem_mlkem768_dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ss` | `unsigned char [ crypto_kem_mlkem768_SHAREDSECRETBYTES ]` | Параметр исходного C-объявления. |
| `ct` | `const unsigned char [ crypto_kem_mlkem768_CIPHERTEXTBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char [ crypto_kem_mlkem768_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_dec ( unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , const unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_mlkem768_dec(ss := input_ss; ct := input_ct; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73cc8b943eab5831"></a>
## `crypto_kem_mlkem768_enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ct` | `unsigned char [ crypto_kem_mlkem768_CIPHERTEXTBYTES ]` | Параметр исходного C-объявления. |
| `ss` | `unsigned char [ crypto_kem_mlkem768_SHAREDSECRETBYTES ]` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char [ crypto_kem_mlkem768_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_enc ( unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_mlkem768_enc(ct := input_ct; ss := input_ss; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_103a5f7c66edaf53"></a>
## `crypto_kem_mlkem768_enc_deterministic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ct` | `unsigned char [ crypto_kem_mlkem768_CIPHERTEXTBYTES ]` | Параметр исходного C-объявления. |
| `ss` | `unsigned char [ crypto_kem_mlkem768_SHAREDSECRETBYTES ]` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char [ crypto_kem_mlkem768_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char [ 32 ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_enc_deterministic ( unsigned char ct [ crypto_kem_mlkem768_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_mlkem768_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , const unsigned char seed [ 32 ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_mlkem768_enc_deterministic(ct := input_ct; ss := input_ss; pk := input_pk; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_mlkem768.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fdce1470adf3ae8"></a>
## `crypto_kem_mlkem768_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char [ crypto_kem_mlkem768_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `unsigned char [ crypto_kem_mlkem768_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_keypair ( unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_mlkem768_keypair(pk := input_pk; sk := input_sk)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_mlkem768_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_mlkem768.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f34c612a1c149b22"></a>
## `crypto_kem_mlkem768_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char [ crypto_kem_mlkem768_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `unsigned char [ crypto_kem_mlkem768_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char [ crypto_kem_mlkem768_SEEDBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_mlkem768_seed_keypair ( unsigned char pk [ crypto_kem_mlkem768_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_mlkem768_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kem_mlkem768_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_mlkem768_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b8e12107d1e6f3b"></a>
## `crypto_kem_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_ciphertextbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e249b994dbd2e30a"></a>
## `crypto_kem_xwing_dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ss` | `unsigned char [ crypto_kem_xwing_SHAREDSECRETBYTES ]` | Параметр исходного C-объявления. |
| `ct` | `const unsigned char [ crypto_kem_xwing_CIPHERTEXTBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char [ crypto_kem_xwing_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_xwing_dec ( unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , const unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_dec(ss := input_ss; ct := input_ct; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c14754f4454be148"></a>
## `crypto_kem_xwing_enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ct` | `unsigned char [ crypto_kem_xwing_CIPHERTEXTBYTES ]` | Параметр исходного C-объявления. |
| `ss` | `unsigned char [ crypto_kem_xwing_SHAREDSECRETBYTES ]` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char [ crypto_kem_xwing_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_xwing_enc ( unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_enc(ct := input_ct; ss := input_ss; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_083a3b5cf25a3772"></a>
## `crypto_kem_xwing_enc_deterministic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ct` | `unsigned char [ crypto_kem_xwing_CIPHERTEXTBYTES ]` | Параметр исходного C-объявления. |
| `ss` | `unsigned char [ crypto_kem_xwing_SHAREDSECRETBYTES ]` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char [ crypto_kem_xwing_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char [ 64 ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_xwing_enc_deterministic ( unsigned char ct [ crypto_kem_xwing_CIPHERTEXTBYTES ] , unsigned char ss [ crypto_kem_xwing_SHAREDSECRETBYTES ] , const unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , const unsigned char seed [ 64 ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_enc_deterministic(ct := input_ct; ss := input_ss; pk := input_pk; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kem_xwing.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_955b1af980cf9e49"></a>
## `crypto_kem_xwing_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char [ crypto_kem_xwing_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `unsigned char [ crypto_kem_xwing_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_xwing_keypair ( unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_keypair(pk := input_pk; sk := input_sk)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c44e11a3866f420b"></a>
## `crypto_kem_xwing_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char [ crypto_kem_xwing_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `unsigned char [ crypto_kem_xwing_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char [ crypto_kem_xwing_SEEDBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kem_xwing_seed_keypair ( unsigned char pk [ crypto_kem_xwing_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kem_xwing_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kem_xwing_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kem_xwing_sharedsecretbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kem_xwing.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71772a08077e8b9b"></a>
## `crypto_kx_client_session_keys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rx` | `unsigned char [ crypto_kx_SESSIONKEYBYTES ]` | Параметр исходного C-объявления. |
| `tx` | `unsigned char [ crypto_kx_SESSIONKEYBYTES ]` | Параметр исходного C-объявления. |
| `client_pk` | `const unsigned char [ crypto_kx_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `client_sk` | `const unsigned char [ crypto_kx_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |
| `server_pk` | `const unsigned char [ crypto_kx_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kx_client_session_keys ( unsigned char rx [ crypto_kx_SESSIONKEYBYTES ] , unsigned char tx [ crypto_kx_SESSIONKEYBYTES ] , const unsigned char client_pk [ crypto_kx_PUBLICKEYBYTES ] , const unsigned char client_sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char server_pk [ crypto_kx_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kx_client_session_keys(rx := input_rx; tx := input_tx; client_pk := input_client_pk; client_sk := input_client_sk; server_pk := input_server_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_kx.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d50767ae7769312"></a>
## `crypto_kx_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char [ crypto_kx_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `unsigned char [ crypto_kx_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kx_keypair ( unsigned char pk [ crypto_kx_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kx_SECRETKEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kx_keypair(pk := input_pk; sk := input_sk)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kx_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea00f13feea4d622"></a>
## `crypto_kx_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char [ crypto_kx_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `sk` | `unsigned char [ crypto_kx_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char [ crypto_kx_SEEDBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kx_seed_keypair ( unsigned char pk [ crypto_kx_PUBLICKEYBYTES ] , unsigned char sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char seed [ crypto_kx_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kx_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kx_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfdebc6301b469e8"></a>
## `crypto_kx_server_session_keys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rx` | `unsigned char [ crypto_kx_SESSIONKEYBYTES ]` | Параметр исходного C-объявления. |
| `tx` | `unsigned char [ crypto_kx_SESSIONKEYBYTES ]` | Параметр исходного C-объявления. |
| `server_pk` | `const unsigned char [ crypto_kx_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |
| `server_sk` | `const unsigned char [ crypto_kx_SECRETKEYBYTES ]` | Параметр исходного C-объявления. |
| `client_pk` | `const unsigned char [ crypto_kx_PUBLICKEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_kx_server_session_keys ( unsigned char rx [ crypto_kx_SESSIONKEYBYTES ] , unsigned char tx [ crypto_kx_SESSIONKEYBYTES ] , const unsigned char server_pk [ crypto_kx_PUBLICKEYBYTES ] , const unsigned char server_sk [ crypto_kx_SECRETKEYBYTES ] , const unsigned char client_pk [ crypto_kx_PUBLICKEYBYTES ] ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kx_server_session_keys(rx := input_rx; tx := input_tx; server_pk := input_server_pk; server_sk := input_server_sk; client_pk := input_client_pk)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_kx_sessionkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_kx.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kx.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e0a08d902c238b9"></a>
## `crypto_onetimeauth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a742400fb68cc48"></a>
## `crypto_onetimeauth_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32d7ceed00ce6a7d"></a>
## `crypto_onetimeauth_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_onetimeauth_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_final ( crypto_onetimeauth_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6461aa8bc98b8aa"></a>
## `crypto_onetimeauth_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_onetimeauth_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_init ( crypto_onetimeauth_state * state , const unsigned char * key ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_init(state := input_state; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31b504a35716f19b"></a>
## `crypto_onetimeauth_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70e827b411095391"></a>
## `crypto_onetimeauth_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_onetimeauth_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_onetimeauth_keygen ( unsigned char k [ crypto_onetimeauth_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fba656353272e5c"></a>
## `crypto_onetimeauth_poly1305`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ac714b5a1391fe1"></a>
## `crypto_onetimeauth_poly1305_bytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_bytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth_poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a32bbdb92e5f34a"></a>
## `crypto_onetimeauth_poly1305_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_onetimeauth_poly1305_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_final ( crypto_onetimeauth_poly1305_state * state , unsigned char * out ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_final(state := input_state; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33704822936188a7"></a>
## `crypto_onetimeauth_poly1305_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_onetimeauth_poly1305_state *` | Параметр исходного C-объявления. |
| `key` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_init ( crypto_onetimeauth_poly1305_state * state , const unsigned char * key ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_init(state := input_state; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46921b4e2afd74a5"></a>
## `crypto_onetimeauth_poly1305_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth_poly1305.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25cf44e617415305"></a>
## `crypto_onetimeauth_poly1305_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_onetimeauth_poly1305_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_onetimeauth_poly1305_keygen ( unsigned char k [ crypto_onetimeauth_poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a10a8278da76c41"></a>
## `crypto_onetimeauth_poly1305_statebytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_onetimeauth_poly1305_statebytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth_poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a68eb2f1f134d535"></a>
## `crypto_onetimeauth_poly1305_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_onetimeauth_poly1305_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_update ( crypto_onetimeauth_poly1305_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55b5aa61e2facc05"></a>
## `crypto_onetimeauth_poly1305_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `const unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_poly1305_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_poly1305_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth_poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96d99ddd863829df"></a>
## `crypto_onetimeauth_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_onetimeauth_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_onetimeauth.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19ad26f4909f76bb"></a>
## `crypto_onetimeauth_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_onetimeauth_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_update ( crypto_onetimeauth_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d7a4634071b7538"></a>
## `crypto_onetimeauth_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `const unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_onetimeauth_verify ( const unsigned char * h , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_onetimeauth_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_onetimeauth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e0d22a24ca60e8b"></a>
## `crypto_pwhash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char * const` | Параметр исходного C-объявления. |
| `outlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char * const` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |
| `alg` | `int` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

С помощью этой function не забудьте сохранить все parameter, включая идентификатор алгоритма, чтобы получить детерминированный результат. Определения crypto_pwhash_*, включая crypto_pwhash_ALG_DEFAULT, могут измениться.

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_alg_default()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b3b04342955c580"></a>
## `crypto_pwhash_argon2i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char * const` | Параметр исходного C-объявления. |
| `outlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char * const` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |
| `alg` | `int` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2i(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e45c94511910ca69"></a>
## `crypto_pwhash_argon2i_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `char [ crypto_pwhash_argon2i_STRBYTES ]` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i_str ( char out [ crypto_pwhash_argon2i_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2i.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_554bb3b02d59ee3e"></a>
## `crypto_pwhash_argon2i_str_needs_rehash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2i.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da1133c3298e42ef"></a>
## `crypto_pwhash_argon2i_str_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2i_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2i_strprefix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2i.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5fee9e0711941ec0"></a>
## `crypto_pwhash_argon2id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char * const` | Параметр исходного C-объявления. |
| `outlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char * const` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |
| `alg` | `int` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2id(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_argon2id.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_092e8b9e2219a0a2"></a>
## `crypto_pwhash_argon2id_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `char [ crypto_pwhash_argon2id_STRBYTES ]` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id_str ( char out [ crypto_pwhash_argon2id_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2id.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_823c81712694244a"></a>
## `crypto_pwhash_argon2id_str_needs_rehash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_argon2id.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e429f4ff4397af81"></a>
## `crypto_pwhash_argon2id_str_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_argon2id_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_argon2id_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09add31a8de09e8d"></a>
## `crypto_pwhash_scryptsalsa208sha256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char * const` | Параметр исходного C-объявления. |
| `outlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `salt` | `const unsigned char * const` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256 ( unsigned char * const out , unsigned long long outlen , const char * const passwd , unsigned long long passwdlen , const unsigned char * const salt , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63fb6d1ef35a9559"></a>
## `crypto_pwhash_scryptsalsa208sha256_ll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `passwd` | `const uint8_t *` | Параметр исходного C-объявления. |
| `passwdlen` | `size_t` | Параметр исходного C-объявления. |
| `salt` | `const uint8_t *` | Параметр исходного C-объявления. |
| `saltlen` | `size_t` | Параметр исходного C-объявления. |
| `N` | `uint64_t` | Параметр исходного C-объявления. |
| `r` | `uint32_t` | Параметр исходного C-объявления. |
| `p` | `uint32_t` | Параметр исходного C-объявления. |
| `buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `buflen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_ll ( const uint8_t * passwd , size_t passwdlen , const uint8_t * salt , size_t saltlen , uint64_t N , uint32_t r , uint32_t p , uint8_t * buf , size_t buflen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_ll(passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; saltlen := input_saltlen; N := input_N; r := input_r; p := input_p; buf := input_buf; buflen := input_buflen)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_saltbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59713471c680310c"></a>
## `crypto_pwhash_scryptsalsa208sha256_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `char [ crypto_pwhash_scryptsalsa208sha256_STRBYTES ]` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str ( char out [ crypto_pwhash_scryptsalsa208sha256_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf0c4b208d0812ef"></a>
## `crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5563b58084b3cc2a"></a>
## `crypto_pwhash_scryptsalsa208sha256_str_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_scryptsalsa208sha256_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strprefix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash_scryptsalsa208sha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa4a2d7eb34af807"></a>
## `crypto_pwhash_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `char [ crypto_pwhash_STRBYTES ]` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_str ( char out [ crypto_pwhash_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Выходная string уже содержит все необходимые parameter, включая идентификатор алгоритма. string — это все, что необходимо сохранить для проверки пароля.

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L110) · [crypto_pwhash.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L116)


<a id="method-capi_c3d97821a6b58b39"></a>
## `crypto_pwhash_str_alg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `char [ crypto_pwhash_STRBYTES ]` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |
| `alg` | `int` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_str_alg ( char out [ crypto_pwhash_STRBYTES ] , const char * const passwd , unsigned long long passwdlen , unsigned long long opslimit , size_t memlimit , int alg ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_str_alg(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5450c06c674d3172"></a>
## `crypto_pwhash_str_needs_rehash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `opslimit` | `unsigned long long` | Параметр исходного C-объявления. |
| `memlimit` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_str_needs_rehash ( const char * str , unsigned long long opslimit , size_t memlimit ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_pwhash.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ecd6e766b26d4b4"></a>
## `crypto_pwhash_str_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `passwd` | `const char * const` | Параметр исходного C-объявления. |
| `passwdlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_pwhash_str_verify ( const char * str , const char * const passwd , unsigned long long passwdlen ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_pwhash_strprefix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_pwhash.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c4ccb01e98572c3"></a>
## `crypto_scalarmult`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult(q := input_q; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L29) · [crypto_scalarmult.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L38)


<a id="method-capi_4dbe1b778c7fc29e"></a>
## `crypto_scalarmult_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_base(q := input_q; n := input_n)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81ff33abd79bf195"></a>
## `crypto_scalarmult_curve25519`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_curve25519 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_curve25519(q := input_q; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_curve25519.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L20) · [crypto_scalarmult_curve25519.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L29)


<a id="method-capi_906ae1f67710f387"></a>
## `crypto_scalarmult_curve25519_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_curve25519_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_curve25519_base(q := input_q; n := input_n)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_curve25519_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_curve25519.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_curve25519.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8be56e6988ce8d9"></a>
## `crypto_scalarmult_ed25519`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519(q := input_q; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L21) · [crypto_scalarmult_ed25519.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L30)


<a id="method-capi_b524a891e1e09077"></a>
## `crypto_scalarmult_ed25519_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_base(q := input_q; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8893937c329d29f"></a>
## `crypto_scalarmult_ed25519_base_noclamp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519_base_noclamp ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_base_noclamp(q := input_q; n := input_n)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult_ed25519.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_173817948c980ff9"></a>
## `crypto_scalarmult_ed25519_noclamp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_ed25519_noclamp ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_ed25519_noclamp(q := input_q; n := input_n; p := input_p)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb11abe146ab3a3b"></a>
## `crypto_scalarmult_ristretto255`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `p` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_ristretto255 ( unsigned char * q , const unsigned char * n , const unsigned char * p ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

Примечание. Не используйте результат этой function непосредственно для key exchange.

Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

Или, если это не вариант, вместо этого используйте crypto_kx() API .

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_ristretto255(q := input_q; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_scalarmult_ristretto255.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L21) · [crypto_scalarmult_ristretto255.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ristretto255.h#L30)


<a id="method-capi_6b794fc5e2f7d5ea"></a>
## `crypto_scalarmult_ristretto255_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `unsigned char *` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_scalarmult_ristretto255_base ( unsigned char * q , const unsigned char * n ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_ristretto255_base(q := input_q; n := input_n)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_scalarmult_scalarbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_scalarmult.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f10e1bec0a0c406"></a>
## `crypto_secretbox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1c42a2e6bfe928e"></a>
## `crypto_secretbox_boxzerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_boxzerobytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_boxzerobytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f76ba4d2ebabf72a"></a>
## `crypto_secretbox_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_detached(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec4583545c41e0fe"></a>
## `crypto_secretbox_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_easy(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e3c943d64ee5de6"></a>
## `crypto_secretbox_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e5f28845d38ea58"></a>
## `crypto_secretbox_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_secretbox_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_secretbox_keygen ( unsigned char k [ crypto_secretbox_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_892145b3988c65f1"></a>
## `crypto_secretbox_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1889b68b0fbca317"></a>
## `crypto_secretbox_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_open(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f91ce49971552f1"></a>
## `crypto_secretbox_open_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_open_detached(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac9f204d57e340d5"></a>
## `crypto_secretbox_open_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_open_easy(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_443ecbd2bfb9e203"></a>
## `crypto_secretbox_primitive`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT const char * crypto_secretbox_primitive ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90adee2b03990c5b"></a>
## `crypto_secretbox_xchacha20poly1305_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_detached ( unsigned char * c , unsigned char * mac , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 2 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_detached(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acbaf4d945e6004a"></a>
## `crypto_secretbox_xchacha20poly1305_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_easy ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_easy(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec2818a1186acc56"></a>
## `crypto_secretbox_xchacha20poly1305_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xchacha20poly1305_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xchacha20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c378a6708ba4044e"></a>
## `crypto_secretbox_xchacha20poly1305_open_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mac` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_open_detached ( unsigned char * m , const unsigned char * c , const unsigned char * mac , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 3 , 5 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_detached(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b91931ceab6b49a"></a>
## `crypto_secretbox_xchacha20poly1305_open_easy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_xchacha20poly1305_open_easy ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_easy(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xchacha20poly1305.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04f9902e451073bc"></a>
## `crypto_secretbox_xsalsa20poly1305`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_xsalsa20poly1305 ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xsalsa20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a00a65d01672793"></a>
## `crypto_secretbox_xsalsa20poly1305_boxzerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_boxzerobytes ( void )
```

-- Интерфейс совместимости с NaCl ; Требует заполнения -

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d1155d5b06310e4"></a>
## `crypto_secretbox_xsalsa20poly1305_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_secretbox_xsalsa20poly1305_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_secretbox_xsalsa20poly1305_keygen ( unsigned char k [ crypto_secretbox_xsalsa20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xsalsa20poly1305.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6290ff64d5d84300"></a>
## `crypto_secretbox_xsalsa20poly1305_macbytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_macbytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretbox_xsalsa20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df53f2eedb95e476"></a>
## `crypto_secretbox_xsalsa20poly1305_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretbox_xsalsa20poly1305_open ( unsigned char * m , const unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 2 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretbox_xsalsa20poly1305_open(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretbox_xsalsa20poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21db877a58a73f53"></a>
## `crypto_secretbox_xsalsa20poly1305_zerobytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_secretbox_xsalsa20poly1305_zerobytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53d0f60891f050ae"></a>
## `crypto_secretstream_xchacha20poly1305_init_pull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_secretstream_xchacha20poly1305_state *` | Параметр исходного C-объявления. |
| `header` | `const unsigned char [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_secretstream_xchacha20poly1305_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_init_pull ( crypto_secretstream_xchacha20poly1305_state * state , const unsigned char header [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ] , const unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_pull(state := input_state; header := input_header; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b64db7543d27a40d"></a>
## `crypto_secretstream_xchacha20poly1305_init_push`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_secretstream_xchacha20poly1305_state *` | Параметр исходного C-объявления. |
| `header` | `unsigned char [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ]` | Параметр исходного C-объявления. |
| `k` | `const unsigned char [ crypto_secretstream_xchacha20poly1305_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_init_push ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char header [ crypto_secretstream_xchacha20poly1305_HEADERBYTES ] , const unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_push(state := input_state; header := input_header; k := input_k)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7e41a104bdb9b2b"></a>
## `crypto_secretstream_xchacha20poly1305_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_secretstream_xchacha20poly1305_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_secretstream_xchacha20poly1305_keygen ( unsigned char k [ crypto_secretstream_xchacha20poly1305_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_keygen(k := input_k)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_152e09fea7aeacef"></a>
## `crypto_secretstream_xchacha20poly1305_pull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_secretstream_xchacha20poly1305_state *` | Параметр исходного C-объявления. |
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `tag_p` | `unsigned char *` | Параметр исходного C-объявления. |
| `c` | `const unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_pull ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char * m , unsigned long long * mlen_p , unsigned char * tag_p , const unsigned char * c , unsigned long long clen , const unsigned char * ad , unsigned long long adlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_pull(state := input_state; m := input_m; mlen_p := input_mlen_p; tag_p := input_tag_p; c := input_c; clen := input_clen; ad := input_ad; adlen := input_adlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b24ee97ff44b32cc"></a>
## `crypto_secretstream_xchacha20poly1305_push`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_secretstream_xchacha20poly1305_state *` | Параметр исходного C-объявления. |
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `ad` | `const unsigned char *` | Параметр исходного C-объявления. |
| `adlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `tag` | `unsigned char` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_secretstream_xchacha20poly1305_push ( crypto_secretstream_xchacha20poly1305_state * state , unsigned char * c , unsigned long long * clen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * ad , unsigned long long adlen , unsigned char tag ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_push(state := input_state; c := input_c; clen_p := input_clen_p; m := input_m; mlen := input_mlen; ad := input_ad; adlen := input_adlen; tag := input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_secretstream_xchacha20poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca372a9e9888eb6f"></a>
## `crypto_secretstream_xchacha20poly1305_rekey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_secretstream_xchacha20poly1305_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_secretstream_xchacha20poly1305_rekey ( crypto_secretstream_xchacha20poly1305_state * state )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_rekey(state := input_state)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_secretstream_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1382e5ff597851f8"></a>
## `crypto_shorthash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_shorthash ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94ae35f17f5baa62"></a>
## `crypto_shorthash_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_shorthash_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_shorthash_keygen ( unsigned char k [ crypto_shorthash_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash_keygen(k := input_k)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bb7ee347a69aeee"></a>
## `crypto_shorthash_siphash24`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_shorthash_siphash24 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash_siphash24(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash_siphash24_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash_siphash24.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b01501328ec63eb3"></a>
## `crypto_shorthash_siphashx24`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_shorthash_siphashx24 ( unsigned char * out , const unsigned char * in , unsigned long long inlen , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash_siphashx24(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_shorthash_siphashx24_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_shorthash_siphash24.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf6466e23bdff68b"></a>
## `crypto_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sm` | `unsigned char *` | Параметр исходного C-объявления. |
| `smlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign(sm := input_sm; smlen_p := input_smlen_p; m := input_m; mlen := input_mlen; sk := input_sk)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62635e0dd688d303"></a>
## `crypto_sign_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sig` | `unsigned char *` | Параметр исходного C-объявления. |
| `siglen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_detached ( unsigned char * sig , unsigned long long * siglen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_detached(sig := input_sig; siglen_p := input_siglen_p; m := input_m; mlen := input_mlen; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_afb45f8c4158ed9d"></a>
## `crypto_sign_ed25519`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sm` | `unsigned char *` | Параметр исходного C-объявления. |
| `smlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519 ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519(sm := input_sm; smlen_p := input_smlen_p; m := input_m; mlen := input_mlen; sk := input_sk)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4242ee3164ed2ec"></a>
## `crypto_sign_ed25519_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sig` | `unsigned char *` | Параметр исходного C-объявления. |
| `siglen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_detached ( unsigned char * sig , unsigned long long * siglen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_detached(sig := input_sig; siglen_p := input_siglen_p; m := input_m; mlen := input_mlen; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_453ab15a2dc30db0"></a>
## `crypto_sign_ed25519_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_keypair(pk := input_pk; sk := input_sk)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98819c66a57a5d7d"></a>
## `crypto_sign_ed25519_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `sm` | `const unsigned char *` | Параметр исходного C-объявления. |
| `smlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_open(m := input_m; mlen_p := input_mlen_p; sm := input_sm; smlen := input_smlen; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67897461798d4aa7"></a>
## `crypto_sign_ed25519_pk_to_curve25519`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `curve25519_pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `ed25519_pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_pk_to_curve25519 ( unsigned char * curve25519_pk , const unsigned char * ed25519_pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_pk_to_curve25519(curve25519_pk := input_curve25519_pk; ed25519_pk := input_ed25519_pk)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a66c83e5362cc0e"></a>
## `crypto_sign_ed25519_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56d8d936ef8e13f7"></a>
## `crypto_sign_ed25519_sk_to_curve25519`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `curve25519_sk` | `unsigned char *` | Параметр исходного C-объявления. |
| `ed25519_sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_sk_to_curve25519 ( unsigned char * curve25519_sk , const unsigned char * ed25519_sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_sk_to_curve25519(curve25519_sk := input_curve25519_sk; ed25519_sk := input_ed25519_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0425c29ebd86f96"></a>
## `crypto_sign_ed25519_sk_to_pk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_sk_to_pk ( unsigned char * pk , const unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_sk_to_pk(pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18ded24660b15fb5"></a>
## `crypto_sign_ed25519_sk_to_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_sk_to_seed ( unsigned char * seed , const unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_sk_to_seed(seed := input_seed; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0787149371a62cf"></a>
## `crypto_sign_ed25519_verify_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sig` | `const unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519_verify_detached ( const unsigned char * sig , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519_verify_detached(sig := input_sig; m := input_m; mlen := input_mlen; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e28b01c0acb6ee09"></a>
## `crypto_sign_ed25519ph_final_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_ed25519ph_state *` | Параметр исходного C-объявления. |
| `sig` | `unsigned char *` | Параметр исходного C-объявления. |
| `siglen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_final_create ( crypto_sign_ed25519ph_state * state , unsigned char * sig , unsigned long long * siglen_p , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 2 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_final_create(state := input_state; sig := input_sig; siglen_p := input_siglen_p; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30034df8d6261474"></a>
## `crypto_sign_ed25519ph_final_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_ed25519ph_state *` | Параметр исходного C-объявления. |
| `sig` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_final_verify ( crypto_sign_ed25519ph_state * state , const unsigned char * sig , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_final_verify(state := input_state; sig := input_sig; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a7161a5250e1262"></a>
## `crypto_sign_ed25519ph_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_ed25519ph_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_init ( crypto_sign_ed25519ph_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_init(state := input_state)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign_ed25519.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbde8dc087dfe443"></a>
## `crypto_sign_ed25519ph_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_ed25519ph_state *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_ed25519ph_update ( crypto_sign_ed25519ph_state * state , const unsigned char * m , unsigned long long mlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_ed25519ph_update(state := input_state; m := input_m; mlen := input_mlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_ed25519.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd9152bd04129abf"></a>
## `crypto_sign_edwards25519sha512batch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sm` | `unsigned char *` | Параметр исходного C-объявления. |
| `smlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_edwards25519sha512batch ( unsigned char * sm , unsigned long long * smlen_p , const unsigned char * m , unsigned long long mlen , const unsigned char * sk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 1 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_edwards25519sha512batch(sm := input_sm; smlen_p := input_smlen_p; m := input_m; mlen := input_mlen; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_edwards25519sha512batch.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_809d4cb687597562"></a>
## `crypto_sign_edwards25519sha512batch_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_edwards25519sha512batch_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_edwards25519sha512batch_keypair(pk := input_pk; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [obsolete.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_sign/ed25519/ref10/obsolete.c#L13) · [crypto_sign_edwards25519sha512batch.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L47)


<a id="method-capi_067601e59ab7bcf8"></a>
## `crypto_sign_edwards25519sha512batch_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `sm` | `const unsigned char *` | Параметр исходного C-объявления. |
| `smlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_edwards25519sha512batch_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_edwards25519sha512batch_open(m := input_m; mlen_p := input_mlen_p; sm := input_sm; smlen := input_smlen; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign_edwards25519sha512batch.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c811036db2bdf5d0"></a>
## `crypto_sign_final_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_state *` | Параметр исходного C-объявления. |
| `sig` | `unsigned char *` | Параметр исходного C-объявления. |
| `siglen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `sk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_final_create ( crypto_sign_state * state , unsigned char * sig , unsigned long long * siglen_p , const unsigned char * sk ) __attribute__ ( ( nonnull ( 1 , 2 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_final_create(state := input_state; sig := input_sig; siglen_p := input_siglen_p; sk := input_sk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acab75be5cc25759"></a>
## `crypto_sign_final_verify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_state *` | Параметр исходного C-объявления. |
| `sig` | `const unsigned char *` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_final_verify ( crypto_sign_state * state , const unsigned char * sig , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_final_verify(state := input_state; sig := input_sig; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d47244f4a9a9459c"></a>
## `crypto_sign_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_init ( crypto_sign_state * state )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec4aa024b096adb7"></a>
## `crypto_sign_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_keypair ( unsigned char * pk , unsigned char * sk ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_keypair(pk := input_pk; sk := input_sk)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_messagebytes_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f2eec9bf3d88508"></a>
## `crypto_sign_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `unsigned char *` | Параметр исходного C-объявления. |
| `mlen_p` | `unsigned long long *` | Параметр исходного C-объявления. |
| `sm` | `const unsigned char *` | Параметр исходного C-объявления. |
| `smlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_open ( unsigned char * m , unsigned long long * mlen_p , const unsigned char * sm , unsigned long long smlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 3 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_open(m := input_m; mlen_p := input_mlen_p; sm := input_sm; smlen := input_smlen; pk := input_pk)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_secretkeybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e08f7d33e339091"></a>
## `crypto_sign_seed_keypair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pk` | `unsigned char *` | Параметр исходного C-объявления. |
| `sk` | `unsigned char *` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_seed_keypair ( unsigned char * pk , unsigned char * sk , const unsigned char * seed ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_sign.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0baf56c99e9c5675"></a>
## `crypto_sign_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_sign_state *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_update ( crypto_sign_state * state , const unsigned char * m , unsigned long long mlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_update(state := input_state; m := input_m; mlen := input_mlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_070adc1cf1742d75"></a>
## `crypto_sign_verify_detached`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sig` | `const unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `pk` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_sign_verify_detached ( const unsigned char * sig , const unsigned char * m , unsigned long long mlen , const unsigned char * pk ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ( 1 , 4 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_sign_verify_detached(sig := input_sig; m := input_m; mlen := input_mlen; pk := input_pk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_sign.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e96bfbf04d6e3d84"></a>
## `crypto_stream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc64b56d7f4d306c"></a>
## `crypto_stream_chacha20`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_chacha20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

ChaCha20 с одноразовым номером 64 и счетчиком 64, как это было изначально задумано.

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L35) · [crypto_stream_chacha20.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L38)


<a id="method-capi_d7242f529a0e2c55"></a>
## `crypto_stream_chacha20_ietf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_ietf ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04fb3d65982a0ea6"></a>
## `crypto_stream_chacha20_ietf_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_keybytes ( void )
```

ChaCha20 с одноразовым номером 96 и счетчиком 32 (IETF)

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L59) · [crypto_stream_chacha20.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L63)


<a id="method-capi_f2bc6d32c93487a0"></a>
## `crypto_stream_chacha20_ietf_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_chacha20_ietf_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_chacha20_ietf_keygen ( unsigned char k [ crypto_stream_chacha20_ietf_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9e237a2e9300137"></a>
## `crypto_stream_chacha20_ietf_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_ietf_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f2c83ecd18380a7"></a>
## `crypto_stream_chacha20_ietf_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_ietf_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6855d3d0f9239fd2"></a>
## `crypto_stream_chacha20_ietf_xor_ic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ic` | `uint32_t` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_ietf_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint32_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_ietf_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bdc39adb65838817"></a>
## `crypto_stream_chacha20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c603cdfcc8b93a8"></a>
## `crypto_stream_chacha20_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_chacha20_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_chacha20_keygen ( unsigned char k [ crypto_stream_chacha20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f98c8ae0ce2057c"></a>
## `crypto_stream_chacha20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_chacha20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_chacha20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a6dce278186bbe7"></a>
## `crypto_stream_chacha20_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08cd364944ae1414"></a>
## `crypto_stream_chacha20_xor_ic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ic` | `uint64_t` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_chacha20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_chacha20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_chacha20.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_chacha20.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f293857cdcc5cce1"></a>
## `crypto_stream_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56570987913717a4"></a>
## `crypto_stream_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_keygen ( unsigned char k [ crypto_stream_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d05b46461c71c201"></a>
## `crypto_stream_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_primitive()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c2e3e83075b992a"></a>
## `crypto_stream_salsa20`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_salsa20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa20(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72b7f4ea5564347c"></a>
## `crypto_stream_salsa2012`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_salsa2012 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

версия 20140420 DJ Bernstein Общественное достояние.

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa2012(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stream_salsa2012_ref.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa2012/ref/stream_salsa2012_ref.c#L1) · [crypto_stream_salsa2012.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L35)


<a id="method-capi_e9ce3af841caef74"></a>
## `crypto_stream_salsa2012_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa2012_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa2012_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa2012.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b261ded5f138e606"></a>
## `crypto_stream_salsa2012_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_salsa2012_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_salsa2012_keygen ( unsigned char k [ crypto_stream_salsa2012_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa2012_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa2012.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e12a0172e22f536"></a>
## `crypto_stream_salsa2012_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa2012_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa2012_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa2012.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b157686558d233bc"></a>
## `crypto_stream_salsa2012_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_salsa2012_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa2012_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa2012.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa2012.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7906d9610e000348"></a>
## `crypto_stream_salsa208`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_salsa208 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )
```

LCOV_EXCL_START

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa208(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stream_salsa208_ref.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/ref/stream_salsa208_ref.c#L13) · [crypto_stream_salsa208.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L38)


<a id="method-capi_47edd2f31d67d4c3"></a>
## `crypto_stream_salsa208_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa208_keybytes ( void ) __attribute__ ( ( deprecated ) )
```

LCOV_EXCL_START

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa208_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stream_salsa208.c:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_stream/salsa208/stream_salsa208.c#L4) · [crypto_stream_salsa208.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L24)


<a id="method-capi_4df8cba490295d0d"></a>
## `crypto_stream_salsa208_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_salsa208_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_salsa208_keygen ( unsigned char k [ crypto_stream_salsa208_KEYBYTES ] ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa208_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa208.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a155bdcc4d6a7146"></a>
## `crypto_stream_salsa208_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa208_messagebytes_max ( void ) __attribute__ ( ( deprecated ) )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa208_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa208.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99a03131d0fc3b0d"></a>
## `crypto_stream_salsa208_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_salsa208_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( deprecated ) ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa208_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa208.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa208.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61814b008aef9b96"></a>
## `crypto_stream_salsa20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb35c69ad7695ce3"></a>
## `crypto_stream_salsa20_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_salsa20_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_salsa20_keygen ( unsigned char k [ crypto_stream_salsa20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa20_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98d478dfe647e7f0"></a>
## `crypto_stream_salsa20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_salsa20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_salsa20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a258c60c035ea761"></a>
## `crypto_stream_salsa20_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_salsa20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aaf1bc3caad986ce"></a>
## `crypto_stream_salsa20_xor_ic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ic` | `uint64_t` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_salsa20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_salsa20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_salsa20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_salsa20.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ebc10ecdff6a2d8"></a>
## `crypto_stream_xchacha20`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_xchacha20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xchacha20(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7b7e64153d553da"></a>
## `crypto_stream_xchacha20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xchacha20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xchacha20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xchacha20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ceb4864399c58710"></a>
## `crypto_stream_xchacha20_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_xchacha20_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_xchacha20_keygen ( unsigned char k [ crypto_stream_xchacha20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xchacha20_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aea88c8a30be51ca"></a>
## `crypto_stream_xchacha20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xchacha20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xchacha20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xchacha20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_819352fda1fcf165"></a>
## `crypto_stream_xchacha20_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_xchacha20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xchacha20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20679c5c83c220a6"></a>
## `crypto_stream_xchacha20_xor_ic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ic` | `uint64_t` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_xchacha20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xchacha20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xchacha20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xchacha20.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6d2bf04cf9b6cf2"></a>
## `crypto_stream_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f66d96d5d562ffe9"></a>
## `crypto_stream_xsalsa20`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `clen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_xsalsa20 ( unsigned char * c , unsigned long long clen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xsalsa20(c := input_c; clen := input_clen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7e30a3b856fe0ed"></a>
## `crypto_stream_xsalsa20_keybytes`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xsalsa20_keybytes ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_keybytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xsalsa20.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_847fef1b6787e704"></a>
## `crypto_stream_xsalsa20_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `unsigned char [ crypto_stream_xsalsa20_KEYBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void crypto_stream_xsalsa20_keygen ( unsigned char k [ crypto_stream_xsalsa20_KEYBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_keygen(k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2c8a55e1e4e2557"></a>
## `crypto_stream_xsalsa20_messagebytes_max`

### Аргументы

Без аргументов.

```c
SODIUM_EXPORT size_t crypto_stream_xsalsa20_messagebytes_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_noncebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_stream_xsalsa20.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a347cd530edef59"></a>
## `crypto_stream_xsalsa20_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_xsalsa20_xor ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 5 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_xor(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0dbc69dc8e510604"></a>
## `crypto_stream_xsalsa20_xor_ic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `unsigned char *` | Параметр исходного C-объявления. |
| `m` | `const unsigned char *` | Параметр исходного C-объявления. |
| `mlen` | `unsigned long long` | Параметр исходного C-объявления. |
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `ic` | `uint64_t` | Параметр исходного C-объявления. |
| `k` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_stream_xsalsa20_xor_ic ( unsigned char * c , const unsigned char * m , unsigned long long mlen , const unsigned char * n , uint64_t ic , const unsigned char * k ) __attribute__ ( ( nonnull ( 1 , 4 , 6 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_stream_xsalsa20_xor_ic(c := input_c; m := input_m; mlen := input_mlen; n := input_n; ic := input_ic; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_stream_xsalsa20.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_stream_xsalsa20.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6c75ca8553a4d67"></a>
## `crypto_verify_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_verify_16 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_verify_16(x := input_x; y := input_y)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_verify_16_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_verify_16.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_16.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38bdeb86fed346cb"></a>
## `crypto_verify_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_verify_32 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_verify_32(x := input_x; y := input_y)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_verify_32_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_verify_32.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_32.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d563051360da473e"></a>
## `crypto_verify_64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const unsigned char *` | Параметр исходного C-объявления. |
| `y` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_verify_64 ( const unsigned char * x , const unsigned char * y ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_verify_64(x := input_x; y := input_y)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_verify_64_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_verify_64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_64.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93a836c5988702f1"></a>
## `crypto_xof_shake128`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake128 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake128(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake128_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake128.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa465ecf37413e94"></a>
## `crypto_xof_shake128_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake128_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake128_init ( crypto_xof_shake128_state * state ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake128_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57982193ec5716dd"></a>
## `crypto_xof_shake128_init_with_domain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake128_state *` | Параметр исходного C-объявления. |
| `domain` | `unsigned char` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake128_init_with_domain ( crypto_xof_shake128_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake128_init_with_domain(state := input_state; domain := input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ff996e491230b8c"></a>
## `crypto_xof_shake128_squeeze`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake128_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake128_squeeze ( crypto_xof_shake128_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake128_squeeze(state := input_state; out := input_out; outlen := input_outlen)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake128_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b66edf1330c0f2f"></a>
## `crypto_xof_shake128_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake128_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake128_update ( crypto_xof_shake128_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake128_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake128.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3783f8d2f82e4bd6"></a>
## `crypto_xof_shake256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake256 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Одноразовый API

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake256(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake256_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8264828249d86d9f"></a>
## `crypto_xof_shake256_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake256_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake256_init ( crypto_xof_shake256_state * state ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API со стандартным доменом

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake256_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L32) · [crypto_xof_shake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L34)


<a id="method-capi_a5d959876c1caa51"></a>
## `crypto_xof_shake256_init_with_domain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake256_state *` | Параметр исходного C-объявления. |
| `domain` | `unsigned char` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake256_init_with_domain ( crypto_xof_shake256_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API с личным доменом

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake256_init_with_domain(state := input_state; domain := input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L36) · [crypto_xof_shake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L38)


<a id="method-capi_30de41b83d1de438"></a>
## `crypto_xof_shake256_squeeze`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake256_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake256_squeeze ( crypto_xof_shake256_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake256_squeeze(state := input_state; out := input_out; outlen := input_outlen)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_shake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21a66c96a811a4b6"></a>
## `crypto_xof_shake256_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_shake256_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_shake256_update ( crypto_xof_shake256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_shake256_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_shake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e908d5477c3661cf"></a>
## `crypto_xof_turboshake128`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake128 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Одноразовый API

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake128(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake128_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_326fdb0e88f76312"></a>
## `crypto_xof_turboshake128_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake128_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_init ( crypto_xof_turboshake128_state * state ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API со стандартным доменом

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake128_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L32) · [crypto_xof_turboshake128.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L34)


<a id="method-capi_8d21f64eb02fb234"></a>
## `crypto_xof_turboshake128_init_with_domain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake128_state *` | Параметр исходного C-объявления. |
| `domain` | `unsigned char` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_init_with_domain ( crypto_xof_turboshake128_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API с личным доменом

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake128_init_with_domain(state := input_state; domain := input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L36) · [crypto_xof_turboshake128.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L38)


<a id="method-capi_d273fac014618487"></a>
## `crypto_xof_turboshake128_squeeze`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake128_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_squeeze ( crypto_xof_turboshake128_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake128_squeeze(state := input_state; out := input_out; outlen := input_outlen)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake128_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake128.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7507491dfbbd387e"></a>
## `crypto_xof_turboshake128_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake128_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake128_update ( crypto_xof_turboshake128_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake128_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake128.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38fe4972efe96d07"></a>
## `crypto_xof_turboshake256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake256 ( unsigned char * out , size_t outlen , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Одноразовый API

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake256(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake256_domain_standard()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fcaf065b23f19f7"></a>
## `crypto_xof_turboshake256_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake256_state *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_init ( crypto_xof_turboshake256_state * state ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API со стандартным доменом

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake256_init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L32) · [crypto_xof_turboshake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L34)


<a id="method-capi_51dde345cd220eb3"></a>
## `crypto_xof_turboshake256_init_with_domain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake256_state *` | Параметр исходного C-объявления. |
| `domain` | `unsigned char` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_init_with_domain ( crypto_xof_turboshake256_state * state , unsigned char domain ) __attribute__ ( ( nonnull ) )
```

Потоковая передача API с личным доменом

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake256_init_with_domain(state := input_state; domain := input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L36) · [crypto_xof_turboshake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L38)


<a id="method-capi_848f1f02a905bfeb"></a>
## `crypto_xof_turboshake256_squeeze`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake256_state *` | Параметр исходного C-объявления. |
| `out` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_squeeze ( crypto_xof_turboshake256_state * state , unsigned char * out , size_t outlen ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake256_squeeze(state := input_state; out := input_out; outlen := input_outlen)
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

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake256_statebytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [crypto_xof_turboshake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91153fc25fc102bc"></a>
## `crypto_xof_turboshake256_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `crypto_xof_turboshake256_state *` | Параметр исходного C-объявления. |
| `in` | `const unsigned char *` | Параметр исходного C-объявления. |
| `inlen` | `unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int crypto_xof_turboshake256_update ( crypto_xof_turboshake256_state * state , const unsigned char * in , unsigned long long inlen ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\crypto_xof_turboshake256_update(state := input_state; in := input_in; inlen := input_inlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [crypto_xof_turboshake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b510d3d3aada5a0"></a>
## `randombytes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `unsigned char * const` | Параметр исходного C-объявления. |
| `buf_len` | `const unsigned long long` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void randombytes ( unsigned char * const buf , const unsigned long long buf_len ) __attribute__ ( ( nonnull ) )
```

-- Интерфейс совместимости с NaCl --

**Native result:** `void`.

**Форма вызова:**

```lm2
random\libsodium\randombytes(buf := input_buf; buf_len := input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L62) · [randombytes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L65)


<a id="method-capi_74b85365313baa3d"></a>
## `randombytes_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `void * const` | Параметр исходного C-объявления. |
| `size` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void randombytes_buf ( void * const buf , const size_t size ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\libsodium\randombytes_buf(buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc17fa4684b3cc68"></a>
## `randombytes_buf_deterministic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `void * const` | Параметр исходного C-объявления. |
| `size` | `const size_t` | Параметр исходного C-объявления. |
| `seed` | `const unsigned char [ randombytes_SEEDBYTES ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void randombytes_buf_deterministic ( void * const buf , const size_t size , const unsigned char seed [ randombytes_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\libsodium\randombytes_buf_deterministic(buf := input_buf; size := input_size; seed := input_seed)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
random\libsodium\randombytes_seedbytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [randombytes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6d31744785b325a"></a>
## `randombytes_set_implementation`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `impl` | `const randombytes_implementation *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int randombytes_set_implementation ( const randombytes_implementation * impl ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\libsodium\randombytes_set_implementation(impl := input_impl)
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

**Форма вызова:**

```lm2
random\libsodium\randombytes_stir()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [randombytes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e4b0ab1000ae1ad"></a>
## `randombytes_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `upper_bound` | `const uint32_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT uint32_t randombytes_uniform ( const uint32_t upper_bound )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
random\libsodium\randombytes_uniform(upper_bound := input_upper_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [randombytes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b343b2679054f5b6"></a>
## `sodium_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `unsigned char *` | Параметр исходного C-объявления. |
| `b` | `const unsigned char *` | Параметр исходного C-объявления. |
| `len` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void sodium_add ( unsigned char * a , const unsigned char * b , const size_t len )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\add(a := input_a; b := input_b; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bdc4cae31a5f6ab"></a>
## `sodium_allocarray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `count` | `size_t` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void * sodium_allocarray ( size_t count , size_t size ) __attribute__ ( ( malloc ) )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
crypto\libsodium\allocarray(count := input_count; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6f8421c3e9b7cc4"></a>
## `sodium_base642bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bin` | `unsigned char * const` | Параметр исходного C-объявления. |
| `bin_maxlen` | `const size_t` | Параметр исходного C-объявления. |
| `b64` | `const char * const` | Параметр исходного C-объявления. |
| `b64_len` | `const size_t` | Параметр исходного C-объявления. |
| `ignore` | `const char * const` | Параметр исходного C-объявления. |
| `bin_len` | `size_t * const` | Параметр исходного C-объявления. |
| `b64_end` | `const char * * const` | Параметр исходного C-объявления. |
| `variant` | `const int` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_base642bin ( unsigned char * const bin , const size_t bin_maxlen , const char * const b64 , const size_t b64_len , const char * const ignore , size_t * const bin_len , const char * * const b64_end , const int variant ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\base642bin(bin := input_bin; bin_maxlen := input_bin_maxlen; b64 := input_b64; b64_len := input_b64_len; ignore := input_ignore; bin_len := input_bin_len; b64_end := input_b64_end; variant := input_variant)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_877015e106ee25e7"></a>
## `sodium_base64_encoded_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bin_len` | `const size_t` | Параметр исходного C-объявления. |
| `variant` | `const int` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT size_t sodium_base64_encoded_len ( const size_t bin_len , const int variant )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
crypto\libsodium\base64_encoded_len(bin_len := input_bin_len; variant := input_variant)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81e4990d27c77c73"></a>
## `sodium_bin2base64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b64` | `char * const` | Параметр исходного C-объявления. |
| `b64_maxlen` | `const size_t` | Параметр исходного C-объявления. |
| `bin` | `const unsigned char * const` | Параметр исходного C-объявления. |
| `bin_len` | `const size_t` | Параметр исходного C-объявления. |
| `variant` | `const int` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT char * sodium_bin2base64 ( char * const b64 , const size_t b64_maxlen , const unsigned char * const bin , const size_t bin_len , const int variant ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
crypto\libsodium\bin2base64(b64 := input_b64; b64_maxlen := input_b64_maxlen; bin := input_bin; bin_len := input_bin_len; variant := input_variant)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ee23b0a0163d6d9"></a>
## `sodium_bin2hex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hex` | `char * const` | Параметр исходного C-объявления. |
| `hex_maxlen` | `const size_t` | Параметр исходного C-объявления. |
| `bin` | `const unsigned char * const` | Параметр исходного C-объявления. |
| `bin_len` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT char * sodium_bin2hex ( char * const hex , const size_t hex_maxlen , const unsigned char * const bin , const size_t bin_len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получено из исходного кода CodesInChaos.

**Native result:** `char *`.

**Форма вызова:**

```lm2
crypto\libsodium\bin2hex(hex := input_hex; hex_maxlen := input_hex_maxlen; bin := input_bin; bin_len := input_bin_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codecs.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/codecs.c#L13) · [utils.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L62)


<a id="method-capi_67d48b9107110418"></a>
## `sodium_bin2ip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `char *` | Параметр исходного C-объявления. |
| `ip_maxlen` | `size_t` | Параметр исходного C-объявления. |
| `bin` | `const unsigned char [ 16 ]` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT char * sodium_bin2ip ( char * ip , size_t ip_maxlen , const unsigned char bin [ 16 ] ) __attribute__ ( ( nonnull ) )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
crypto\libsodium\bin2ip(ip := input_ip; ip_maxlen := input_ip_maxlen; bin := input_bin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3048d654678ee29"></a>
## `sodium_compare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b1_` | `const unsigned char *` | Параметр исходного C-объявления. |
| `b2_` | `const unsigned char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_compare ( const unsigned char * b1_ , const unsigned char * b2_ , size_t len ) __attribute__ ( ( warn_unused_result ) )
```

sodium_compare() возвращает -1, если b1_ < b2_, 1 , если b1_ > b2_  и 0, если b1_ == b2_ . Он подходит для лексикографических сравнений или для сравнения одноразовых номеров и счетчиков, хранящихся в format с прямым порядком байтов. Однако он медленнее, чем sodium_memcmp().

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\compare(b1_ := input_b1_; b2_ := input_b2_; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L39) · [utils.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L46)


<a id="method-capi_9324cacd5eb5c486"></a>
## `sodium_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void sodium_free ( void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\free(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c902136004ea86d1"></a>
## `sodium_hex2bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bin` | `unsigned char * const` | Параметр исходного C-объявления. |
| `bin_maxlen` | `const size_t` | Параметр исходного C-объявления. |
| `hex` | `const char * const` | Параметр исходного C-объявления. |
| `hex_len` | `const size_t` | Параметр исходного C-объявления. |
| `ignore` | `const char * const` | Параметр исходного C-объявления. |
| `bin_len` | `size_t * const` | Параметр исходного C-объявления. |
| `hex_end` | `const char * * const` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_hex2bin ( unsigned char * const bin , const size_t bin_maxlen , const char * const hex , const size_t hex_len , const char * const ignore , size_t * const bin_len , const char * * const hex_end ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\hex2bin(bin := input_bin; bin_maxlen := input_bin_maxlen; hex := input_hex; hex_len := input_hex_len; ignore := input_ignore; bin_len := input_bin_len; hex_end := input_hex_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e95343e13602e7d8"></a>
## `sodium_increment`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `unsigned char *` | Параметр исходного C-объявления. |
| `nlen` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void sodium_increment ( unsigned char * n , const size_t nlen )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\increment(n := input_n; nlen := input_nlen)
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

**Форма вызова:**

```lm2
crypto\libsodium\init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [core.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d54bcb671634013"></a>
## `sodium_ip2bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bin` | `unsigned char [ 16 ]` | Параметр исходного C-объявления. |
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `ip_len_` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_ip2bin ( unsigned char bin [ 16 ] , const char * ip , size_t ip_len_ ) __attribute__ ( ( warn_unused_result ) ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\ip2bin(bin := input_bin; ip := input_ip; ip_len_ := input_ip_len_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b7fa8c38651c23e"></a>
## `sodium_is_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `const unsigned char *` | Параметр исходного C-объявления. |
| `nlen` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_is_zero ( const unsigned char * n , const size_t nlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\is_zero(n := input_n; nlen := input_nlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b457e144ef0bce0e"></a>
## `sodium_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `const size_t` | Параметр исходного C-объявления. |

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

**Форма вызова:**

```lm2
crypto\libsodium\malloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L116) · [utils.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L151)


<a id="method-capi_e4ae2c1100fa775e"></a>
## `sodium_memcmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b1_` | `const void * const` | Параметр исходного C-объявления. |
| `b2_` | `const void * const` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_memcmp ( const void * const b1_ , const void * const b2_ , size_t len ) __attribute__ ( ( warn_unused_result ) )
```

предупреждение: sodium_memcmp() необходимо использовать для проверки равенства двух secret key за постоянное время. Он возвращает 0, если ключи равны, и -1, если они различаются. Эта function не предназначена для лексикографических сравнений.

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\memcmp(b1_ := input_b1_; b2_ := input_b2_; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L29) · [utils.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L36)


<a id="method-capi_389c19e5a11ae6ca"></a>
## `sodium_memzero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pnt` | `void * const` | Параметр исходного C-объявления. |
| `len` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void sodium_memzero ( void * const pnt , const size_t len )
```

LCOV_EXCL_STOP

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\memzero(pnt := input_pnt; len := input_len)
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

**Форма вызова:**

```lm2
crypto\libsodium\misuse()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [core.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03697c8e597209c5"></a>
## `sodium_mlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `void * const` | Параметр исходного C-объявления. |
| `len` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_mlock ( void * const addr , const size_t len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\mlock(addr := input_addr; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69ee2d858cbb870a"></a>
## `sodium_mprotect_noaccess`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_mprotect_noaccess ( void * ptr ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\mprotect_noaccess(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73035ab3af21ae9d"></a>
## `sodium_mprotect_readonly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_mprotect_readonly ( void * ptr ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\mprotect_readonly(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0bbf7e9dc7fcec4"></a>
## `sodium_mprotect_readwrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_mprotect_readwrite ( void * ptr ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\mprotect_readwrite(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_014c5d752a960059"></a>
## `sodium_munlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `void * const` | Параметр исходного C-объявления. |
| `len` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_munlock ( void * const addr , const size_t len ) __attribute__ ( ( nonnull ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\munlock(addr := input_addr; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a453fb7e01628caa"></a>
## `sodium_pad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `padded_buflen_p` | `size_t *` | Параметр исходного C-объявления. |
| `buf` | `unsigned char *` | Параметр исходного C-объявления. |
| `unpadded_buflen` | `size_t` | Параметр исходного C-объявления. |
| `blocksize` | `size_t` | Параметр исходного C-объявления. |
| `max_buflen` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_pad ( size_t * padded_buflen_p , unsigned char * buf , size_t unpadded_buflen , size_t blocksize , size_t max_buflen ) __attribute__ ( ( nonnull ( 2 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\pad(padded_buflen_p := input_padded_buflen_p; buf := input_buf; unpadded_buflen := input_unpadded_buflen; blocksize := input_blocksize; max_buflen := input_max_buflen)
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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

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

**Форма вызова:**

```lm2
crypto\libsodium\runtime_has_ssse3()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [runtime.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39977212e73887f4"></a>
## `sodium_set_misuse_handler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handler` | `void ( * ) ( void )` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_set_misuse_handler ( void ( * handler ) ( void ) )
```

LCOV_EXCL_STOP

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\set_misuse_handler(handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/core.c#L206) · [core.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L18)


<a id="method-capi_9d01efda56ef8ca4"></a>
## `sodium_stackzero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void sodium_stackzero ( const size_t len )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\stackzero(len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b308f12298b51f7"></a>
## `sodium_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `unsigned char *` | Параметр исходного C-объявления. |
| `b` | `const unsigned char *` | Параметр исходного C-объявления. |
| `len` | `const size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT void sodium_sub ( unsigned char * a , const unsigned char * b , const size_t len )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
crypto\libsodium\sub(a := input_a; b := input_b; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a251d085ed9225b6"></a>
## `sodium_unpad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `unpadded_buflen_p` | `size_t *` | Параметр исходного C-объявления. |
| `buf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `padded_buflen` | `size_t` | Параметр исходного C-объявления. |
| `blocksize` | `size_t` | Параметр исходного C-объявления. |

```c
SODIUM_EXPORT int sodium_unpad ( size_t * unpadded_buflen_p , const unsigned char * buf , size_t padded_buflen , size_t blocksize ) __attribute__ ( ( nonnull ( 2 ) ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
crypto\libsodium\unpad(unpadded_buflen_p := input_unpadded_buflen_p; buf := input_buf; padded_buflen := input_padded_buflen; blocksize := input_blocksize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
