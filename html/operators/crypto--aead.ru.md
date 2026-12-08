# Аутентифицированное шифрование

Аутентифицированное шифрование — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

AEAD одновременно шифрует сообщение и проверяет его подлинность. Дополнительные данные участвуют в проверке, но сохраняются открытыми. Вариант detached хранит tag отдельно от ciphertext; остальные соответствующие варианты помещают его вместе с зашифрованным сообщением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130)

  **Пример LMX:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_abytes()
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 32. Пример не запускался (NOT_RUN).

  **Форма вызова [`crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis128l.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-43)

  Источник: [crypto_aead_aegis128l.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4ef88f9e4de8749e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6100)

  **Форма вызова [`crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6100):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis128l.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-84)

  Источник: [crypto_aead_aegis128l.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L48) · [aead_aegis128l.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bb2f9da6d4c0f428).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578)

  **Форма вызова [`crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis128l.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-128)

  Источник: [crypto_aead_aegis128l.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L73) · [aead_aegis128l.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_234561cac11a3d0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5843)

  **Форма вызова [`crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5843):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis128l.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-61)

  Источник: [crypto_aead_aegis128l.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L37) · [aead_aegis128l.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6aaebc68b25450fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5691)

  **Форма вызова [`crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5691):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis128l.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-107)

  Источник: [crypto_aead_aegis128l.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L60) · [aead_aegis128l.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7255e8edc44b6748).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7135)

  **Форма вызова [`crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7135):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis128l.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-25)

  Источник: [crypto_aead_aegis128l.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2154608646f83f89).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9086)

  **Форма вызова [`crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9086):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis128l.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-55)

  Источник: [crypto_aead_aegis128l.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L85) · [aead_aegis128l.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de6a1d52380ed173).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7140)

  **Форма вызова [`crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7140):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis128l.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-49)

  Источник: [crypto_aead_aegis128l.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fef71fa88ace208b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7145)

  **Форма вызова [`crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7145):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis128l.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-37)

  Источник: [crypto_aead_aegis128l.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_54ea105d344882e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7150)

  **Форма вызова [`crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7150):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis128l.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-31)

  Источник: [crypto_aead_aegis128l.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c107613b09acc96d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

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

[Пример LMX](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L57)

Статус исполнения проверок: `NOT_RUN`.

### AEGIS-256

Функции семейства используют согласованные размеры ключа, nonce и tag выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `npub`, `nsec` | Ключ `k` и nonce `npub` имеют по 32 байт; `nsec` передаётся как NULL. Для нового сообщения nonce при том же ключе должен быть новым. |
| `m`, `mlen`, `c`, `clen` | Encrypt читает `m` и записывает `c`; decrypt читает `c` и записывает `m`. Длины задаются в байтах. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются и передаются при decrypt без изменения. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | `mac` — 32 байта. Combined-форма добавляет их к шифротексту, detached записывает отдельно в `mac`. Выходные указатели сообщают записанные длины. |

- [`crypto\crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7155)

  **Форма вызова [`crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7155):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-43)

  Источник: [crypto_aead_aegis256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dc13ee77f628a020).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6115)

  **Форма вызова [`crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6115):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis256.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-84)

  Источник: [crypto_aead_aegis256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L48) · [aead_aegis256.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_814b28e26d3a9c7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5594)

  **Форма вызова [`crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5594):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-128)

  Источник: [crypto_aead_aegis256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L73) · [aead_aegis256.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_117aacd77d669751).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5859)

  **Форма вызова [`crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5859):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis256.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-61)

  Источник: [crypto_aead_aegis256.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L37) · [aead_aegis256.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_08e00cdf68ae9da6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5710)

  **Форма вызова [`crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5710):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis256.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-107)

  Источник: [crypto_aead_aegis256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L60) · [aead_aegis256.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_020973d48fb59b38).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7160)

  **Форма вызова [`crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7160):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis256.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-25)

  Источник: [crypto_aead_aegis256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1c0408165a18996b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9106)

  **Форма вызова [`crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9106):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aegis256.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-55)

  Источник: [crypto_aead_aegis256.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L85) · [aead_aegis256.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_729726f8cfa5fa76).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7165)

  **Форма вызова [`crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7165):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis256.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-49)

  Источник: [crypto_aead_aegis256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_50180cee47645ce1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170)

  **Форма вызова [`crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis256.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-37)

  Источник: [crypto_aead_aegis256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_51feb6f7f1474102).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175)

  **Форма вызова [`crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aegis256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-31)

  Источник: [crypto_aead_aegis256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9941f525f490b834).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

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

- [`crypto\crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180)

  **Форма вызова [`crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aes256gcm.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-27)

  Источник: [crypto_aead_aes256gcm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_44903bc0a496862b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3273)

  -- Интерфейс предварительных вычислений --

  **Форма вызова [`crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3273):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_beforenm(input_ctx_ input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-100) · [aead_aes256gcm_aesni.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-720) · [aead_aes256gcm_armcrypto.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-772)

  Источник: [crypto_aead_aes256gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L115) · [crypto_aead_aes256gcm.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f1a782b1d1592e1a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6130)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6130):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-90) · [aead_aes256gcm_aesni.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-989) · [aead_aes256gcm_armcrypto.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-1041)

  Источник: [crypto_aead_aes256gcm.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L79) · [aead_aes256gcm_aesni.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_452a85bc83404297).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L6072)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L6072):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_afternm(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-141) · [aead_aes256gcm_aesni.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-943) · [aead_aes256gcm_armcrypto.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-995)

  Источник: [crypto_aead_aes256gcm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55449e33353daba1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5610)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5610):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-79) · [aead_aes256gcm_aesni.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-966) · [aead_aes256gcm_armcrypto.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-1018)

  Источник: [crypto_aead_aes256gcm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L104) · [aead_aes256gcm_aesni.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7e54e538c7886dba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5490)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5490):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-130) · [aead_aes256gcm_aesni.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-898) · [aead_aes256gcm_armcrypto.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-950)

  Источник: [crypto_aead_aes256gcm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_350e1a52217d7469).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5875)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5875):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-69) · [aead_aes256gcm_aesni.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-779) · [aead_aes256gcm_armcrypto.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-831)

  Источник: [crypto_aead_aes256gcm.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L67) · [aead_aes256gcm_aesni.c:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9d467006fe7aaf24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5949)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5949):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_afternm(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-119) · [aead_aes256gcm_aesni.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-819) · [aead_aes256gcm_armcrypto.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-871)

  Источник: [crypto_aead_aes256gcm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2750d89a355efd84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5729)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5729):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-58) · [aead_aes256gcm_aesni.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-797) · [aead_aes256gcm_armcrypto.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-849)

  Источник: [crypto_aead_aes256gcm.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L91) · [aead_aes256gcm_aesni.c:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b464d8ca7acf549c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5814)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5814):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-107) · [aead_aes256gcm_aesni.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-737) · [aead_aes256gcm_armcrypto.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-789)

  Источник: [crypto_aead_aes256gcm.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_34de0f0bf802107f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L7092)

  **Форма вызова [`crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L7092):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_is_available()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-152) · [aead_aes256gcm_aesni.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-1011) · [aead_aes256gcm_armcrypto.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-1063)

  Источник: [crypto_aead_aes256gcm.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d1efa0bec8bfba28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185)

  **Форма вызова [`crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aes256gcm.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-9)

  Источник: [crypto_aead_aes256gcm.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5337de51a218b22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9126)

  **Форма вызова [`crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9126):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_aes256gcm.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-45)

  Источник: [crypto_aead_aes256gcm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L172) · [aead_aes256gcm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aead_aes256gcm.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5add172d04cf8753).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7190)

  **Форма вызова [`crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7190):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aes256gcm.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-39)

  Источник: [crypto_aead_aes256gcm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_12161dbaef549de4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195)

  **Форма вызова [`crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aes256gcm.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-21)

  Источник: [crypto_aead_aes256gcm.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b00bbf2c9a875b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200)

  **Форма вызова [`crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aes256gcm.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-15)

  Источник: [crypto_aead_aes256gcm.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e5cf7986cad45b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205)

  **Форма вызова [`crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_aes256gcm.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-33)

  Источник: [crypto_aead_aes256gcm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f87534e6d17b012).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16633)

  Эта function выполняет расшифровку buffer с аутентификацией CCM.

  **Результат:** `0` об успехе. Это указывает на то, что сообщение является подлинным.
  #MBEDTLS_ERR_CCM_AUTH_FAILED, если тег не соответствует.
  error code, зависящий от шифрования, при сбое вычислений.

  **Форма вызова [`mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16633):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-633)

  Источник: [ccm.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L228) · [ccm.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c379d272b1dbe832).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16694)

  Эта function шифрует buffer с помощью CCM.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16694):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-572)

  Источник: [ccm.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L137) · [ccm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5daeae7aa31bec4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16595)

  Эта function завершает операцию CCM и генерирует тег аутентификации.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16595):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_finish(input_ctx input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-474)

  Источник: [ccm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L478) · [ccm.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_856a34175481d6ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24521)

  Эта function освобождает и очищает указанный context CCM и базовый подконтекст шифрования.

  **Форма вызова [`mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24521):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-100)

  Источник: [ccm.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L97) · [ccm.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_826438a1c0b8076c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24528)

  Эта function инициализирует указанный context CCM, чтобы сделать ссылки действительными и подготовить context для mbedtls_ccm_setkey() или mbedtls_ccm_free().

  **Форма вызова [`mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24528):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-47)

  Источник: [ccm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L44) · [ccm.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b4fe0f6b5c9a82b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11527)

  Процедура проверки CCM.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11527):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-694)

  Источник: [ccm.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L513) · [ccm.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f830c39cb741946).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L16738)

  Эта function объявляет длину сообщения и дополнительные данные для операции шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L16738):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_set_lengths(input_ctx input_total_ad_len input_plaintext_len input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-262)

  Источник: [ccm.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L344) · [ccm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cfa8cb4694051493).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16576)

  Эта function инициализирует context CCM, заданный в parameter ctx, и устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16576):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-52)

  Источник: [ccm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L110) · [ccm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_71af5f67150fa318).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16657)

  Эта function выполняет расшифровку buffer с аутентификацией CCM*.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_AUTH_FAILED, если тег не соответствует.
  error code, зависящий от шифрования, при сбое вычислений.

  **Форма вызова [`mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16657):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-622)

  Источник: [ccm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L265) · [ccm.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_851434f41b570862).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16717)

  Эта function шифрует buffer с помощью CCM*.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16717):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-562)

  Источник: [ccm.c:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L559) · [ccm.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ecfd0bf9d5951bd4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16558)

  Эта function запускает операцию шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16558):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-224)

  Источник: [ccm.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L311) · [ccm.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d05edd02ef10b834).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16537)

  Эта function передает input buffer в текущую операцию шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16537):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update(input_ctx input_input input_input_len input_output input_output_size input_output_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-360)

  Источник: [ccm.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L410) · [ccm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7036f913bdf43220).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16510)

  Эта function передает input buffer в качестве связанных данных (аутентифицированных, но не зашифрованных данных) в операции шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16510):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update_ad(input_ctx input_ad input_ad_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ccm.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-291)

  Источник: [ccm.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L376) · [ccm.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b79ba3582d6c43b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18893)

  Эта function выполняет расшифровку buffer с аутентификацией GCM.

  **Результат:** `0` в случае успеха и аутентификации.
  #MBEDTLS_ERR_GCM_AUTH_FAILED, если тег не соответствует.
  #MBEDTLS_ERR_GCM_BAD_INPUT, если длины или pointer недействительны, или error code, специфичный для шифрования, если расшифровка не удалась.

  **Форма вызова [`mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18893):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_add input_add_len input_tag input_tag_len input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-738)

  Источник: [gcm.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L177) · [gcm.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4303ee9c141970c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L18808)

  Эта function выполняет шифрование или дешифрование buffer GCM.

  **Результат:** `0`, если шифрование или дешифрование прошли успешно. Обратите внимание, что в режиме #MBEDTLS_GCM_DECRYPT это не означает, что данные являются подлинными.
  #MBEDTLS_ERR_GCM_BAD_INPUT, если длины или pointer недопустимы, или error code, специфичный для шифрования, если шифрование или дешифрование не удалось.

  **Форма вызова [`mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L18808):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_crypt_and_tag(input_ctx input_mode input_length input_iv input_iv_len input_add input_add_len input_input input_output input_tag_len input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-703)

  Источник: [gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L115) · [gcm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ed280348cacf334).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18856)

  Эта function завершает операцию GCM и генерирует тег аутентификации.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_GCM_BAD_INPUT при сбое:
  недопустимое значение `tag_len` или `output_size` слишком мало.

  **Форма вызова [`mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18856):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_finish(input_ctx input_output input_output_size input_output_length input_tag input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-650)

  Источник: [gcm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L323) · [gcm.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cddac87033a31018).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24846)

  Эта function очищает context GCM и базовый подконтекст шифрования.

  **Форма вызова [`mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24846):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-770)

  Источник: [gcm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L361) · [gcm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_47c86a9f37bfd538).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24853)

  Эта function инициализирует указанный context GCM, чтобы сделать ссылки действительными, и подготавливает context для mbedtls_gcm_setkey() или mbedtls_gcm_free().

  **Форма вызова [`mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24853):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-53)

  Источник: [gcm.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L50) · [gcm.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_874d116791a59263).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11583)

  Процедура проверки GCM.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11583):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-1017)

  Источник: [gcm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L372) · [gcm.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f0ce30c2fc301d50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L18827)

  Эта function связывает context GCM с алгоритмом шифрования и ключом.

  **Результат:** `0` об успехе.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L18827):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-162)

  Источник: [gcm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L94) · [gcm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93a2e4d9f1081363).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18765)

  Эта function запускает операцию шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18765):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-377)

  Источник: [gcm.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L223) · [gcm.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2f0a323bc9ba28e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L18746)

  Эта function передает input buffer в текущую операцию шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_GCM_BAD_INPUT при сбое:
  Общая длина ввода слишком велика, обнаружено неподдерживаемое перекрытие buffer ввода/вывода или `output_size` слишком мал.

  **Форма вызова [`mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L18746):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update(input_ctx input_input input_input_length input_output input_output_size input_output_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-564)

  Источник: [gcm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L265) · [gcm.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91f74ad023313bd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18719)

  Эта function передает input buffer в качестве связанных данных (аутентифицированных, но не зашифрованных данных) в операции шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18719):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update_ad(input_ctx input_add input_add_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gcm.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-467)

  Источник: [gcm.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L450) · [gcm.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b97311855f4c5ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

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

- [`crypto\crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7210)

  **Форма вызова [`crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7210):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-387)

  Источник: [crypto_aead_chacha20poly1305.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec6b500cab4b0b8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6145)

  **Форма вызова [`crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6145):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-218)

  Источник: [crypto_aead_chacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L128) · [aead_chacha20poly1305.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4b7373d84e33805e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5626)

  **Форма вызова [`crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5626):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-167)

  Источник: [crypto_aead_chacha20poly1305.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L153) · [aead_chacha20poly1305.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00a8cb4abd18f3be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5891)

  **Форма вызова [`crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5891):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-61)

  Источник: [crypto_aead_chacha20poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L116) · [aead_chacha20poly1305.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ceba091c0f8ab8aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5748)

  **Форма вызова [`crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5748):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-21)

  Источник: [crypto_aead_chacha20poly1305.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L140) · [aead_chacha20poly1305.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7ca1f5f2c43f85f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7215)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7215):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-351)

  Источник: [crypto_aead_chacha20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e07036557a8bbd2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6160)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6160):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-303)

  Источник: [crypto_aead_chacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L52) · [aead_chacha20poly1305.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cd0e8b1931f5a43c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5642)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5642):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-248)

  Источник: [crypto_aead_chacha20poly1305.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L77) · [aead_chacha20poly1305.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c57a7db260736bf5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5907)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5907):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-136)

  Источник: [crypto_aead_chacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L40) · [aead_chacha20poly1305.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0cedb5d10010128c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5767)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5767):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-92)

  Источник: [crypto_aead_chacha20poly1305.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L64) · [aead_chacha20poly1305.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3f177981f2947abb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7221)

  -- Конструкция IETF ChaCha20-Poly1305 с одноразовым номером 96 и внутренним счетчиком 32 --

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7221):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-333)

  Источник: [crypto_aead_chacha20poly1305.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L14) · [crypto_aead_chacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4760d4992a0c11b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9166)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9166):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-363)

  Источник: [crypto_aead_chacha20poly1305.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L89) · [aead_chacha20poly1305.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ef5575b85e0ed58f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7226)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7226):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-357)

  Источник: [crypto_aead_chacha20poly1305.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0acf9f8bb81a184e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7231)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7231):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-339)

  Источник: [crypto_aead_chacha20poly1305.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e5b66c71123bc8d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7236)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7236):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-345)

  Источник: [crypto_aead_chacha20poly1305.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_52eb74c033f5628e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7242)

  -- Оригинальная конструкция ChaCha20-Poly1305 с одноразовым номером 64 и внутренним счетчиком 64 --

  **Форма вызова [`crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7242):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-369)

  Источник: [crypto_aead_chacha20poly1305.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L92) · [crypto_aead_chacha20poly1305.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aba3d3ddede0c026).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9146)

  **Форма вызова [`crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9146):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_chacha20poly1305.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-399)

  Источник: [crypto_aead_chacha20poly1305.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L165) · [aead_chacha20poly1305.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8c3d884aa974354e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7247)

  **Форма вызова [`crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7247):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-393)

  Источник: [crypto_aead_chacha20poly1305.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_32a4e02e87c4643f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7252)

  **Форма вызова [`crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7252):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-375)

  Источник: [crypto_aead_chacha20poly1305.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5ebb345bc12dc41d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7257)

  **Форма вызова [`crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7257):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_chacha20poly1305.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-381)

  Источник: [crypto_aead_chacha20poly1305.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5016d86443e6d096).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7262)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7262):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_xchacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-248)

  Источник: [crypto_aead_xchacha20poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7806ee22f48ef193).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6175)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6175):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_xchacha20poly1305.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-200)

  Источник: [crypto_aead_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L48) · [aead_xchacha20poly1305.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e1ebe79f80a49c2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5658)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5658):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_xchacha20poly1305.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-176)

  Источник: [crypto_aead_xchacha20poly1305.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L73) · [aead_xchacha20poly1305.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6696d433f10c6184).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5923)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5923):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_xchacha20poly1305.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-148)

  Источник: [crypto_aead_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L36) · [aead_xchacha20poly1305.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_428380fd298fb245).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5786)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5786):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_xchacha20poly1305.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-122)

  Источник: [crypto_aead_xchacha20poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L60) · [aead_xchacha20poly1305.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_43e86c805b324b8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7267)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7267):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_xchacha20poly1305.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-230)

  Источник: [crypto_aead_xchacha20poly1305.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_736ce6f9652cffca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9186)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9186):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aead_xchacha20poly1305.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-260)

  Источник: [crypto_aead_xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L85) · [aead_xchacha20poly1305.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_163470819bd10f6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7272)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7272):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_xchacha20poly1305.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-254)

  Источник: [crypto_aead_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7476a5909975ffaf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7277)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7277):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_npubbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_xchacha20poly1305.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-236)

  Источник: [crypto_aead_xchacha20poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c997018cc8004543).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7282)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7282):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [aead_xchacha20poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-242)

  Источник: [crypto_aead_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9e9751b53d527f68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5549)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5549):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretbox_xchacha20poly1305.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-19)

  Источник: [crypto_secretbox_xchacha20poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L49) · [secretbox_xchacha20poly1305.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_90adee2b03990c5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5051)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5051):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_easy(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretbox_xchacha20poly1305.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-75)

  Источник: [crypto_secretbox_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L33) · [secretbox_xchacha20poly1305.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_acbaf4d945e6004a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8396)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8396):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xchacha20poly1305.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-159)

  Источник: [crypto_secretbox_xchacha20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec2818a1186acc56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8401)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8401):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_macbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xchacha20poly1305.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-171)

  Источник: [crypto_secretbox_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6f81f4e6582f5ed2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8406)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8406):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xchacha20poly1305.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-177)

  Источник: [crypto_secretbox_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_05d0d678723038d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8411)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8411):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xchacha20poly1305.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-165)

  Источник: [crypto_secretbox_xchacha20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2da6d858905c496d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4649)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4649):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretbox_xchacha20poly1305.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-89)

  Источник: [crypto_secretbox_xchacha20poly1305.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L58) · [secretbox_xchacha20poly1305.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c378a6708ba4044e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5235)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5235):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretbox_xchacha20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-144)

  Источник: [crypto_secretbox_xchacha20poly1305.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L41) · [secretbox_xchacha20poly1305.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b91931ceab6b49a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L5063)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L5063):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-8)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L34) · [secretbox_xsalsa20poly1305.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_04f9902e451073bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8417)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8417):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_boxzerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-70)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L53) · [crypto_secretbox_xsalsa20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a00a65d01672793).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8422)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8422):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-52)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30b06352fbb6d978).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9687)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9687):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-88)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L50) · [secretbox_xsalsa20poly1305.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7d1155d5b06310e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8427)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8427):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_macbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-76)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6290ff64d5d84300).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8432)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8432):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-82)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de64e3701bbda3a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8437)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8437):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-58)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ffb4bf0d877aebc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L5247)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L5247):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_open(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-27)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L42) · [secretbox_xsalsa20poly1305.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_df53f2eedb95e476).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8442)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8442):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_zerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretbox_xsalsa20poly1305.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-64)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_21db877a58a73f53).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16876)

  Эта function выполняет полную расшифровку с аутентификацией ChaCha20-Poly1305 с использованием ранее установленного ключа.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_AUTH_FAILED, если данные не являются подлинными.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `length` приведет к переносу счетчика битовых блоков 32.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16876):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_auth_decrypt(input_ctx input_length input_nonce input_aad input_aad_len input_tag input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-300)

  Источник: [chachapoly.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L300) · [chachapoly.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c1bb3fc667f9c8c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16908)

  Эта function выполняет полное шифрование с аутентификацией ChaCha20-Poly1305 с использованием ранее установленного ключа.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `length` приведет к переносу счетчика битовых блоков 32.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16908):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_encrypt_and_tag(input_ctx input_length input_nonce input_aad input_aad_len input_input input_output input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-286)

  Источник: [chachapoly.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L259) · [chachapoly.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bca474ceb7b98998).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16945)

  Эта function завершила операцию ChaCha20-Poly1305 и сгенерировала MAC (тег аутентификации).

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16945):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_finish(input_ctx input_mac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-213)

  Источник: [chachapoly.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L240) · [chachapoly.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c33ca3b1bc59eabc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L24556)

  Эта function освобождает и очищает указанный context ChaCha20-Poly1305.

  **Форма вызова [`mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L24556):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-82)

  Источник: [chachapoly.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L106) · [chachapoly.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e1d6ef8e16f58108).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L24562)

  Эта function инициализирует указанный context ChaCha20-Poly1305.

  **Форма вызова [`mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L24562):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-72)

  Источник: [chachapoly.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L62) · [chachapoly.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0df41f23fb91b4ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11541)

  Процедура проверки ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11541):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-436)

  Источник: [chachapoly.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L338) · [chachapoly.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7fbceb1925cdd5a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16825)

  Эта function устанавливает симметричный cryptographic key ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16825):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_setkey(input_ctx input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-96)

  Источник: [chachapoly.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L115) · [chachapoly.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fc8ba7588a1e548d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16810)

  Эта function запускает операцию шифрования или дешифрования ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16810):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_starts(input_ctx input_nonce input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-106)

  Источник: [chachapoly.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L129) · [chachapoly.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90086349242cccab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L16930)

  Таким образом, function передает данные для шифрования или дешифрования в текущую операцию ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `len` приведет к переносу счетчика битовых блоков 32.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L16930):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update(input_ctx input_len input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-158)

  Источник: [chachapoly.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L201) · [chachapoly.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_62921816204578c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L16844)

  Эта function передает дополнительные данные для аутентификации в текущую операцию ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_POLY1305_BAD_INPUT_DATA, если `ctx` или `aad` — это NULL.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена, или если AAD был завершен.

  **Форма вызова [`mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L16844):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update_aad(input_ctx input_aad input_aad_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [chachapoly.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-145)

  Источник: [chachapoly.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L158) · [chachapoly.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ba54ff7fcc024c7a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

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

- [`crypto\crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L27227)

  **Форма вызова [`crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L27227):**

  ```lm2
  crypto\monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2915)

  Источник: [monocypher.h:105](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_65d0083669bd7a23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_init_djb](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

- [`crypto\crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L27240)

  **Форма вызова [`crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L27240):**

  ```lm2
  crypto\monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2923)

  Источник: [monocypher.h:107](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9d25129663d315e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_init_ietf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

- [`crypto\crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L27214)

  **Форма вызова [`crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L27214):**

  ```lm2
  crypto\monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2907)

  Источник: [monocypher.h:103](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9651e5e3be7c7a79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_init_x](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

- [`crypto\crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L27650)

  **Форма вызова [`crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L27650):**

  ```lm2
  crypto\monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2963)

  Источник: [monocypher.h:82](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_227491c20a823ef3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_lock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

- [`crypto\crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L27262)

  **Форма вызова [`crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L27262):**

  ```lm2
  crypto\monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2944)

  Источник: [monocypher.h:115](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_0316a740b1025af2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_read](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

- [`crypto\crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L27452)

  **Форма вызова [`crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L27452):**

  ```lm2
  crypto\monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2974)

  Источник: [monocypher.h:88](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_7adfb907ea5532f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_unlock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

- [`crypto\crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L27283)

  **Форма вызова [`crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L27283):**

  ```lm2
  crypto\monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2931)

  Источник: [monocypher.h:110](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8a83be9eb1a02676).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_aead_write](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

- [`crypto\crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L5031)

  **Форма вызова [`crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L5031):**

  ```lm2
  crypto\libsodium\crypto_secretbox(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_secretbox.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-48)

  Источник: [crypto_secretbox.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L79) · [crypto_secretbox.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f10e1bec0a0c406).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371)

  **Форма вызова [`crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371):**

  ```lm2
  crypto\libsodium\crypto_secretbox_boxzerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_secretbox.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-24)

  Источник: [crypto_secretbox.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f1c42a2e6bfe928e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5536)

  **Форма вызова [`crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5536):**

  ```lm2
  crypto\libsodium\crypto_secretbox_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_secretbox_easy.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-17)

  Источник: [crypto_secretbox.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L48) · [crypto_secretbox_easy.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f76ba4d2ebabf72a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5040)

  **Форма вызова [`crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5040):**

  ```lm2
  crypto\libsodium\crypto_secretbox_easy(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_secretbox_easy.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-71)

  Источник: [crypto_secretbox.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L37) · [crypto_secretbox_easy.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec4583545c41e0fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8376)

  **Форма вызова [`crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8376):**

  ```lm2
  crypto\libsodium\crypto_secretbox_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_secretbox.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-6)

  Источник: [crypto_secretbox.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e3c943d64ee5de6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9667)

  **Форма вызова [`crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9667):**

  ```lm2
  crypto\libsodium\crypto_secretbox_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_secretbox.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-64)

  Источник: [crypto_secretbox.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L65) · [crypto_secretbox.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e5f28845d38ea58).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8381)

  **Форма вызова [`crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8381):**

  ```lm2
  crypto\libsodium\crypto_secretbox_macbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_secretbox.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-30)

  Источник: [crypto_secretbox.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_892145b3988c65f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8386)

  **Форма вызова [`crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8386):**

  ```lm2
  crypto\libsodium\crypto_secretbox_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_secretbox.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-36)

  Источник: [crypto_secretbox.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_adf7766535931a6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8391)

  **Форма вызова [`crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8391):**

  ```lm2
  crypto\libsodium\crypto_secretbox_noncebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_secretbox.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-12)

  Источник: [crypto_secretbox.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a932b334201e64dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L5213)

  **Форма вызова [`crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L5213):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_secretbox.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-56)

  Источник: [crypto_secretbox.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L84) · [crypto_secretbox.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1889b68b0fbca317).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4636)

  **Форма вызова [`crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4636):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_secretbox_easy.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-83)

  Источник: [crypto_secretbox.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L56) · [crypto_secretbox_easy.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9f91ce49971552f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5223)

  **Форма вызова [`crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5223):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_easy(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_secretbox_easy.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-138)

  Источник: [crypto_secretbox.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L42) · [crypto_secretbox_easy.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ac9f204d57e340d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7069)

  **Форма вызова [`crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7069):**

  ```lm2
  crypto\libsodium\crypto_secretbox_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_secretbox.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-42)

  Источник: [crypto_secretbox.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_443ecbd2bfb9e203).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8448)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8448):**

  ```lm2
  crypto\libsodium\crypto_secretbox_zerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_secretbox.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-18)

  Источник: [crypto_secretbox.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L68) · [crypto_secretbox.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dee361a7066b698f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25272)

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

  **Форма вызова [`psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25272):**

  ```lm2
  crypto\mbedtls\psa_aead_abort(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5634)

  Источник: [psa_crypto.c:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5633) · [crypto.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5714df27aa61bc07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13571)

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

  **Форма вызова [`psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13571):**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_ciphertext input_ciphertext_length input_plaintext input_plaintext_size input_plaintext_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:4997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4997)

  Источник: [crypto.h:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2136) · [crypto.h:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1ed3d0bde58cbc46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21226)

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

  **Форма вызова [`psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21226):**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt_setup(input_operation input_key input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5195)

  Источник: [psa_crypto.c:5194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5194) · [crypto.h:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9a804508be282d55).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13614)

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

  **Форма вызова [`psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13614):**

  ```lm2
  crypto\mbedtls\psa_aead_encrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_plaintext input_plaintext_length input_ciphertext input_ciphertext_size input_ciphertext_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4931)

  Источник: [crypto.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2060) · [crypto.h:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ab6a32337b55d92d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21244)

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

  **Форма вызова [`psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21244):**

  ```lm2
  crypto\mbedtls\psa_aead_encrypt_setup(input_operation input_key input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5187)

  Источник: [psa_crypto.c:5186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5186) · [crypto.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c4e9f06ddd23307).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21338)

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

  **Форма вызова [`psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21338):**

  ```lm2
  crypto\mbedtls\psa_aead_finish(input_operation input_ciphertext input_ciphertext_size input_ciphertext_length input_tag input_tag_size input_tag_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5538)

  Источник: [psa_crypto.c:5537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5537) · [crypto.h:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a478072b569e31b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21267)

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

  **Форма вызова [`psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21267):**

  ```lm2
  crypto\mbedtls\psa_aead_generate_nonce(input_operation input_nonce input_nonce_size input_nonce_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5238)

  Источник: [psa_crypto.c:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5237) · [crypto.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_85ead072fec7edea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23222)

  Возвращает начальное значение для object операции AEAD.

  **Форма вызова [`psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23222):**

  ```lm2
  crypto\mbedtls\psa_aead_operation_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [crypto_struct.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-192)

  Источник: [crypto.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2250) · [crypto.h:2252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_88e4c4dc89cdedee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L21359)

  Объявите длину сообщения и дополнительные данные для AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT По крайней мере одна из длин неприемлема для выбранного алгоритма.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, а psa_aead_update_ad() и psa_aead_update() еще не должны быть вызваны), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L21359):**

  ```lm2
  crypto\mbedtls\psa_aead_set_lengths(input_operation input_ad_length input_plaintext_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5323)

  Источник: [psa_crypto.c:5322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5322) · [crypto.h:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1f24662b2c8e3974).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21167)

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

  **Форма вызова [`psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21167):**

  ```lm2
  crypto\mbedtls\psa_aead_set_nonce(input_operation input_nonce input_nonce_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5301)

  Источник: [psa_crypto.c:5299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5299) · [crypto.h:2430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7c72fe519f0a209c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L21201)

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

  **Форма вызова [`psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L21201):**

  ```lm2
  crypto\mbedtls\psa_aead_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5451)

  Источник: [psa_crypto.c:5449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5449) · [crypto.h:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ffb3c0ccbbbd0dc5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L21147)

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

  **Форма вызова [`psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L21147):**

  ```lm2
  crypto\mbedtls\psa_aead_update_ad(input_operation input_input input_input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5394)

  Источник: [psa_crypto.c:5393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5393) · [crypto.h:2516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_eaee7d69ca8c9502).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L21302)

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

  **Форма вызова [`psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L21302):**

  ```lm2
  crypto\mbedtls\psa_aead_verify(input_operation input_plaintext input_plaintext_size input_plaintext_length input_tag input_tag_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:5592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5592)

  Источник: [psa_crypto.c:5590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5590) · [crypto.h:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_42cd6bb114231ebc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Поток защищённых сообщений

Состояние потока связывает последовательные сообщения; push и pull обрабатывают отправку и приём.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `k`, `header` | Key — 32 байта. `init_push` создаёт `state` и `header`[24]; получатель передаёт этот `header` в init_pull с тем же ключом. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push читает сообщение и добавляет 17 байтов к ciphertext; pull восстанавливает plaintext. Длины — байты, указатели *_p получают записанный размер. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются для отдельного сообщения; pull получает те же байты. |
| `tag`, `tag_p` | Это тег типа сообщения: MESSAGE, PUSH, REKEY или FINAL. Push получает `tag`, pull записывает его в `tag_p`; MAC обрабатывается внутри ciphertext. |

- [`crypto\crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L8453)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L8453):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_abytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-271)

  Источник: [crypto_secretstream_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_129ebac4408885bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8458)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8458):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-277)

  Источник: [crypto_secretstream_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2626b7d5dec43b92).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3808)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3808):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_pull(input_state input_header input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretstream_xchacha20poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-68)

  Источник: [crypto_secretstream_xchacha20poly1305.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_53d0f60891f050ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3870)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3870):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_push(input_state input_header input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretstream_xchacha20poly1305.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-43)

  Источник: [crypto_secretstream_xchacha20poly1305.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b64db7543d27a40d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8463)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8463):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-283)

  Источник: [crypto_secretstream_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_94231f0d2a95bb91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9716)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9716):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretstream_xchacha20poly1305.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-36)

  Источник: [crypto_secretstream_xchacha20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e7e41a104bdb9b2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8468)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8468):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-289)

  Источник: [crypto_secretstream_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a015ac5d27bc007).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3832)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3832):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_pull(input_state input_m input_mlen_p input_tag_p input_c input_clen input_ad input_adlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretstream_xchacha20poly1305.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-180)

  Источник: [crypto_secretstream_xchacha20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_152e09fea7aeacef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3856)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3856):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_push(input_state input_c input_clen_p input_m input_mlen input_ad input_adlen input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretstream_xchacha20poly1305.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-111)

  Источник: [crypto_secretstream_xchacha20poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b24ee97ff44b32cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8888)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8888):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_rekey(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [secretstream_xchacha20poly1305.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-83)

  Источник: [crypto_secretstream_xchacha20poly1305.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ca372a9e9888eb6f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8473)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8473):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-265)

  Источник: [crypto_secretstream_xchacha20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9803c6142137e14e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8750)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8750):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_final()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-313)

  Источник: [crypto_secretstream_xchacha20poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9df39aa25ba84d7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8755)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8755):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_message()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-295)

  Источник: [crypto_secretstream_xchacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_922c8d4c5faac1d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8760)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8760):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_push()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-301)

  Источник: [crypto_secretstream_xchacha20poly1305.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8c73247af09ee71).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8765)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8765):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [secretstream_xchacha20poly1305.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-307)

  Источник: [crypto_secretstream_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ac611aa1cc7f12b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
