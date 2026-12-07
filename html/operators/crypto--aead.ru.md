# Аутентифицированное шифрование

Аутентифицированное шифрование — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

AEAD одновременно шифрует сообщение и проверяет его подлинность. Дополнительные данные участвуют в проверке, но сохраняются открытыми. Вариант detached хранит tag отдельно от ciphertext; остальные соответствующие варианты помещают его вместе с зашифрованным сообщением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-aead"></a>
## Аутентифицированное шифрование

### AEGIS-128L

Семейство объединяет encrypt/decrypt, detached-формы и запросы размеров ключа, nonce и tag.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `npub`, `nsec` | Ключ `k` и nonce `npub` имеют по 16 байт; `nsec` передаётся как NULL. Для нового сообщения nonce при том же ключе должен быть новым. |
| `m`, `mlen`, `c`, `clen` | Encrypt читает `m` и записывает `c`; decrypt читает `c` и записывает `m`. Длины задаются в байтах. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются и передаются при decrypt без изменения. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | `mac` — 32 байта. Combined-форма добавляет их к шифротексту, detached записывает отдельно в `mac`. Выходные указатели сообщают записанные длины. |

- [`crypto\crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6234)

  **Пример LMX:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_abytes()
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 32. Пример не запускался (NOT_RUN).

  **Форма вызова [`crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6234):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis128l.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4ef88f9e4de8749e).

- [`crypto\crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3776)

  **Форма вызова [`crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3776):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis128l.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L48) · [aead_aegis128l.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bb2f9da6d4c0f428).

- [`crypto\crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4014)

  **Форма вызова [`crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4014):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis128l.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L73) · [aead_aegis128l.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_234561cac11a3d0a).

- [`crypto\crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4290)

  **Форма вызова [`crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4290):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis128l.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L37) · [aead_aegis128l.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6aaebc68b25450fb).

- [`crypto\crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4183)

  **Форма вызова [`crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4183):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis128l.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L60) · [aead_aegis128l.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7255e8edc44b6748).

- [`crypto\crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6239)

  **Форма вызова [`crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6239):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis128l.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2154608646f83f89).

- [`crypto\crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1884)

  **Форма вызова [`crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1884):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis128l.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L85) · [aead_aegis128l.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de6a1d52380ed173).

- [`crypto\crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6244)

  **Форма вызова [`crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6244):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis128l.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fef71fa88ace208b).

- [`crypto\crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6249)

  **Форма вызова [`crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6249):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis128l.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_54ea105d344882e2).

- [`crypto\crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6254)

  **Форма вызова [`crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6254):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis128l.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c107613b09acc96d).

<a id="example-capi_4ef88f9e4de8749e"></a>
#### Пример: `crypto\crypto_aead_aegis128l_abytes`

Чтение длины тега аутентификации AEGIS-128L.

```lm2
Examples:
    usage:
        return: size_t
        run:
            return: crypto\crypto_aead_aegis128l_abytes()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_libsodium\Examples\usage\run()
```

Проверка ожидает нативный результат: `32`.

[Пример LMX](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L44) · [Проверка LMX](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L56)

Статус исполнения проверок: `NOT_RUN`.

### AEGIS-256

Функции семейства используют согласованные размеры ключа, nonce и tag выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `npub`, `nsec` | Ключ `k` и nonce `npub` имеют по 32 байт; `nsec` передаётся как NULL. Для нового сообщения nonce при том же ключе должен быть новым. |
| `m`, `mlen`, `c`, `clen` | Encrypt читает `m` и записывает `c`; decrypt читает `c` и записывает `m`. Длины задаются в байтах. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются и передаются при decrypt без изменения. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | `mac` — 32 байта. Combined-форма добавляет их к шифротексту, detached записывает отдельно в `mac`. Выходные указатели сообщают записанные длины. |

- [`crypto\crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6259)

  **Форма вызова [`crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6259):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dc13ee77f628a020).

- [`crypto\crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3789)

  **Форма вызова [`crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3789):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L48) · [aead_aegis256.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_814b28e26d3a9c7d).

- [`crypto\crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4027)

  **Форма вызова [`crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4027):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L73) · [aead_aegis256.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_117aacd77d669751).

- [`crypto\crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4303)

  **Форма вызова [`crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4303):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis256.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L37) · [aead_aegis256.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_08e00cdf68ae9da6).

- [`crypto\crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4197)

  **Форма вызова [`crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4197):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L60) · [aead_aegis256.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_020973d48fb59b38).

- [`crypto\crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6264)

  **Форма вызова [`crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6264):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1c0408165a18996b).

- [`crypto\crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1893)

  **Форма вызова [`crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1893):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aegis256.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L85) · [aead_aegis256.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_729726f8cfa5fa76).

- [`crypto\crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6269)

  **Форма вызова [`crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6269):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_50180cee47645ce1).

- [`crypto\crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6274)

  **Форма вызова [`crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6274):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_51feb6f7f1474102).

- [`crypto\crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6279)

  **Форма вызова [`crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6279):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aegis256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9941f525f490b834).

### GCM и CCM

Состояние связывает ключ, nonce и дополнительные данные с шифруемым сообщением.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `ctx_`, `cipher`, `key`, `keybits`, `k` | Context хранит ключ и состояние GCM/CCM; `keybits` измеряется в битах. Libsodium AES256-GCM получает 32-байтовый ключ `k`. |
| `iv`, `iv_len`, `npub`, `nsec` | `iv`/nonce передаётся с длиной; AES256-GCM libsodium использует `npub`[12] и `nsec` = NULL. CCM принимает nonce длиной 7…13 байтов. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length` | Libsodium различает plaintext `m` и ciphertext `c`; Mbed TLS всегда читает `input` и пишет `output` в направлении, выбранном `mode`. Длины — байты. |
| `ad`, `adlen`, `ad_len`, `add`, `add_len`, `total_ad_len`, `plaintext_len` | Подлинность дополнительных данных проверяется вместе с сообщением. Пошаговый CCM получает полные длины дополнительных данных и сообщения до обработки их частей. |
| `tag`, `tag_len`, `mac` | `tag`/`mac` передаётся отдельно в detached-форме. GCM принимает `tag` длиной 4…16 байтов; CCM — 4, 6, 8, 10, 12, 14 или 16. |
| `output_size`, `output_length`, `output_len`, `mlen_p`, `clen_p`, `maclen_p` | Ёмкость назначения ограничивает запись; выходные указатели принимают фактические длины. При пошаговом decrypt проверку `tag` завершают до использования plaintext. |
| `input_len`, `input_length` | Число входных байтов очередного вызова CCM/GCM update. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6284)

  **Форма вызова [`crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6284):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aes256gcm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_44903bc0a496862b).

- [`crypto\crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L5112)

  -- Интерфейс предварительных вычислений --

  **Форма вызова [`crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L5112):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_beforenm(input_ctx_ input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L115) · [crypto_aead_aes256gcm.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f1a782b1d1592e1a).

- [`crypto\crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3802)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3802):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L79) · [aead_aes256gcm_aesni.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_452a85bc83404297).

- [`crypto\crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2599)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2599):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_afternm(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55449e33353daba1).

- [`crypto\crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4040)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4040):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L104) · [aead_aes256gcm_aesni.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7e54e538c7886dba).

- [`crypto\crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4105)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4105):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_350e1a52217d7469).

- [`crypto\crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4316)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4316):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L67) · [aead_aes256gcm_aesni.c:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9d467006fe7aaf24).

- [`crypto\crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3368)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3368):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_afternm(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2750d89a355efd84).

- [`crypto\crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4211)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4211):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L91) · [aead_aes256gcm_aesni.c:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b464d8ca7acf549c).

- [`crypto\crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3396)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3396):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_34de0f0bf802107f).

- [`crypto\crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L6196)

  **Форма вызова [`crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L6196):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_is_available()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aes256gcm.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d1efa0bec8bfba28).

- [`crypto\crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6289)

  **Форма вызова [`crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6289):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aes256gcm.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5337de51a218b22).

- [`crypto\crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1902)

  **Форма вызова [`crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1902):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_aes256gcm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L172) · [aead_aes256gcm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aead_aes256gcm.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5add172d04cf8753).

- [`crypto\crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6294)

  **Форма вызова [`crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6294):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aes256gcm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_12161dbaef549de4).

- [`crypto\crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6299)

  **Форма вызова [`crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6299):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aes256gcm.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b00bbf2c9a875b7).

- [`crypto\crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6304)

  **Форма вызова [`crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6304):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aes256gcm.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e5cf7986cad45b5).

- [`crypto\crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6309)

  **Форма вызова [`crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6309):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_aes256gcm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f87534e6d17b012).

- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14769)

  Эта function выполняет расшифровку buffer с аутентификацией CCM.

  **Результат:** `0` об успехе. Это указывает на то, что сообщение является подлинным.
  #MBEDTLS_ERR_CCM_AUTH_FAILED, если тег не соответствует.
  error code, зависящий от шифрования, при сбое вычислений.

  **Форма вызова [`mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14769):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L228) · [ccm.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c379d272b1dbe832).

- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14708)

  Эта function шифрует buffer с помощью CCM.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14708):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L137) · [ccm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5daeae7aa31bec4a).

- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14632)

  Эта function завершает операцию CCM и генерирует тег аутентификации.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14632):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_finish(input_ctx input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L478) · [ccm.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_856a34175481d6ea).

- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L20976)

  Эта function освобождает и очищает указанный context CCM и базовый подконтекст шифрования.

  **Форма вызова [`mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L20976):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L97) · [ccm.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_826438a1c0b8076c).

- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L20983)

  Эта function инициализирует указанный context CCM, чтобы сделать ссылки действительными и подготовить context для mbedtls_ccm_setkey() или mbedtls_ccm_free().

  **Форма вызова [`mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L20983):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L44) · [ccm.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b4fe0f6b5c9a82b6).

- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10133)

  Процедура проверки CCM.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10133):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L513) · [ccm.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f830c39cb741946).

- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L14814)

  Эта function объявляет длину сообщения и дополнительные данные для операции шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L14814):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_set_lengths(input_ctx input_total_ad_len input_plaintext_len input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L344) · [ccm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cfa8cb4694051493).

- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14650)

  Эта function инициализирует context CCM, заданный в parameter ctx, и устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14650):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L110) · [ccm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_71af5f67150fa318).

- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14793)

  Эта function выполняет расшифровку buffer с аутентификацией CCM*.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_AUTH_FAILED, если тег не соответствует.
  error code, зависящий от шифрования, при сбое вычислений.

  **Форма вызова [`mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14793):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L265) · [ccm.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_851434f41b570862).

- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14731)

  Эта function шифрует buffer с помощью CCM*.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14731):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.c:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L559) · [ccm.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ecfd0bf9d5951bd4).

- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14671)

  Эта function запускает операцию шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14671):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L311) · [ccm.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d05edd02ef10b834).

- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L14613)

  Эта function передает input buffer в текущую операцию шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L14613):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update(input_ctx input_input input_input_len input_output input_output_size input_output_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L410) · [ccm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7036f913bdf43220).

- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14586)

  Эта function передает input buffer в качестве связанных данных (аутентифицированных, но не зашифрованных данных) в операции шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14586):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update_ad(input_ctx input_ad input_ad_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccm.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L376) · [ccm.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b79ba3582d6c43b4).

- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16969)

  Эта function выполняет расшифровку buffer с аутентификацией GCM.

  **Результат:** `0` в случае успеха и аутентификации.
  #MBEDTLS_ERR_GCM_AUTH_FAILED, если тег не соответствует.
  #MBEDTLS_ERR_GCM_BAD_INPUT, если длины или pointer недействительны, или error code, специфичный для шифрования, если расшифровка не удалась.

  **Форма вызова [`mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16969):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_add input_add_len input_tag input_tag_len input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L177) · [gcm.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4303ee9c141970c4).

- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16932)

  Эта function выполняет шифрование или дешифрование buffer GCM.

  **Результат:** `0`, если шифрование или дешифрование прошли успешно. Обратите внимание, что в режиме #MBEDTLS_GCM_DECRYPT это не означает, что данные являются подлинными.
  #MBEDTLS_ERR_GCM_BAD_INPUT, если длины или pointer недопустимы, или error code, специфичный для шифрования, если шифрование или дешифрование не удалось.

  **Форма вызова [`mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16932):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_crypt_and_tag(input_ctx input_mode input_length input_iv input_iv_len input_add input_add_len input_input input_output input_tag_len input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L115) · [gcm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ed280348cacf334).

- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16851)

  Эта function завершает операцию GCM и генерирует тег аутентификации.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_GCM_BAD_INPUT при сбое:
  недопустимое значение `tag_len` или `output_size` слишком мало.

  **Форма вызова [`mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16851):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_finish(input_ctx input_output input_output_size input_output_length input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L323) · [gcm.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cddac87033a31018).

- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21301)

  Эта function очищает context GCM и базовый подконтекст шифрования.

  **Форма вызова [`mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21301):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L361) · [gcm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_47c86a9f37bfd538).

- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21308)

  Эта function инициализирует указанный context GCM, чтобы сделать ссылки действительными, и подготавливает context для mbedtls_gcm_setkey() или mbedtls_gcm_free().

  **Форма вызова [`mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21308):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L50) · [gcm.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_874d116791a59263).

- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10189)

  Процедура проверки GCM.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10189):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L372) · [gcm.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f0ce30c2fc301d50).

- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16870)

  Эта function связывает context GCM с алгоритмом шифрования и ключом.

  **Результат:** `0` об успехе.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16870):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L94) · [gcm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93a2e4d9f1081363).

- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16889)

  Эта function запускает операцию шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16889):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L223) · [gcm.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2f0a323bc9ba28e6).

- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16822)

  Эта function передает input buffer в текущую операцию шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_GCM_BAD_INPUT при сбое:
  Общая длина ввода слишком велика, обнаружено неподдерживаемое перекрытие buffer ввода/вывода или `output_size` слишком мал.

  **Форма вызова [`mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16822):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update(input_ctx input_input input_input_length input_output input_output_size input_output_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L265) · [gcm.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91f74ad023313bd7).

- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16795)

  Эта function передает input buffer в качестве связанных данных (аутентифицированных, но не зашифрованных данных) в операции шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16795):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update_ad(input_ctx input_add input_add_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gcm.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L450) · [gcm.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b97311855f4c5ba).

### ChaCha20-Poly1305 и XChaCha20-Poly1305

Шифрование и проверка tag используют один выбранный вариант и его формат nonce.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `key`, `npub`, `n`, `nonce`, `nsec` | Ключ — 32 байта. `nonce`: ChaCha20-Poly1305 — 8, IETF — 12, XChaCha20 — 24 байта; Mbed TLS использует 12. В libsodium `nsec` = NULL. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length`, `len` | Encrypt преобразует plaintext `m` в `c`; decrypt — обратно. Mbed TLS читает `input` и пишет `output` по `mode`. Все длины — байты. |
| `ad`, `adlen`, `aad`, `aad_len` | Подлинность дополнительных данных проверяется вместе с сообщением; при decrypt нужны те же байты. |
| `mac`, `tag`, `maclen_p`, `mlen_p`, `clen_p` | `tag`/`mac` — 16 байтов. Combined хранит его вместе с ciphertext, detached передаёт отдельно; указатели длины принимают размеры результата. |
| `ctx`, `mode` | Mbed TLS context проходит setkey → starts → update_aad → update → finish. При decrypt результат используют после проверки `tag`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6314)

  **Форма вызова [`crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6314):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec6b500cab4b0b8c).

- [`crypto\crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3815)

  **Форма вызова [`crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3815):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L128) · [aead_chacha20poly1305.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4b7373d84e33805e).

- [`crypto\crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4053)

  **Форма вызова [`crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4053):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L153) · [aead_chacha20poly1305.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00a8cb4abd18f3be).

- [`crypto\crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4329)

  **Форма вызова [`crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4329):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L116) · [aead_chacha20poly1305.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ceba091c0f8ab8aa).

- [`crypto\crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4225)

  **Форма вызова [`crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4225):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L140) · [aead_chacha20poly1305.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7ca1f5f2c43f85f2).

- [`crypto\crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6319)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6319):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e07036557a8bbd2).

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3828)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3828):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L52) · [aead_chacha20poly1305.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cd0e8b1931f5a43c).

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4066)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4066):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L77) · [aead_chacha20poly1305.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c57a7db260736bf5).

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4342)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4342):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L40) · [aead_chacha20poly1305.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0cedb5d10010128c).

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4239)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4239):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L64) · [aead_chacha20poly1305.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3f177981f2947abb).

- [`crypto\crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6325)

  -- Конструкция IETF ChaCha20-Poly1305 с одноразовым номером 96 и внутренним счетчиком 32 --

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6325):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L14) · [crypto_aead_chacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4760d4992a0c11b3).

- [`crypto\crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1920)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1920):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L89) · [aead_chacha20poly1305.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ef5575b85e0ed58f).

- [`crypto\crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6330)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6330):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0acf9f8bb81a184e).

- [`crypto\crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6335)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6335):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e5b66c71123bc8d6).

- [`crypto\crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6340)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6340):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_52eb74c033f5628e).

- [`crypto\crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6346)

  -- Оригинальная конструкция ChaCha20-Poly1305 с одноразовым номером 64 и внутренним счетчиком 64 --

  **Форма вызова [`crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6346):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L92) · [crypto_aead_chacha20poly1305.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aba3d3ddede0c026).

- [`crypto\crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1911)

  **Форма вызова [`crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1911):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_chacha20poly1305.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L165) · [aead_chacha20poly1305.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8c3d884aa974354e).

- [`crypto\crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6351)

  **Форма вызова [`crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6351):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_32a4e02e87c4643f).

- [`crypto\crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6356)

  **Форма вызова [`crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6356):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5ebb345bc12dc41d).

- [`crypto\crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6361)

  **Форма вызова [`crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6361):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_chacha20poly1305.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5016d86443e6d096).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6366)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6366):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_xchacha20poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7806ee22f48ef193).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3841)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L3841):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L48) · [aead_xchacha20poly1305.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e1ebe79f80a49c2d).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4079)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4079):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_xchacha20poly1305.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L73) · [aead_xchacha20poly1305.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6696d433f10c6184).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4355)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L4355):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L36) · [aead_xchacha20poly1305.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_428380fd298fb245).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4253)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4253):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_xchacha20poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L60) · [aead_xchacha20poly1305.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_43e86c805b324b8c).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6371)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6371):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_xchacha20poly1305.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_736ce6f9652cffca).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1929)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1929):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_aead_xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L85) · [aead_xchacha20poly1305.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_163470819bd10f6a).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6376)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6376):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7476a5909975ffaf).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6381)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6381):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_xchacha20poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c997018cc8004543).

- [`crypto\crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6386)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6386):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_aead_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9e9751b53d527f68).

- [`crypto\crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4155)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4155):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox_xchacha20poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L49) · [secretbox_xchacha20poly1305.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_90adee2b03990c5b).

- [`crypto\crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2671)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2671):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_easy(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L33) · [secretbox_xchacha20poly1305.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_acbaf4d945e6004a).

- [`crypto\crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7500)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7500):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xchacha20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec2818a1186acc56).

- [`crypto\crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7505)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7505):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_macbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6f81f4e6582f5ed2).

- [`crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7510)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7510):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_05d0d678723038d0).

- [`crypto\crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7515)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7515):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xchacha20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2da6d858905c496d).

- [`crypto\crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3174)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3174):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox_xchacha20poly1305.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L58) · [secretbox_xchacha20poly1305.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c378a6708ba4044e).

- [`crypto\crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2823)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2823):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox_xchacha20poly1305.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L41) · [secretbox_xchacha20poly1305.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b91931ceab6b49a).

- [`crypto\crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L2680)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L2680):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L34) · [secretbox_xsalsa20poly1305.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_04f9902e451073bc).

- [`crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7521)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7521):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_boxzerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L53) · [crypto_secretbox_xsalsa20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a00a65d01672793).

- [`crypto\crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7526)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7526):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30b06352fbb6d978).

- [`crypto\crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2082)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2082):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L50) · [secretbox_xsalsa20poly1305.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7d1155d5b06310e4).

- [`crypto\crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7531)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7531):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_macbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6290ff64d5d84300).

- [`crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7536)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7536):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de64e3701bbda3a1).

- [`crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7541)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7541):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ffb4bf0d877aebc).

- [`crypto\crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L2832)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L2832):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_open(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L42) · [secretbox_xsalsa20poly1305.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_df53f2eedb95e476).

- [`crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7546)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7546):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_zerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox_xsalsa20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_21db877a58a73f53).

- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L15021)

  Эта function выполняет полную расшифровку с аутентификацией ChaCha20-Poly1305 с использованием ранее установленного ключа.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_AUTH_FAILED, если данные не являются подлинными.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `length` приведет к переносу счетчика битовых блоков 32.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L15021):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_auth_decrypt(input_ctx input_length input_nonce input_aad input_aad_len input_tag input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L300) · [chachapoly.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c1bb3fc667f9c8c7).

- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14989)

  Эта function выполняет полное шифрование с аутентификацией ChaCha20-Poly1305 с использованием ранее установленного ключа.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `length` приведет к переносу счетчика битовых блоков 32.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14989):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_encrypt_and_tag(input_ctx input_length input_nonce input_aad input_aad_len input_input input_output input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L259) · [chachapoly.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bca474ceb7b98998).

- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14935)

  Эта function завершила операцию ChaCha20-Poly1305 и сгенерировала MAC (тег аутентификации).

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14935):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_finish(input_ctx input_mac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L240) · [chachapoly.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c33ca3b1bc59eabc).

- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L21011)

  Эта function освобождает и очищает указанный context ChaCha20-Poly1305.

  **Форма вызова [`mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L21011):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L106) · [chachapoly.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e1d6ef8e16f58108).

- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L21017)

  Эта function инициализирует указанный context ChaCha20-Poly1305.

  **Форма вызова [`mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L21017):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L62) · [chachapoly.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0df41f23fb91b4ef).

- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10147)

  Процедура проверки ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10147):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L338) · [chachapoly.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7fbceb1925cdd5a).

- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14882)

  Эта function устанавливает симметричный cryptographic key ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14882):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_setkey(input_ctx input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L115) · [chachapoly.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fc8ba7588a1e548d).

- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14920)

  Эта function запускает операцию шифрования или дешифрования ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14920):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_starts(input_ctx input_nonce input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L129) · [chachapoly.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90086349242cccab).

- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L14957)

  Таким образом, function передает данные для шифрования или дешифрования в текущую операцию ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `len` приведет к переносу счетчика битовых блоков 32.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L14957):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update(input_ctx input_len input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L201) · [chachapoly.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_62921816204578c9).

- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L14901)

  Эта function передает дополнительные данные для аутентификации в текущую операцию ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_POLY1305_BAD_INPUT_DATA, если `ctx` или `aad` — это NULL.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена, или если AAD был завершен.

  **Форма вызова [`mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L14901):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update_aad(input_ctx input_aad input_aad_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [chachapoly.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L158) · [chachapoly.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ba54ff7fcc024c7a).

### Общий AEAD-контекст

Настройте ключ, nonce и длины; затем передавайте дополнительные данные и сообщение и завершайте проверкой tag.

| Аргументы | Назначение и применение |
| --- | --- |
| Monocypher: `ctx`, `key`, `nonce` | `key` — 32 байта; init_djb/init_ietf/init_x получает `nonce` 8/12/24 байта. Lock/unlock использует 24-байтовый `nonce`; `ctx` сохраняет состояние между write/read. |
| `plain_text`, `cipher_text`, `text_size`, `mac` | Lock/write читает `plaintext`, записывает столько же `ciphertext`-байтов и `mac`[16]; unlock/read проверяет `mac` и восстанавливает `plaintext`. |
| `ad`, `ad_size`, `additional_data`, `additional_data_length` | Дополнительные данные проверяются на подлинность без шифрования; их длина измеряется в байтах. |
| PSA: `operation`, `alg`, `key`, `nonce`, `nonce_length` | `operation` хранит пошаговый AEAD; `alg` выбирает схему, `key` — PSA ID ключа. `nonce` передаётся с длиной в байтах. |
| `plaintext`, `ciphertext`, `input`, `output`, `plaintext_size`, `ciphertext_size`, `output_size` | PSA encrypt/decrypt получает данные и ёмкость назначения; update читает `input` и пишет `output`. Длины отдельно сообщают прочитанный или записанный объём. |
| `tag`, `tag_size`, `tag_length`, `m`, `mlen`, `c`, `clen`, `n`, `k` | PSA finish/verify передаёт `tag` отдельно. Libsodium secretbox использует `plaintext` `m`, `ciphertext` `c`, `nonce` `n` и `key` `k`; размеры определяются его size-функциями. |
| `ad_length`, `plaintext_length`, `ciphertext_length`, `input_length`, `output_length`, `nonce_size` | `set_lengths` получает полные длины дополнительных данных и сообщения. `input_length` — длина очередной порции; выходные указатели `*_length` получают фактически записанное число байтов. При однопроходном вызове длина входа передаётся значением, длина выхода — указателем. `nonce_size` — ёмкость буфера генерируемого nonce. |

- [`crypto\crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L23785)

  **Форма вызова [`crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L23785):**

  ```lm2
  crypto\monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:105](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_65d0083669bd7a23).

- [`crypto\crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L23798)

  **Форма вызова [`crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L23798):**

  ```lm2
  crypto\monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:107](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9d25129663d315e5).

- [`crypto\crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L23811)

  **Форма вызова [`crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L23811):**

  ```lm2
  crypto\monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:103](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9651e5e3be7c7a79).

- [`crypto\crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L24127)

  **Форма вызова [`crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L24127):**

  ```lm2
  crypto\monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:82](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_227491c20a823ef3).

- [`crypto\crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L23833)

  **Форма вызова [`crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L23833):**

  ```lm2
  crypto\monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:115](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_0316a740b1025af2).

- [`crypto\crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L24023)

  **Форма вызова [`crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L24023):**

  ```lm2
  crypto\monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:88](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_7adfb907ea5532f1).

- [`crypto\crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L23854)

  **Форма вызова [`crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L23854):**

  ```lm2
  crypto\monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:110](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8a83be9eb1a02676).

- [`crypto\crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L2653)

  **Форма вызова [`crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L2653):**

  ```lm2
  crypto\libsodium\crypto_secretbox(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L79) · [crypto_secretbox.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f10e1bec0a0c406).

- [`crypto\crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7475)

  **Форма вызова [`crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7475):**

  ```lm2
  crypto\libsodium\crypto_secretbox_boxzerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f1c42a2e6bfe928e).

- [`crypto\crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4145)

  **Форма вызова [`crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4145):**

  ```lm2
  crypto\libsodium\crypto_secretbox_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L48) · [crypto_secretbox_easy.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f76ba4d2ebabf72a).

- [`crypto\crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2662)

  **Форма вызова [`crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2662):**

  ```lm2
  crypto\libsodium\crypto_secretbox_easy(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L37) · [crypto_secretbox_easy.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec4583545c41e0fe).

- [`crypto\crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7480)

  **Форма вызова [`crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7480):**

  ```lm2
  crypto\libsodium\crypto_secretbox_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e3c943d64ee5de6).

- [`crypto\crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2073)

  **Форма вызова [`crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2073):**

  ```lm2
  crypto\libsodium\crypto_secretbox_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L65) · [crypto_secretbox.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e5f28845d38ea58).

- [`crypto\crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7485)

  **Форма вызова [`crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7485):**

  ```lm2
  crypto\libsodium\crypto_secretbox_macbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_892145b3988c65f1).

- [`crypto\crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7490)

  **Форма вызова [`crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7490):**

  ```lm2
  crypto\libsodium\crypto_secretbox_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_adf7766535931a6c).

- [`crypto\crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7495)

  **Форма вызова [`crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7495):**

  ```lm2
  crypto\libsodium\crypto_secretbox_noncebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a932b334201e64dd).

- [`crypto\crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L2805)

  **Форма вызова [`crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L2805):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L84) · [crypto_secretbox.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1889b68b0fbca317).

- [`crypto\crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3164)

  **Форма вызова [`crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3164):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L56) · [crypto_secretbox_easy.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9f91ce49971552f1).

- [`crypto\crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2814)

  **Форма вызова [`crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L2814):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_easy(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretbox.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L42) · [crypto_secretbox_easy.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ac9f204d57e340d5).

- [`crypto\crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6130)

  **Форма вызова [`crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6130):**

  ```lm2
  crypto\libsodium\crypto_secretbox_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_443ecbd2bfb9e203).

- [`crypto\crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7552)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7552):**

  ```lm2
  crypto\libsodium\crypto_secretbox_zerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretbox.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L68) · [crypto_secretbox.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dee361a7066b698f).

- [`crypto\psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21727)

  Прервите операцию AEAD.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21727):**

  ```lm2
  crypto\mbedtls\psa_aead_abort(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5633) · [crypto.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5714df27aa61bc07).

- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13172)

  Обработать аутентифицированную операцию дешифрования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE Зашифрованный текст не является подлинным.
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13172):**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_ciphertext input_ciphertext_length input_plaintext input_plaintext_size input_plaintext_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2136) · [crypto.h:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1ed3d0bde58cbc46).

- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19302)

  Установите ключ для многочастной операции расшифровки с аутентификацией.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19302):**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt_setup(input_operation input_key input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5194) · [crypto.h:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9a804508be282d55).

- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13215)

  Обработать операцию шифрования с проверкой подлинности.

  **Результат:** #PSA_SUCCESS Успех.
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
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13215):**

  ```lm2
  crypto\mbedtls\psa_aead_encrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_plaintext input_plaintext_length input_ciphertext input_ciphertext_size input_ciphertext_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2060) · [crypto.h:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ab6a32337b55d92d).

- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19320)

  Установите ключ для операции многочастного шифрования с проверкой подлинности.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19320):**

  ```lm2
  crypto\mbedtls\psa_aead_encrypt_setup(input_operation input_key input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5186) · [crypto.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c4e9f06ddd23307).

- [`crypto\psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19414)

  Завершите шифрование сообщения с помощью операции AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `ciphertext` или `tag` слишком мал.
  #PSA_AEAD_FINISH_OUTPUT_SIZE(`key_type`, `alg`) or
  #PSA_AEAD_FINISH_OUTPUT_MAX_SIZE можно использовать для определения требуемого размера buffer `ciphertext`. #PSA_AEAD_TAG_LENGTH(`key_type`,
  #PSA_ERROR_INVALID_ARGUMENT Общая длина ввода в psa_aead_update_ad() на данный момент меньше длины дополнительных данных, которая была ранее указана с помощью psa_aead_set_lengths(), или общая длина ввода в psa_aead_update() на данный момент меньше длины открытого текста, которая ранее была указана с помощью psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция шифрования с установленным одноразовым номером), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19414):**

  ```lm2
  crypto\mbedtls\psa_aead_finish(input_operation input_ciphertext input_ciphertext_size input_ciphertext_length input_tag input_tag_size input_tag_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5537) · [crypto.h:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a478072b569e31b1).

- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L19343)

  Создайте случайный одноразовый номер для операции шифрования с аутентификацией.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `nonce` слишком мал.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция шифрования aead без установленного значения nonce), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L19343):**

  ```lm2
  crypto\mbedtls\psa_aead_generate_nonce(input_operation input_nonce input_nonce_size input_nonce_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5237) · [crypto.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_85ead072fec7edea).

- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20683)

  Возвращает начальное значение для object операции AEAD.

  **Форма вызова [`psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20683):**

  ```lm2
  crypto\mbedtls\psa_aead_operation_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2250) · [crypto.h:2252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_88e4c4dc89cdedee).

- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L19435)

  Объявите длину сообщения и дополнительные данные для AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT По крайней мере одна из длин неприемлема для выбранного алгоритма.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, а psa_aead_update_ad() и psa_aead_update() еще не должны быть вызваны), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L19435):**

  ```lm2
  crypto\mbedtls\psa_aead_set_lengths(input_operation input_ad_length input_plaintext_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5322) · [crypto.h:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1f24662b2c8e3974).

- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L19243)

  Установите nonce для операции шифрования или дешифрования с проверкой подлинности.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT Размер `nonce` неприемлем для выбранного алгоритма.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, без установленного значения nonce), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L19243):**

  ```lm2
  crypto\mbedtls\psa_aead_set_nonce(input_operation input_nonce input_nonce_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5299) · [crypto.h:2430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7c72fe519f0a209c).

- [`crypto\psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L19277)

  Зашифруйте или дешифруйте фрагмент сообщения в активной операции AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `output` слишком мал.
  #PSA_AEAD_UPDATE_OUTPUT_SIZE(`key_type`, `alg`, `input_length`) or
  #PSA_AEAD_UPDATE_OUTPUT_MAX_SIZE(`input_length`) можно использовать для определения необходимого размера buffer.
  #PSA_ERROR_INVALID_ARGUMENT Общая длина входных данных для psa_aead_update_ad() на данный момент меньше длины дополнительных данных, которая ранее была указана с помощью psa_aead_set_lengths(), или общая длина входных данных превышает длину открытого текста, которая ранее была указана с помощью psa_aead_set_lengths(), или общая длина сообщения неприемлема для алгоритма.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, иметь установленный одноразовый номер и длину, если это требуется алгоритмом), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L19277):**

  ```lm2
  crypto\mbedtls\psa_aead_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5449) · [crypto.h:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ffb3c0ccbbbd0dc5).

- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L19223)

  Передайте дополнительные данные в активную операцию AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT Общая длина входных данных превышает длину дополнительных данных, которая ранее была указана с помощью psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, иметь установленный одноразовый номер, иметь установленную длину, если это требуется алгоритмом, а psa_aead_update() еще не должен быть вызван), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L19223):**

  ```lm2
  crypto\mbedtls\psa_aead_update_ad(input_operation input_input input_input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5393) · [crypto.h:2516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_eaee7d69ca8c9502).

- [`crypto\psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19378)

  Завершите аутентификацию и расшифровку сообщения с помощью операции AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_SIGNATURE Расчеты прошли успешно, но тег аутентификации неверен.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `plaintext` слишком мал.
  #PSA_AEAD_VERIFY_OUTPUT_SIZE(`key_type`, `alg`) or
  #PSA_AEAD_VERIFY_OUTPUT_MAX_SIZE можно использовать для определения требуемого размера buffer.
  #PSA_ERROR_INVALID_ARGUMENT Общая длина ввода в psa_aead_update_ad() на данный момент меньше длины дополнительных данных, которая ранее была указана с помощью psa_aead_set_lengths(), или общая длина ввода в psa_aead_update() на данный момент меньше длины открытого текста, которая ранее была указана с помощью psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция расшифровки с установленным одноразовым номером), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19378):**

  ```lm2
  crypto\mbedtls\psa_aead_verify(input_operation input_plaintext input_plaintext_size input_plaintext_length input_tag input_tag_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_crypto.c:5590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5590) · [crypto.h:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_42cd6bb114231ebc).

### Поток защищённых сообщений

Состояние потока связывает последовательные сообщения; push и pull обрабатывают отправку и приём.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `k`, `header` | Key — 32 байта. `init_push` создаёт `state` и `header`[24]; получатель передаёт этот `header` в init_pull с тем же ключом. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push читает сообщение и добавляет 17 байтов к ciphertext; pull восстанавливает plaintext. Длины — байты, указатели *_p получают записанный размер. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются для отдельного сообщения; pull получает те же байты. |
| `tag`, `tag_p` | Это тег типа сообщения: MESSAGE, PUSH, REKEY или FINAL. Push получает `tag`, pull записывает его в `tag_p`; MAC обрабатывается внутри ciphertext. |

- [`crypto\crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7557)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7557):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_129ebac4408885bd).

- [`crypto\crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7562)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7562):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2626b7d5dec43b92).

- [`crypto\crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L5665)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L5665):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_pull(input_state input_header input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretstream_xchacha20poly1305.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_53d0f60891f050ae).

- [`crypto\crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L5627)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L5627):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_push(input_state input_header input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretstream_xchacha20poly1305.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b64db7543d27a40d).

- [`crypto\crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7567)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7567):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_94231f0d2a95bb91).

- [`crypto\crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2091)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2091):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretstream_xchacha20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e7e41a104bdb9b2b).

- [`crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7572)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7572):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a015ac5d27bc007).

- [`crypto\crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L5689)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L5689):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_pull(input_state input_m input_mlen_p input_tag_p input_c input_clen input_ad input_adlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretstream_xchacha20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_152e09fea7aeacef).

- [`crypto\crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L5651)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L5651):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_push(input_state input_c input_clen_p input_m input_mlen input_ad input_adlen input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretstream_xchacha20poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b24ee97ff44b32cc).

- [`crypto\crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L7949)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L7949):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_rekey(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_secretstream_xchacha20poly1305.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ca372a9e9888eb6f).

- [`crypto\crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7577)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7577):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9803c6142137e14e).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L6153)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L6153):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_final()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9df39aa25ba84d7d).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L6158)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L6158):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_message()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_922c8d4c5faac1d5).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L6163)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L6163):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_push()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8c73247af09ee71).

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L6168)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L6168):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_secretstream_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ac611aa1cc7f12b6).

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
