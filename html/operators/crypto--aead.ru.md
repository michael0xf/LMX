# Аутентифицированное шифрование

Аутентифицированное шифрование — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `crypto`.

AEAD одновременно шифрует сообщение и проверяет его подлинность. Дополнительные данные участвуют в проверке, но сохраняются открытыми. Вариант detached хранит tag отдельно от ciphertext; остальные соответствующие варианты помещают его вместе с зашифрованным сообщением.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2128) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9883) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25604) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto.crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6438)

  **Пример LMX:**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_abytes()
  ```

  Ожидаемый результат — `32`.

  **Форма вызова [`crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6438):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_abytes()
  ```

  **Реализация C:** [aead_aegis128l.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-43)

  Источник: [crypto_aead_aegis128l.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4ef88f9e4de8749e).

  <a id="reading-method-capi_4ef88f9e4de8749e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5385)

  **Форма вызова [`crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5385):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_aegis128l.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-84)

  Источник: [crypto_aead_aegis128l.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5363) · [aead_aegis128l.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bb2f9da6d4c0f428).

  <a id="reading-method-capi_bb2f9da6d4c0f428"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4872)

  **Форма вызова [`crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4872):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_aegis128l.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-128)

  Источник: [crypto_aead_aegis128l.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-73) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4851) · [aead_aegis128l.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_234561cac11a3d0a).

  <a id="reading-method-capi_234561cac11a3d0a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5130)

  **Форма вызова [`crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5130):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_aegis128l.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-61)

  Источник: [crypto_aead_aegis128l.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-37) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5108) · [aead_aegis128l.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6aaebc68b25450fb).

  <a id="reading-method-capi_6aaebc68b25450fb"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4982)

  **Форма вызова [`crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4982):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_aegis128l.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-107)

  Источник: [crypto_aead_aegis128l.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-60) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4957) · [aead_aegis128l.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7255e8edc44b6748).

  <a id="reading-method-capi_7255e8edc44b6748"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6443)

  **Форма вызова [`crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6443):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_keybytes()
  ```

  <a id="worked-capi_2154608646f83f89"></a>
  **Пример на LMX · `crypto_aead_aegis128l_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_aead_aegis128l_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_aead_aegis128l_keybytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [aead_aegis128l.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-25)

  Источник: [crypto_aead_aegis128l.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2154608646f83f89).

  <a id="reading-method-capi_2154608646f83f89"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8373)

  **Форма вызова [`crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8373):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_keygen(input_k)
  ```

  **Реализация C:** [aead_aegis128l.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-55)

  Источник: [crypto_aead_aegis128l.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:8368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8368) · [aead_aegis128l.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de6a1d52380ed173).

  <a id="reading-method-capi_de6a1d52380ed173"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6448)

  **Форма вызова [`crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6448):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_messagebytes_max()
  ```

  **Реализация C:** [aead_aegis128l.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-49)

  Источник: [crypto_aead_aegis128l.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fef71fa88ace208b).

  <a id="reading-method-capi_fef71fa88ace208b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6453)

  **Форма вызова [`crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6453):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_npubbytes()
  ```

  **Реализация C:** [aead_aegis128l.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-37)

  Источник: [crypto_aead_aegis128l.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_54ea105d344882e2).

  <a id="reading-method-capi_54ea105d344882e2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6458)

  **Форма вызова [`crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6458):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_nsecbytes()
  ```

  **Реализация C:** [aead_aegis128l.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=ru#line-31)

  Источник: [crypto_aead_aegis128l.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c107613b09acc96d).

  <a id="reading-method-capi_c107613b09acc96d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="example-capi_4ef88f9e4de8749e"></a>
#### Пример на LMX · `crypto_aead_aegis128l_abytes`

В одной записи хранятся 100 байтов данных и метка подлинности AEGIS-128L. Запросим у библиотеки длину метки в байтах.

```lm2
TaggedSize:
    return: size_t
    run:
        tagLength :size_t crypto.libsodium\crypto_aead_aegis128l_abytes()
        return: tagLength + 100
```

Метка занимает 32 байта, вместе с данными получается 132. Отдельные поля заголовка в этот размер не входят.

[`crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4ef88f9e4de8749e) · [Исходные данные](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L45) · [Проверка вызова](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L57)

**Практические примеры**

- [Проверить сообщение по ключевой контрольной метке](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#scenario-more_systems_sodium_authentication)

### AEGIS-256

Функции семейства используют согласованные размеры ключа, nonce и tag выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `npub`, `nsec` | Ключ `k` и nonce `npub` имеют по 32 байт; `nsec` передаётся как NULL. Для нового сообщения nonce при том же ключе должен быть новым. |
| `m`, `mlen`, `c`, `clen` | Encrypt читает `m` и записывает `c`; decrypt читает `c` и записывает `m`. Длины задаются в байтах. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются и передаются при decrypt без изменения. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | `mac` — 32 байта. Combined-форма добавляет их к шифротексту, detached записывает отдельно в `mac`. Выходные указатели сообщают записанные длины. |

- [`crypto.crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6463)

  **Форма вызова [`crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6463):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_abytes()
  ```

  <a id="worked-capi_dc13ee77f628a020"></a>
  **Пример на LMX · `crypto_aead_aegis256_abytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_aead_aegis256_abytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_aead_aegis256_abytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [aead_aegis256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-43)

  Источник: [crypto_aead_aegis256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dc13ee77f628a020).

  <a id="reading-method-capi_dc13ee77f628a020"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5400)

  **Форма вызова [`crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5400):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_aegis256.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-84)

  Источник: [crypto_aead_aegis256.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5363) · [aead_aegis256.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_814b28e26d3a9c7d).

  <a id="reading-method-capi_814b28e26d3a9c7d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4888)

  **Форма вызова [`crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4888):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_aegis256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-128)

  Источник: [crypto_aead_aegis256.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-73) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4851) · [aead_aegis256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_117aacd77d669751).

  <a id="reading-method-capi_117aacd77d669751"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5146)

  **Форма вызова [`crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5146):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_aegis256.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-61)

  Источник: [crypto_aead_aegis256.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-37) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5108) · [aead_aegis256.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_08e00cdf68ae9da6).

  <a id="reading-method-capi_08e00cdf68ae9da6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5001)

  **Форма вызова [`crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5001):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_aegis256.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-107)

  Источник: [crypto_aead_aegis256.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-60) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4957) · [aead_aegis256.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_020973d48fb59b38).

  <a id="reading-method-capi_020973d48fb59b38"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6468)

  **Форма вызова [`crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6468):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_keybytes()
  ```

  **Реализация C:** [aead_aegis256.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-25)

  Источник: [crypto_aead_aegis256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1c0408165a18996b).

  <a id="reading-method-capi_1c0408165a18996b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8383)

  **Форма вызова [`crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8383):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_keygen(input_k)
  ```

  **Реализация C:** [aead_aegis256.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-55)

  Источник: [crypto_aead_aegis256.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:8378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8378) · [aead_aegis256.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_729726f8cfa5fa76).

  <a id="reading-method-capi_729726f8cfa5fa76"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6473)

  **Форма вызова [`crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6473):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_messagebytes_max()
  ```

  **Реализация C:** [aead_aegis256.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-49)

  Источник: [crypto_aead_aegis256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_50180cee47645ce1).

  <a id="reading-method-capi_50180cee47645ce1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6478)

  **Форма вызова [`crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6478):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_npubbytes()
  ```

  **Реализация C:** [aead_aegis256.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-37)

  Источник: [crypto_aead_aegis256.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_51feb6f7f1474102).

  <a id="reading-method-capi_51feb6f7f1474102"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6483)

  **Форма вызова [`crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6483):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_nsecbytes()
  ```

  **Реализация C:** [aead_aegis256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=ru#line-31)

  Источник: [crypto_aead_aegis256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9941f525f490b834).

  <a id="reading-method-capi_9941f525f490b834"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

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

- [`crypto.crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6488)

  **Форма вызова [`crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6488):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_abytes()
  ```

  **Реализация C:** [aead_aes256gcm.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-27)

  Источник: [crypto_aead_aes256gcm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-51) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_44903bc0a496862b).

  <a id="reading-method-capi_44903bc0a496862b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L2600)

  -- Интерфейс предварительных вычислений --

  **Форма вызова [`crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L2600):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_beforenm(input_ctx_ input_k)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-100) · [aead_aes256gcm_aesni.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-720) · [aead_aes256gcm_armcrypto.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-772)

  Источник: [crypto_aead_aes256gcm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-115) · [LMX adapter: crypto.lm2:2592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2592) · [crypto_aead_aes256gcm.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-118) · [LMX adapter: crypto.lm2:2592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f1a782b1d1592e1a).

  <a id="reading-method-capi_f1a782b1d1592e1a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5415)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5415):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-90) · [aead_aes256gcm_aesni.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-989) · [aead_aes256gcm_armcrypto.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-1041)

  Источник: [crypto_aead_aes256gcm.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-79) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5363) · [aead_aes256gcm_aesni.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_452a85bc83404297).

  <a id="reading-method-capi_452a85bc83404297"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5358)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5358):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt_afternm(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_ctx_)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-141) · [aead_aes256gcm_aesni.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-943) · [aead_aes256gcm_armcrypto.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-995)

  Источник: [crypto_aead_aes256gcm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-135) · [LMX adapter: crypto.lm2:5337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55449e33353daba1).

  <a id="reading-method-capi_55449e33353daba1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4904)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4904):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-79) · [aead_aes256gcm_aesni.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-966) · [aead_aes256gcm_armcrypto.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-1018)

  Источник: [crypto_aead_aes256gcm.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-104) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4851) · [aead_aes256gcm_aesni.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7e54e538c7886dba).

  <a id="reading-method-capi_7e54e538c7886dba"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4789)

  **Форма вызова [`crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4789):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_ctx_)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-130) · [aead_aes256gcm_aesni.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-898) · [aead_aes256gcm_armcrypto.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-950)

  Источник: [crypto_aead_aes256gcm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-160) · [LMX adapter: crypto.lm2:4770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4770)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_350e1a52217d7469).

  <a id="reading-method-capi_350e1a52217d7469"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5162)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5162):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-69) · [aead_aes256gcm_aesni.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-779) · [aead_aes256gcm_armcrypto.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-831)

  Источник: [crypto_aead_aes256gcm.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-67) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5108) · [aead_aes256gcm_aesni.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9d467006fe7aaf24).

  <a id="reading-method-capi_9d467006fe7aaf24"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5235)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5235):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt_afternm(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-119) · [aead_aes256gcm_aesni.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-819) · [aead_aes256gcm_armcrypto.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-871)

  Источник: [crypto_aead_aes256gcm.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-123) · [LMX adapter: crypto.lm2:5215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2750d89a355efd84).

  <a id="reading-method-capi_2750d89a355efd84"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5020)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5020):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-58) · [aead_aes256gcm_aesni.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-797) · [aead_aes256gcm_armcrypto.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-849)

  Источник: [crypto_aead_aes256gcm.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-91) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4957) · [aead_aes256gcm_aesni.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b464d8ca7acf549c).

  <a id="reading-method-capi_b464d8ca7acf549c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5103)

  **Форма вызова [`crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5103):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-107) · [aead_aes256gcm_aesni.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-737) · [aead_aes256gcm_armcrypto.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-789)

  Источник: [crypto_aead_aes256gcm.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-147) · [LMX adapter: crypto.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5082)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_34de0f0bf802107f).

  <a id="reading-method-capi_34de0f0bf802107f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L6400)

  **Форма вызова [`crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L6400):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_is_available()
  ```

  **Реализация C — варианты исходников:** [aead_aes256gcm.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-152) · [aead_aes256gcm_aesni.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=ru#line-1011) · [aead_aes256gcm_armcrypto.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=ru#line-1063)

  Источник: [crypto_aead_aes256gcm.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-35) · [LMX adapter: crypto.lm2:6395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d1efa0bec8bfba28).

  <a id="reading-method-capi_d1efa0bec8bfba28"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6493)

  **Форма вызова [`crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6493):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_keybytes()
  ```

  **Реализация C:** [aead_aes256gcm.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-9)

  Источник: [crypto_aead_aes256gcm.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-39) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5337de51a218b22).

  <a id="reading-method-capi_a5337de51a218b22"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8393)

  **Форма вызова [`crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8393):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_keygen(input_k)
  ```

  **Реализация C:** [aead_aes256gcm.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-45)

  Источник: [crypto_aead_aes256gcm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-172) · [LMX adapter: crypto.lm2:8388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8388) · [aead_aes256gcm.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5add172d04cf8753).

  <a id="reading-method-capi_5add172d04cf8753"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6498)

  **Форма вызова [`crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6498):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_messagebytes_max()
  ```

  **Реализация C:** [aead_aes256gcm.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-39)

  Источник: [crypto_aead_aes256gcm.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_12161dbaef549de4).

  <a id="reading-method-capi_12161dbaef549de4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6503)

  **Форма вызова [`crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6503):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_npubbytes()
  ```

  **Реализация C:** [aead_aes256gcm.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-21)

  Источник: [crypto_aead_aes256gcm.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b00bbf2c9a875b7).

  <a id="reading-method-capi_0b00bbf2c9a875b7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6508)

  **Форма вызова [`crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6508):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_nsecbytes()
  ```

  **Реализация C:** [aead_aes256gcm.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-15)

  Источник: [crypto_aead_aes256gcm.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e5cf7986cad45b5).

  <a id="reading-method-capi_4e5cf7986cad45b5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6513)

  **Форма вызова [`crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6513):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_statebytes()
  ```

  **Реализация C:** [aead_aes256gcm.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=ru#line-33)

  Источник: [crypto_aead_aes256gcm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=ru#line-64) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f87534e6d17b012).

  <a id="reading-method-capi_7f87534e6d17b012"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14238)

  Эта function выполняет расшифровку buffer с аутентификацией CCM.

  **Результат:** `0` об успехе. Это указывает на то, что сообщение является подлинным.
  #MBEDTLS_ERR_CCM_AUTH_FAILED, если тег не соответствует.
  error code, зависящий от шифрования, при сбое вычислений.

  **Форма вызова [`mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14238):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  **Реализация C:** [ccm.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-633)

  Источник: [ccm.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-228) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14205) · [ccm.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-259) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14205)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c379d272b1dbe832).

  <a id="reading-method-capi_c379d272b1dbe832"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14298)

  Эта function шифрует buffer с помощью CCM.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14298):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  tag = `output` + `length`,  и убедитесь, что output buffer имеет ширину не менее `length` + `tag_len` .

  Примечание. Тег записывается в отдельный buffer. Чтобы объединить `tag` с `output`, как это сделано в RFC-3610:
  Counter с CBC-MAC (CCM) , , используйте

  </details>

  **Реализация C:** [ccm.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-572)

  Источник: [ccm.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-137) · [LMX adapter: crypto.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14267) · [ccm.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-173) · [LMX adapter: crypto.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5daeae7aa31bec4a).

  <a id="reading-method-capi_5daeae7aa31bec4a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14200)

  Эта function завершает операцию CCM и генерирует тег аутентификации.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14200):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_finish(input_ctx input_tag input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он завершает stream CCM и генерирует тег. Тег может иметь максимальную длину 16 byte.

  ctx находится в недопустимом состоянии, недопустимое значение `tag_len`, общий объем дополнительных данных, переданных в mbedtls_ccm_update_ad(), был меньше, чем общая длина дополнительных данных `total_ad_len`, переданных в mbedtls_ccm_set_lengths(), общий объем входных данных, переданных в mbedtls_ccm_update(), был меньше длины открытого текста plaintext_len передан в mbedtls_ccm_set_lengths().

  примечание: эта function еще не реализована в Mbed TLS.

  </details>

  **Реализация C:** [ccm.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-474)

  Источник: [ccm.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-478) · [LMX adapter: crypto.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14186) · [ccm.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-509) · [LMX adapter: crypto.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_856a34175481d6ea).

  <a id="reading-method-capi_856a34175481d6ea"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21812)

  Эта function освобождает и очищает указанный context CCM и базовый подконтекст шифрования.

  **Форма вызова [`mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21812):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свободный context

  </details>

  **Реализация C:** [ccm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-100)

  Источник: [ccm.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-97) · [ccm.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-128) · [LMX adapter: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21806)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_826438a1c0b8076c).

  <a id="reading-method-capi_826438a1c0b8076c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21819)

  Эта function инициализирует указанный context CCM, чтобы сделать ссылки действительными и подготовить context для mbedtls_ccm_setkey() или mbedtls_ccm_free().

  **Форма вызова [`mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21819):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [ccm.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-47)

  Источник: [ccm.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-44) · [ccm.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-101) · [LMX adapter: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21806)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b4fe0f6b5c9a82b6).

  <a id="reading-method-capi_b4fe0f6b5c9a82b6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10070)

  Процедура проверки CCM.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10070):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_self_test(input_verbose)
  ```

  <a id="worked-capi_9f830c39cb741946"></a>
  **Пример на LMX · `mbedtls_ccm_self_test`**

  Проверим `CCM` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_ccm_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [ccm.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-694)

  Источник: [ccm.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-513) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [ccm.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-519) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f830c39cb741946).

  <a id="reading-method-capi_9f830c39cb741946"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L14340)

  Эта function объявляет длину сообщения и дополнительные данные для операции шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L14340):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_set_lengths(input_ctx input_total_ad_len input_plaintext_len input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function и mbedtls_ccm_starts() необходимо вызывать перед вызовом mbedtls_ccm_update_ad() или mbedtls_ccm_update(). Эту function можно вызвать до или после mbedtls_ccm_starts().

  ctx находится в недопустимом состоянии, total_ad_len больше, чем `0xFF00.`.

  примечание: эта function еще не реализована в Mbed TLS.

  </details>

  **Реализация C:** [ccm.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-262)

  Источник: [ccm.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-344) · [LMX adapter: crypto.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14326) · [ccm.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-371) · [LMX adapter: crypto.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14326)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cfa8cb4694051493).

  <a id="reading-method-capi_cfa8cb4694051493"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14181)

  Эта function инициализирует context CCM, заданный в parameter ctx, и устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14181):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  **Реализация C:** [ccm.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-52)

  Источник: [ccm.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-110) · [LMX adapter: crypto.lm2:14168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14168) · [ccm.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-123) · [LMX adapter: crypto.lm2:14168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_71af5f67150fa318).

  <a id="reading-method-capi_71af5f67150fa318"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14262)

  Эта function выполняет расшифровку buffer с аутентификацией CCM*.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_AUTH_FAILED, если тег не соответствует.
  error code, зависящий от шифрования, при сбое вычислений.

  **Форма вызова [`mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14262):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_star_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При использовании этой function в context тега переменной длины длина тега должна быть декодирована из `iv` и передана в эту function, поскольку `tag_len.` (`tag`  необходимо соответствующим образом скорректировать.)

  предупреждение: передача `0` как `tag_len` означает, что сообщение больше не аутентифицировано.

  </details>

  **Реализация C:** [ccm.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-622)

  Источник: [ccm.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-265) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14205) · [ccm.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-305) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14205)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_851434f41b570862).

  <a id="reading-method-capi_851434f41b570862"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14321)

  Эта function шифрует buffer с помощью CCM*.

  **Результат:** `0` об успехе.
  CCM или error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14321):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_star_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  tag = `output` + `length`, и убедитесь, что output buffer имеет ширину не менее `length` + `tag_len` .

  Аутентифицированное шифрование

  Примечание. Тег записывается в отдельный buffer. Чтобы объединить `tag` с `output`, как это сделано в RFC-3610:
  Counter с CBC-MAC (CCM) , , используйте
  Примечание. При использовании этой function в context тега переменной длины длина тега должна быть закодирована в `iv`, передаваемом в эту function.

  предупреждение: передача `0` как `tag_len` означает, что сообщение больше не аутентифицировано.

  </details>

  **Реализация C:** [ccm.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-562)

  Источник: [ccm.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-559) · [ccm.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-179) · [LMX adapter: crypto.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ecfd0bf9d5951bd4).

  <a id="reading-method-capi_ecfd0bf9d5951bd4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14163)

  Эта function запускает операцию шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14163):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function и mbedtls_ccm_set_lengths() необходимо вызывать перед вызовом mbedtls_ccm_update_ad() или mbedtls_ccm_update(). Эту function можно вызвать до или после mbedtls_ccm_set_lengths().

  ctx находится в недопустимом состоянии, режим недействителен, iv_len недействителен (ниже `7` или выше 13).

  примечание: эта function еще не реализована в Mbed TLS.

  </details>

  **Реализация C:** [ccm.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-224)

  Источник: [ccm.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-311) · [LMX adapter: crypto.lm2:14147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14147) · [ccm.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-339) · [LMX adapter: crypto.lm2:14147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d05edd02ef10b834).

  <a id="reading-method-capi_d05edd02ef10b834"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L14142)

  Эта function передает input buffer в текущую операцию шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L14142):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_update(input_ctx input_input input_input_len input_output input_output_size input_output_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете вызвать эту function ноль, один или несколько раз, чтобы передать последовательные части входных данных: открытый текст для шифрования или зашифрованный текст (не включая тег) для расшифровки. После последней части ввода вызовите mbedtls_ccm_finish(). Длины частей данных `input_len` в конечном итоге должны в точности соответствовать длине открытого текста `plaintext_len`, переданной в mbedtls_ccm_set_lengths().

  Эта function может производить вывод в одном из следующих
  способы:
  - Немедленный вывод: длина вывода всегда равна длине ввода.
  - Буферизованный вывод: за исключением последней части входных данных, вывод состоит из целого числа блоков 16-byte.
  Если общая длина входных данных (без учета связанных данных) равна 16 \* *B* + *A* с *A* < 16, то общая длина выходных данных равна 16 \* *B*.
  Для последней части входных данных выходная длина равна длине входных данных плюс количество byte (*A*), буферизованных при предыдущем вызове function (если таковые имеются).
  function использует длину открытого текста plaintext_len, переданную в mbedtls_ccm_set_lengths(), для обнаружения последней части входных данных.

  В частности:
  - Всегда правильно вызывать эту function с помощью output_size >= `input_len` + 15.
  - . Если `input_len` кратен 16 для всех вызовов этой function во время операции (не обязательно для последнего), тогда правильно использовать `output_size`
  =`input_len.`

  ctx, если общая входная длина слишком велика или `output_size` слишком мала.

  примечание: эта function еще не реализована в Mbed TLS.

  </details>

  **Реализация C:** [ccm.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-360)

  Источник: [ccm.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-410) · [LMX adapter: crypto.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14120) · [ccm.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-473) · [LMX adapter: crypto.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14120)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7036f913bdf43220).

  <a id="reading-method-capi_7036f913bdf43220"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14115)

  Эта function передает input buffer в качестве связанных данных (аутентифицированных, но не зашифрованных данных) в операции шифрования или дешифрования CCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CCM_BAD_INPUT при сбое:

  **Форма вызова [`mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14115):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_update_ad(input_ctx input_ad input_ad_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете вызвать эту function ноль, один или несколько раз для передачи последовательных частей дополнительных данных. Длины частей данных `ad_len` в конечном итоге должны в точности соответствовать общей длине дополнительных данных total_ad_len, переданных в mbedtls_ccm_set_lengths(). Вы не можете вызывать эту function после вызова mbedtls_ccm_update().

  объявление может иметь номер `NULL.`

  ctx находится в недопустимом состоянии, общая длина входных данных слишком велика.

  примечание: эта function еще не реализована в Mbed TLS.

  </details>

  **Реализация C:** [ccm.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=ru#line-291)

  Источник: [ccm.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-376) · [LMX adapter: crypto.lm2:14101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14101) · [ccm.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=ru#line-406) · [LMX adapter: crypto.lm2:14101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b79ba3582d6c43b4).

  <a id="reading-method-capi_b79ba3582d6c43b4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16486)

  Эта function выполняет расшифровку buffer с аутентификацией GCM.

  **Результат:** `0` в случае успеха и аутентификации.
  #MBEDTLS_ERR_GCM_AUTH_FAILED, если тег не соответствует.
  #MBEDTLS_ERR_GCM_BAD_INPUT, если длины или pointer недействительны, или error code, специфичный для шифрования, если расшифровка не удалась.

  **Форма вызова [`mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16486):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_add input_add_len input_tag input_tag_len input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. output buffer `output` может быть таким же, как input buffer `input.`. Если `output` больше, чем `input`, они не могут перекрываться. Реализации, требующие включения MBEDTLS_GCM_ALT, могут не обеспечивать поддержку перекрывающихся buffer.

  </details>

  **Реализация C:** [gcm.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-738)

  Источник: [gcm.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-177) · [LMX adapter: crypto.lm2:16454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16454) · [gcm.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-212) · [LMX adapter: crypto.lm2:16454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4303ee9c141970c4).

  <a id="reading-method-capi_4303ee9c141970c4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16401)

  Эта function выполняет шифрование или дешифрование buffer GCM.

  **Результат:** `0`, если шифрование или дешифрование прошли успешно. Обратите внимание, что в режиме #MBEDTLS_GCM_DECRYPT это не означает, что данные являются подлинными.
  #MBEDTLS_ERR_GCM_BAD_INPUT, если длины или pointer недопустимы, или error code, специфичный для шифрования, если шифрование или дешифрование не удалось.

  **Форма вызова [`mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16401):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_crypt_and_tag(input_ctx input_mode input_length input_iv input_iv_len input_add input_add_len input_input input_output input_tag_len input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. output buffer `output` может быть таким же, как input buffer `input.`. Если `output` больше, чем `input`, они не могут перекрываться.

  предупреждение: когда эта function выполняет расшифровку, она выводит тег аутентификации и не проверяет подлинность данных. Эту function следует использовать только для шифрования. Вместо этого для расшифровки используйте mbedtls_gcm_auth_decrypt().

  </details>

  **Реализация C:** [gcm.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-703)

  Источник: [gcm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-115) · [LMX adapter: crypto.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16363) · [gcm.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-165) · [LMX adapter: crypto.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ed280348cacf334).

  <a id="reading-method-capi_6ed280348cacf334"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16449)

  Эта function завершает операцию GCM и генерирует тег аутентификации.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_GCM_BAD_INPUT при сбое:
  недопустимое значение `tag_len` или `output_size` слишком мало.

  **Форма вызова [`mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16449):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_finish(input_ctx input_output input_output_size input_output_length input_tag input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он завершает stream GCM и генерирует тег. Тег может иметь максимальную длину 16 byte.

  </details>

  **Реализация C:** [gcm.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-650)

  Источник: [gcm.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-323) · [LMX adapter: crypto.lm2:16425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16425) · [gcm.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-356) · [LMX adapter: crypto.lm2:16425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cddac87033a31018).

  <a id="reading-method-capi_cddac87033a31018"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L22137)

  Эта function очищает context GCM и базовый подконтекст шифрования.

  **Форма вызова [`mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L22137):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_free(input_ctx)
  ```

  **Реализация C:** [gcm.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-770)

  Источник: [gcm.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-361) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22131) · [gcm.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-368) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_47c86a9f37bfd538).

  <a id="reading-method-capi_47c86a9f37bfd538"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L22144)

  Эта function инициализирует указанный context GCM, чтобы сделать ссылки действительными, и подготавливает context для mbedtls_gcm_setkey() или mbedtls_gcm_free().

  **Форма вызова [`mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L22144):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function не привязывает context GCM к конкретному шифру и не устанавливает ключ. Для этой цели используйте mbedtls_gcm_setkey().

  Инициализировать context

  </details>

  **Реализация C:** [gcm.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-53)

  Источник: [gcm.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-50) · [gcm.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-81) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_874d116791a59263).

  <a id="reading-method-capi_874d116791a59263"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10126)

  Процедура проверки GCM.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10126):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_self_test(input_verbose)
  ```

  **Реализация C:** [gcm.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-1017)

  Источник: [gcm.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-372) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [gcm.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-378) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f0ce30c2fc301d50).

  <a id="reading-method-capi_f0ce30c2fc301d50"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16420)

  Эта function связывает context GCM с алгоритмом шифрования и ключом.

  **Результат:** `0` об успехе.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16420):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  **Реализация C:** [gcm.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-162)

  Источник: [gcm.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-94) · [LMX adapter: crypto.lm2:16406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16406) · [gcm.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-110) · [LMX adapter: crypto.lm2:16406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93a2e4d9f1081363).

  <a id="reading-method-capi_93a2e4d9f1081363"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16358)

  Эта function запускает операцию шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16358):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  **Реализация C:** [gcm.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-377)

  Источник: [gcm.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-223) · [LMX adapter: crypto.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16344) · [gcm.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-236) · [LMX adapter: crypto.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2f0a323bc9ba28e6).

  <a id="reading-method-capi_2f0a323bc9ba28e6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16339)

  Эта function передает input buffer в текущую операцию шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_GCM_BAD_INPUT при сбое:
  Общая длина ввода слишком велика, обнаружено неподдерживаемое перекрытие buffer ввода/вывода или `output_size` слишком мал.

  **Форма вызова [`mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16339):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_update(input_ctx input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете вызвать эту function ноль, один или несколько раз, чтобы передать последовательные части входных данных: открытый текст для шифрования или зашифрованный текст (не включая тег) для расшифровки. После последней части ввода вызовите mbedtls_gcm_finish().

  Эта function может производить вывод в одном из следующих
  способы:
  - Немедленный вывод: длина вывода всегда равна длине ввода.
  - Буферизованный вывод: вывод состоит из целого числа блоков byte 16. Если общая длина входных данных (без учета связанных данных) равна 16 \* *B* + *A* с *A* < 16, то общая длина выходных данных равна 16 \* *B*.

  В частности:
  - Всегда правильно вызывать эту function с помощью output_size >= `input_length` + 15.
  - . Если `input_length` кратен 16 для всех вызовов этой function во время операции, то правильно использовать `output_size` = `input_length.`.

  Примечание. output buffer `output` может быть таким же, как input buffer `input.`. Если `output` больше, чем `input`, они не могут перекрываться. Реализации, требующие включения MBEDTLS_GCM_ALT, могут не обеспечивать поддержку перекрывающихся buffer.

  </details>

  **Реализация C:** [gcm.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-564)

  Источник: [gcm.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-265) · [LMX adapter: crypto.lm2:16317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16317) · [gcm.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-318) · [LMX adapter: crypto.lm2:16317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91f74ad023313bd7).

  <a id="reading-method-capi_91f74ad023313bd7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16312)

  Эта function передает input buffer в качестве связанных данных (аутентифицированных, но не зашифрованных данных) в операции шифрования или дешифрования GCM.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16312):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_update_ad(input_ctx input_add input_add_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function после mbedtls_gcm_starts(), чтобы передать связанные данные. Если связанные данные пусты, вам не нужно вызывать эту function. Вы не можете вызывать эту function после вызова mbedtls_cipher_update().

  add может быть `NULL.`

  mbedtls_gcm_context::buf содержит частичное состояние вычисления тега аутентификации.
  mbedtls_gcm_context::add_len  и mbedtls_gcm_context::len указывают на разные этапы вычислений:
  * len == 0 && add_len == 0:      исходное состояние
  * len == 0 && add_len % 16 != 0: первые byte `add_len % 16` содержат частичный блок AD, который был записан, но еще не умножен.
  * len == 0 && add_len % 16 == 0:  Тег аутентификации верен, если данные заканчиваются сейчас.
  * len % 16 != 0: первые byte `len % 16` содержат частичный блок зашифрованного текста, который был извлечен, но еще не умножен.
  * len > 0 && len % 16 == 0:       Тег аутентификации верен, если данные заканчиваются сейчас.

  </details>

  **Реализация C:** [gcm.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-467)

  Источник: [gcm.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=ru#line-450) · [gcm.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=ru#line-241) · [LMX adapter: crypto.lm2:16299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b97311855f4c5ba).

  <a id="reading-method-capi_3b97311855f4c5ba"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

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

- [`crypto.crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6518)

  **Форма вызова [`crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6518):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_abytes()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-387)

  Источник: [crypto_aead_chacha20poly1305.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-108) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec6b500cab4b0b8c).

  <a id="reading-method-capi_ec6b500cab4b0b8c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5430)

  **Форма вызова [`crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5430):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-218)

  Источник: [crypto_aead_chacha20poly1305.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-128) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5363) · [aead_chacha20poly1305.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4b7373d84e33805e).

  <a id="reading-method-capi_4b7373d84e33805e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4920)

  **Форма вызова [`crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4920):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-167)

  Источник: [crypto_aead_chacha20poly1305.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-153) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4851) · [aead_chacha20poly1305.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00a8cb4abd18f3be).

  <a id="reading-method-capi_00a8cb4abd18f3be"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5178)

  **Форма вызова [`crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5178):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-61)

  Источник: [crypto_aead_chacha20poly1305.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-116) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5108) · [aead_chacha20poly1305.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ceba091c0f8ab8aa).

  <a id="reading-method-capi_ceba091c0f8ab8aa"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5039)

  **Форма вызова [`crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5039):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-21)

  Источник: [crypto_aead_chacha20poly1305.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-140) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4957) · [aead_chacha20poly1305.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7ca1f5f2c43f85f2).

  <a id="reading-method-capi_7ca1f5f2c43f85f2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6523)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6523):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-351)

  Источник: [crypto_aead_chacha20poly1305.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-31) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e07036557a8bbd2).

  <a id="reading-method-capi_6e07036557a8bbd2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5445)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5445):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-303)

  Источник: [crypto_aead_chacha20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-52) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5363) · [aead_chacha20poly1305.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cd0e8b1931f5a43c).

  <a id="reading-method-capi_cd0e8b1931f5a43c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4936)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4936):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-248)

  Источник: [crypto_aead_chacha20poly1305.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-77) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4851) · [aead_chacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c57a7db260736bf5).

  <a id="reading-method-capi_c57a7db260736bf5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5194)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5194):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-136)

  Источник: [crypto_aead_chacha20poly1305.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-40) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5108) · [aead_chacha20poly1305.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0cedb5d10010128c).

  <a id="reading-method-capi_0cedb5d10010128c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5058)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5058):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-92)

  Источник: [crypto_aead_chacha20poly1305.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-64) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4957) · [aead_chacha20poly1305.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3f177981f2947abb).

  <a id="reading-method-capi_3f177981f2947abb"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6529)

  -- Конструкция IETF ChaCha20-Poly1305 с одноразовым номером 96 и внутренним счетчиком 32 --

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6529):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-333)

  Источник: [crypto_aead_chacha20poly1305.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-14) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_aead_chacha20poly1305.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4760d4992a0c11b3).

  <a id="reading-method-capi_4760d4992a0c11b3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8413)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8413):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_keygen(input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-363)

  Источник: [crypto_aead_chacha20poly1305.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-89) · [LMX adapter: crypto.lm2:8408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8408) · [aead_chacha20poly1305.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ef5575b85e0ed58f).

  <a id="reading-method-capi_ef5575b85e0ed58f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6534)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6534):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_messagebytes_max()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-357)

  Источник: [crypto_aead_chacha20poly1305.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-37) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0acf9f8bb81a184e).

  <a id="reading-method-capi_0acf9f8bb81a184e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6539)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6539):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_npubbytes()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-339)

  Источник: [crypto_aead_chacha20poly1305.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-27) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e5b66c71123bc8d6).

  <a id="reading-method-capi_e5b66c71123bc8d6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6544)

  **Форма вызова [`crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6544):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_nsecbytes()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-345)

  Источник: [crypto_aead_chacha20poly1305.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_52eb74c033f5628e).

  <a id="reading-method-capi_52eb74c033f5628e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6550)

  -- Оригинальная конструкция ChaCha20-Poly1305 с одноразовым номером 64 и внутренним счетчиком 64 --

  **Форма вызова [`crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6550):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_keybytes()
  ```

  <a id="worked-capi_aba3d3ddede0c026"></a>
  **Пример на LMX · `crypto_aead_chacha20poly1305_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_aead_chacha20poly1305_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_aead_chacha20poly1305_keybytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [aead_chacha20poly1305.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-369)

  Источник: [crypto_aead_chacha20poly1305.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-92) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_aead_chacha20poly1305.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-96) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aba3d3ddede0c026).

  <a id="reading-method-capi_aba3d3ddede0c026"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8403)

  **Форма вызова [`crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8403):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_keygen(input_k)
  ```

  **Реализация C:** [aead_chacha20poly1305.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-399)

  Источник: [crypto_aead_chacha20poly1305.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-165) · [LMX adapter: crypto.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8398) · [aead_chacha20poly1305.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8c3d884aa974354e).

  <a id="reading-method-capi_8c3d884aa974354e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6555)

  **Форма вызова [`crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6555):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_messagebytes_max()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-393)

  Источник: [crypto_aead_chacha20poly1305.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-113) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_32a4e02e87c4643f).

  <a id="reading-method-capi_32a4e02e87c4643f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6560)

  **Форма вызова [`crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6560):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_npubbytes()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-375)

  Источник: [crypto_aead_chacha20poly1305.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-104) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5ebb345bc12dc41d).

  <a id="reading-method-capi_5ebb345bc12dc41d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6565)

  **Форма вызова [`crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6565):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_nsecbytes()
  ```

  **Реализация C:** [aead_chacha20poly1305.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=ru#line-381)

  Источник: [crypto_aead_chacha20poly1305.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=ru#line-100) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5016d86443e6d096).

  <a id="reading-method-capi_5016d86443e6d096"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6570)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6570):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-248)

  Источник: [crypto_aead_xchacha20poly1305.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7806ee22f48ef193).

  <a id="reading-method-capi_7806ee22f48ef193"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5460)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5460):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-200)

  Источник: [crypto_aead_xchacha20poly1305.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5363) · [aead_xchacha20poly1305.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e1ebe79f80a49c2d).

  <a id="reading-method-capi_e1ebe79f80a49c2d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4952)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4952):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-176)

  Источник: [crypto_aead_xchacha20poly1305.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-73) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4851) · [aead_xchacha20poly1305.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6696d433f10c6184).

  <a id="reading-method-capi_6696d433f10c6184"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5210)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5210):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-148)

  Источник: [crypto_aead_xchacha20poly1305.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5108) · [aead_xchacha20poly1305.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_428380fd298fb245).

  <a id="reading-method-capi_428380fd298fb245"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5077)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5077):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-122)

  Источник: [crypto_aead_xchacha20poly1305.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-60) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4957) · [aead_xchacha20poly1305.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_43e86c805b324b8c).

  <a id="reading-method-capi_43e86c805b324b8c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6575)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6575):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-230)

  Источник: [crypto_aead_xchacha20poly1305.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-16) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_736ce6f9652cffca).

  <a id="reading-method-capi_736ce6f9652cffca"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8423)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8423):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(input_k)
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-260)

  Источник: [crypto_aead_xchacha20poly1305.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:8418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8418) · [aead_xchacha20poly1305.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_163470819bd10f6a).

  <a id="reading-method-capi_163470819bd10f6a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6580)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6580):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_messagebytes_max()
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-254)

  Источник: [crypto_aead_xchacha20poly1305.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7476a5909975ffaf).

  <a id="reading-method-capi_7476a5909975ffaf"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6585)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6585):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_npubbytes()
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-236)

  Источник: [crypto_aead_xchacha20poly1305.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-24) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c997018cc8004543).

  <a id="reading-method-capi_c997018cc8004543"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6590)

  **Форма вызова [`crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6590):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
  ```

  **Реализация C:** [aead_xchacha20poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=ru#line-242)

  Источник: [crypto_aead_xchacha20poly1305.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=ru#line-20) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9e9751b53d527f68).

  <a id="reading-method-capi_9e9751b53d527f68"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4846)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4846):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-19)

  Источник: [crypto_secretbox_xchacha20poly1305.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-49) · [LMX adapter: crypto.lm2:4794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4794) · [secretbox_xchacha20poly1305.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_90adee2b03990c5b).

  <a id="reading-method-capi_90adee2b03990c5b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4358)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4358):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_easy(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-75)

  Источник: [crypto_secretbox_xchacha20poly1305.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [secretbox_xchacha20poly1305.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_acbaf4d945e6004a).

  <a id="reading-method-capi_acbaf4d945e6004a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7704)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7704):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_keybytes()
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-159)

  Источник: [crypto_secretbox_xchacha20poly1305.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec2818a1186acc56).

  <a id="reading-method-capi_ec2818a1186acc56"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7709)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7709):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_macbytes()
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-171)

  Источник: [crypto_secretbox_xchacha20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6f81f4e6582f5ed2).

  <a id="reading-method-capi_6f81f4e6582f5ed2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7714)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7714):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_messagebytes_max()
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-177)

  Источник: [crypto_secretbox_xchacha20poly1305.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_05d0d678723038d0).

  <a id="reading-method-capi_05d0d678723038d0"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7719)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7719):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-165)

  Источник: [crypto_secretbox_xchacha20poly1305.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2da6d858905c496d).

  <a id="reading-method-capi_2da6d858905c496d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3964)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3964):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-89)

  Источник: [crypto_secretbox_xchacha20poly1305.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-58) · [LMX adapter: crypto.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3913) · [secretbox_xchacha20poly1305.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c378a6708ba4044e).

  <a id="reading-method-capi_c378a6708ba4044e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4541)

  **Форма вызова [`crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4541):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [secretbox_xchacha20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-144)

  Источник: [crypto_secretbox_xchacha20poly1305.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4460) · [secretbox_xchacha20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=ru#line-144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b91931ceab6b49a).

  <a id="reading-method-capi_6b91931ceab6b49a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4370)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4370):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-8)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [secretbox_xsalsa20poly1305.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_04f9902e451073bc).

  <a id="reading-method-capi_04f9902e451073bc"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7725)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7725):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_boxzerobytes()
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-70)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-53) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_secretbox_xsalsa20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a00a65d01672793).

  <a id="reading-method-capi_2a00a65d01672793"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7730)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7730):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-52)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30b06352fbb6d978).

  <a id="reading-method-capi_30b06352fbb6d978"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8586)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8586):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_keygen(input_k)
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-88)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-50) · [LMX adapter: crypto.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8581) · [secretbox_xsalsa20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7d1155d5b06310e4).

  <a id="reading-method-capi_7d1155d5b06310e4"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7735)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7735):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_macbytes()
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-76)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6290ff64d5d84300).

  <a id="reading-method-capi_6290ff64d5d84300"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7740)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7740):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_messagebytes_max()
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-82)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-31) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de64e3701bbda3a1).

  <a id="reading-method-capi_de64e3701bbda3a1"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7745)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7745):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-58)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ffb4bf0d877aebc).

  <a id="reading-method-capi_3ffb4bf0d877aebc"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4553)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4553):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_open(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-27)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4460) · [secretbox_xsalsa20poly1305.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_df53f2eedb95e476).

  <a id="reading-method-capi_df53f2eedb95e476"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7750)

  **Форма вызова [`crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7750):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_zerobytes()
  ```

  **Реализация C:** [secretbox_xsalsa20poly1305.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=ru#line-64)

  Источник: [crypto_secretbox_xsalsa20poly1305.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=ru#line-63) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_21db877a58a73f53).

  <a id="reading-method-capi_21db877a58a73f53"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14478)

  Эта function выполняет полную расшифровку с аутентификацией ChaCha20-Poly1305 с использованием ранее установленного ключа.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_AUTH_FAILED, если данные не являются подлинными.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `length` приведет к переносу счетчика битовых блоков 32.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14478):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_auth_decrypt(input_ctx input_length input_nonce input_aad input_aad_len input_tag input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_chachapoly_setkey().

  Примечание. Перед использованием этой function необходимо установить ключ с помощью

  </details>

  **Реализация C:** [chachapoly.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-300)

  Источник: [chachapoly.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-300) · [LMX adapter: crypto.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14451) · [chachapoly.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-328) · [LMX adapter: crypto.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14451)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c1bb3fc667f9c8c7).

  <a id="reading-method-capi_c1bb3fc667f9c8c7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14510)

  Эта function выполняет полное шифрование с аутентификацией ChaCha20-Poly1305 с использованием ранее установленного ключа.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `length` приведет к переносу счетчика битовых блоков 32.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14510):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_encrypt_and_tag(input_ctx input_length input_nonce input_aad input_aad_len input_input input_output input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_chachapoly_setkey().

  Примечание. Перед использованием этой function необходимо установить ключ с помощью
  предупреждение: вы никогда не должны использовать один и тот же nonce дважды с одним и тем же ключом.
  Это void обеспечит любые гарантии конфиденциальности и подлинности сообщений, зашифрованных с использованием одного и того же nonce и ключа.

  </details>

  **Реализация C:** [chachapoly.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-286)

  Источник: [chachapoly.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-259) · [LMX adapter: crypto.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14483) · [chachapoly.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-291) · [LMX adapter: crypto.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bca474ceb7b98998).

  <a id="reading-method-capi_bca474ceb7b98998"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14547)

  Эта function завершила операцию ChaCha20-Poly1305 и сгенерировала MAC (тег аутентификации).

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14547):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_finish(input_ctx input_mac)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: расшифровка с помощью кусочного API не рекомендуется, см. предупреждение о `mbedtls_chachapoly_init`().

  </details>

  **Реализация C:** [chachapoly.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-213)

  Источник: [chachapoly.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-240) · [LMX adapter: crypto.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14537) · [chachapoly.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-256) · [LMX adapter: crypto.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c33ca3b1bc59eabc).

  <a id="reading-method-capi_c33ca3b1bc59eabc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L21847)

  Эта function освобождает и очищает указанный context ChaCha20-Poly1305.

  **Форма вызова [`mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L21847):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_free(input_ctx)
  ```

  **Реализация C:** [chachapoly.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-82)

  Источник: [chachapoly.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-106) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21841) · [chachapoly.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-113) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e1d6ef8e16f58108).

  <a id="reading-method-capi_e1d6ef8e16f58108"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L21853)

  Эта function инициализирует указанный context ChaCha20-Poly1305.

  **Форма вызова [`mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L21853):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context. За ним должен последовать вызов mbedtls_chachapoly_setkey(), прежде чем можно будет выполнить какую-либо операцию, и `mbedtls_chachapoly_free`(), как только все операции с этим context будут завершены.

  Чтобы зашифровать или расшифровать все сообщения одновременно, для каждого сообщения вам следует выполнить один вызов mbedtls_chachapoly_crypt_and_tag() или mbedtls_chachapoly_auth_decrypt().

  Чтобы зашифровать сообщения по частям, для каждого сообщения необходимо выполнить вызов mbedtls_chachapoly_starts(), затем 0 или несколько вызовов
  mbedtls_chachapoly_update_aad(), затем 0 или несколько вызовов mbedtls_chachapoly_update(), затем один вызов mbedtls_chachapoly_finish().

  mbedtls_chachapoly_update_aad() , как указано выше,
  - вызовите `mbedtls_chachapoly_update`() несколько раз и убедитесь, что его выходные данные (открытый текст) не используются каким-либо другим способом, кроме помещения его во временное storage на этом этапе,
  - вызовите `mbedtls_chachapoly_finish`() для вычисления тега аутентификации и сравните его за постоянное время с тегом, полученным с зашифрованным текстом.

  Если теги не равны, вы должны немедленно отбросить все предыдущие результаты `mbedtls_chachapoly_update`(),
  в противном случае теперь вы можете безопасно использовать открытый текст.

  предупреждение: расшифровка с помощью кусочного API не рекомендуется! Всегда используйте `mbedtls_chachapoly_auth_decrypt`(), когда это возможно!

  Однако если это невозможно из-за того, что данные слишком велики для размещения в memory, вам необходимо:

  - вызвать `mbedtls_chachapoly_starts`() и (при необходимости)

  </details>

  **Реализация C:** [chachapoly.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-72)

  Источник: [chachapoly.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-62) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21841) · [chachapoly.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-104) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0df41f23fb91b4ef).

  <a id="reading-method-capi_0df41f23fb91b4ef"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10084)

  Процедура проверки ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10084):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_self_test(input_verbose)
  ```

  **Реализация C:** [chachapoly.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-436)

  Источник: [chachapoly.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-338) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [chachapoly.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-344) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7fbceb1925cdd5a).

  <a id="reading-method-capi_f7fbceb1925cdd5a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14427)

  Эта function устанавливает симметричный cryptographic key ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14427):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_setkey(input_ctx input_key)
  ```

  **Реализация C:** [chachapoly.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-96)

  Источник: [chachapoly.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-115) · [LMX adapter: crypto.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14417) · [chachapoly.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-126) · [LMX adapter: crypto.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fc8ba7588a1e548d).

  <a id="reading-method-capi_fc8ba7588a1e548d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14412)

  Эта function запускает операцию шифрования или дешифрования ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14412):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_starts(input_ctx input_nonce input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вы никогда не должны использовать один и тот же nonce дважды с одним и тем же ключом.
  Это void обеспечит любые гарантии конфиденциальности и подлинности сообщений, зашифрованных с использованием одного и того же nonce и ключа.

  Примечание. Если context используется только для AAD (нет данных для шифрования или дешифрования), то для `mode` можно установить любое значение.

  предупреждение: расшифровка с помощью кусочного API не рекомендуется, см. предупреждение о `mbedtls_chachapoly_init`().

  </details>

  **Реализация C:** [chachapoly.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-106)

  Источник: [chachapoly.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-129) · [LMX adapter: crypto.lm2:14398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14398) · [chachapoly.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-154) · [LMX adapter: crypto.lm2:14398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90086349242cccab).

  <a id="reading-method-capi_90086349242cccab"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L14532)

  Таким образом, function передает данные для шифрования или дешифрования в текущую операцию ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `len` приведет к переносу счетчика битовых блоков 32.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L14532):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_update(input_ctx input_len input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Направление (шифрование или дешифрование) зависит от режима, который был задан при вызове mbedtls_chachapoly_starts().

  Вы можете вызывать эту function несколько раз для обработки произвольного объема данных. Разрешается вызывать эту function 0 несколько раз, если данные не подлежат шифрованию или расшифровке.

  предупреждение: расшифровка с помощью кусочного API не рекомендуется, см. предупреждение о `mbedtls_chachapoly_init`().

  </details>

  **Реализация C:** [chachapoly.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-158)

  Источник: [chachapoly.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-201) · [LMX adapter: crypto.lm2:14515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14515) · [chachapoly.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-235) · [LMX adapter: crypto.lm2:14515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_62921816204578c9).

  <a id="reading-method-capi_62921816204578c9"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L14446)

  Эта function передает дополнительные данные для аутентификации в текущую операцию ChaCha20-Poly1305.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_POLY1305_BAD_INPUT_DATA, если `ctx` или `aad` — это NULL.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE, если операция не была начата или завершена, или если AAD был завершен.

  **Форма вызова [`mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L14446):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_update_aad(input_ctx input_aad input_aad_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнительные аутентифицированные данные (AAD), также называемые ассоциированными данными (AD), только аутентифицируются, но не шифруются и не включаются в зашифрованный вывод. Обычно он передается отдельно от зашифрованного текста или вычисляется локально каждой стороной.

  mbedtls_chachapoly_update().

  Вы можете вызывать эту function несколько раз для обработки произвольного количества AAD. Разрешено вызывать эту function 0 несколько раз, если AAD не используется.

  Эту function больше нельзя вызвать, если данные были обработаны function `mbedtls_chachapoly_update`() или если context завершен.

  Примечание. Эта function вызывается перед шифрованием/дешифрованием данных.
  Т.е. вызовите эту function для обработки AAD перед вызовом
  предупреждение: расшифровка с помощью кусочного API не рекомендуется, см. предупреждение о `mbedtls_chachapoly_init`().

  </details>

  **Реализация C:** [chachapoly.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=ru#line-145)

  Источник: [chachapoly.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-158) · [LMX adapter: crypto.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14432) · [chachapoly.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=ru#line-197) · [LMX adapter: crypto.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14432)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ba54ff7fcc024c7a).

  <a id="reading-method-capi_ba54ff7fcc024c7a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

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

- [`crypto.crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L25720)

  **Форма вызова [`crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L25720):**

  ```lm2
  crypto.monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
  ```

  **Реализация C:** [monocypher.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2915)

  Источник: [monocypher.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-105) · [LMX adapter: crypto.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25713)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_65d0083669bd7a23).

  <a id="reading-method-capi_65d0083669bd7a23"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L25732)

  **Форма вызова [`crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L25732):**

  ```lm2
  crypto.monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
  ```

  **Реализация C:** [monocypher.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2923)

  Источник: [monocypher.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-107) · [LMX adapter: crypto.lm2:25725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25725)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9d25129663d315e5).

  <a id="reading-method-capi_9d25129663d315e5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L25708)

  **Форма вызова [`crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L25708):**

  ```lm2
  crypto.monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
  ```

  **Реализация C:** [monocypher.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2907)

  Источник: [monocypher.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-103) · [LMX adapter: crypto.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25701)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9651e5e3be7c7a79).

  <a id="reading-method-capi_9651e5e3be7c7a79"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L26155)

  **Форма вызова [`crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L26155):**

  ```lm2
  crypto.monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
  ```

  **Реализация C:** [monocypher.c:2963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2963)

  Источник: [monocypher.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-82) · [LMX adapter: crypto.lm2:26137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26137)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_227491c20a823ef3).

  <a id="reading-method-capi_227491c20a823ef3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L25755)

  **Форма вызова [`crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L25755):**

  ```lm2
  crypto.monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
  ```

  **Реализация C:** [monocypher.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2944)

  Источник: [monocypher.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-115) · [LMX adapter: crypto.lm2:25737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25737)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_0316a740b1025af2).

  <a id="reading-method-capi_0316a740b1025af2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L25958)

  **Форма вызова [`crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L25958):**

  ```lm2
  crypto.monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
  ```

  **Реализация C:** [monocypher.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2974)

  Источник: [monocypher.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-88) · [LMX adapter: crypto.lm2:25940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25940)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_7adfb907ea5532f1).

  <a id="reading-method-capi_7adfb907ea5532f1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

  <a id="scenario-monocypher-authenticated-message"></a>
  **Проверить шифртекст и открытый заголовок сообщения**

  Зашифруем сообщение «launch at dawn», связав его с четырьмя открытыми байтами заголовка. Ключ и nonce заданы явно для воспроизводимости этого примера.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherAuthenticatedMessage:
      return: int
      run:
          key :[32]uint8_t
          nonce :[24]uint8_t
          []uint8_t:
              header := [1 0 2 0]
              message := [108 97 117 110 99 104 32 97 116 32 100 97 119 110]
          [14]uint8_t: ciphertext restored
          tag :[16]uint8_t
          i :size_t 0
          while: i < 32
              key[i] := i
              i += 1
          i := 0
          while: i < 24
              nonce[i] := 80 + i
              i += 1
          crypto.crypto_aead_lock(@ciphertext[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @message[0] 14)
          ok :int (crypto.crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0)
          if: ok != 0
              ok := standard.memcmp(@restored[0] @message[0] 14) = 0
          ciphertext[0] ^= 1
          if: crypto.crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
              ok := 0
          ciphertext[0] ^= 1
          header[0] ^= 1
          if: crypto.crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
              ok := 0
          crypto.crypto_wipe(@key[0] 32)
          crypto.crypto_wipe(@restored[0] 14)
          if: ok = 0
              return: 1
          standard.puts("monocypher-authenticated-message: ok")
          return: 0
  ```

  Исходное сообщение проходит проверку и восстанавливается. Изменение одного байта шифртекста или заголовка вызывает отказ проверки подлинности.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.lm3&lang=ru&ref=main#line-1)

- [`crypto.crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L25777)

  **Форма вызова [`crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L25777):**

  ```lm2
  crypto.monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
  ```

  **Реализация C:** [monocypher.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2931)

  Источник: [monocypher.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-110) · [LMX adapter: crypto.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25760)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8a83be9eb1a02676).

  <a id="reading-method-capi_8a83be9eb1a02676"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L4338)

  **Форма вызова [`crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L4338):**

  ```lm2
  crypto.libsodium\crypto_secretbox(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_secretbox.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-48)

  Источник: [crypto_secretbox.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-79) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [crypto_secretbox.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f10e1bec0a0c406).

  <a id="reading-method-capi_7f10e1bec0a0c406"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7679)

  **Форма вызова [`crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7679):**

  ```lm2
  crypto.libsodium\crypto_secretbox_boxzerobytes()
  ```

  **Реализация C:** [crypto_secretbox.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-24)

  Источник: [crypto_secretbox.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-76) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f1c42a2e6bfe928e).

  <a id="reading-method-capi_f1c42a2e6bfe928e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4833)

  **Форма вызова [`crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4833):**

  ```lm2
  crypto.libsodium\crypto_secretbox_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_secretbox_easy.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-17)

  Источник: [crypto_secretbox.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:4794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4794) · [crypto_secretbox_easy.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f76ba4d2ebabf72a).

  <a id="reading-method-capi_f76ba4d2ebabf72a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4347)

  **Форма вызова [`crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4347):**

  ```lm2
  crypto.libsodium\crypto_secretbox_easy(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_secretbox_easy.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-71)

  Источник: [crypto_secretbox.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-37) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [crypto_secretbox_easy.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec4583545c41e0fe).

  <a id="reading-method-capi_ec4583545c41e0fe"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7684)

  **Форма вызова [`crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7684):**

  ```lm2
  crypto.libsodium\crypto_secretbox_keybytes()
  ```

  **Реализация C:** [crypto_secretbox.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-6)

  Источник: [crypto_secretbox.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e3c943d64ee5de6).

  <a id="reading-method-capi_4e3c943d64ee5de6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8576)

  **Форма вызова [`crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8576):**

  ```lm2
  crypto.libsodium\crypto_secretbox_keygen(input_k)
  ```

  **Реализация C:** [crypto_secretbox.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-64)

  Источник: [crypto_secretbox.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-65) · [LMX adapter: crypto.lm2:8571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8571) · [crypto_secretbox.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e5f28845d38ea58).

  <a id="reading-method-capi_0e5f28845d38ea58"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7689)

  **Форма вызова [`crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7689):**

  ```lm2
  crypto.libsodium\crypto_secretbox_macbytes()
  ```

  **Реализация C:** [crypto_secretbox.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-30)

  Источник: [crypto_secretbox.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-26) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_892145b3988c65f1).

  <a id="reading-method-capi_892145b3988c65f1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7694)

  **Форма вызова [`crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7694):**

  ```lm2
  crypto.libsodium\crypto_secretbox_messagebytes_max()
  ```

  **Реализация C:** [crypto_secretbox.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-36)

  Источник: [crypto_secretbox.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_adf7766535931a6c).

  <a id="reading-method-capi_adf7766535931a6c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7699)

  **Форма вызова [`crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7699):**

  ```lm2
  crypto.libsodium\crypto_secretbox_noncebytes()
  ```

  **Реализация C:** [crypto_secretbox.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-12)

  Источник: [crypto_secretbox.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a932b334201e64dd).

  <a id="reading-method-capi_a932b334201e64dd"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L4519)

  **Форма вызова [`crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L4519):**

  ```lm2
  crypto.libsodium\crypto_secretbox_open(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_secretbox.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-56)

  Источник: [crypto_secretbox.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-84) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4460) · [crypto_secretbox.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1889b68b0fbca317).

  <a id="reading-method-capi_1889b68b0fbca317"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3951)

  **Форма вызова [`crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3951):**

  ```lm2
  crypto.libsodium\crypto_secretbox_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_secretbox_easy.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-83)

  Источник: [crypto_secretbox.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-56) · [LMX adapter: crypto.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3913) · [crypto_secretbox_easy.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9f91ce49971552f1).

  <a id="reading-method-capi_9f91ce49971552f1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4529)

  **Форма вызова [`crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4529):**

  ```lm2
  crypto.libsodium\crypto_secretbox_open_easy(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_secretbox_easy.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-138)

  Источник: [crypto_secretbox.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4460) · [crypto_secretbox_easy.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=ru#line-138)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ac9f204d57e340d5).

  <a id="reading-method-capi_ac9f204d57e340d5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6377)

  **Форма вызова [`crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6377):**

  ```lm2
  crypto.libsodium\crypto_secretbox_primitive()
  ```

  **Реализация C:** [crypto_secretbox.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-42)

  Источник: [crypto_secretbox.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_443ecbd2bfb9e203).

  <a id="reading-method-capi_443ecbd2bfb9e203"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7756)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7756):**

  ```lm2
  crypto.libsodium\crypto_secretbox_zerobytes()
  ```

  **Реализация C:** [crypto_secretbox.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=ru#line-18)

  Источник: [crypto_secretbox.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-68) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_secretbox.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dee361a7066b698f).

  <a id="reading-method-capi_dee361a7066b698f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22565)

  Прервите операцию AEAD.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22565):**

  ```lm2
  crypto.mbedtls\psa_aead_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_aead_encrypt_setup() или psa_aead_decrypt_setup().

  Вы можете вызвать эту function в любое время после инициализации object операции, как описано в #psa_aead_operation_t.

  В частности, вызов psa_aead_abort() после завершения операции вызовом psa_aead_abort(), psa_aead_finish()  или psa_aead_verify() безопасен и не имеет никакого эффекта.

  Прервите операцию AEAD.

  </details>

  **Реализация C:** [psa_crypto.c:5634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5634)

  Источник: [psa_crypto.c:5633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5633) · [crypto.h:2821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2821) · [LMX adapter: crypto.lm2:22555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22555)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5714df27aa61bc07).

  <a id="reading-method-capi_5714df27aa61bc07"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11188)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11188):**

  ```lm2
  crypto.mbedtls\psa_aead_decrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_ciphertext input_ciphertext_length input_plaintext input_plaintext_size input_plaintext_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg, `ciphertext_length`), где key_type — это type `key.`.
  - #PSA_AEAD_DECRYPT_OUTPUT_MAX_SIZE(\p ciphertext_length) оценивает максимальный размер открытого текста для любой поддерживаемой расшифровки AEAD.
  ключ несовместим с `alg`, или длина зашифрованных данных неприемлема для `alg.`. Alg не поддерживается или не является алгоритмом AEAD.
  plaintext_size слишком мал.
  #PSA_AEAD_DECRYPT_OUTPUT_SIZE(`key_type`, `alg`,
  ciphertext_length) or
  #PSA_AEAD_DECRYPT_OUTPUT_MAX_SIZE(`ciphertext_length`) можно использовать для определения необходимого размера buffer.

  </details>

  **Реализация C:** [psa_crypto.c:4997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4997)

  Источник: [crypto.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2136) · [LMX adapter: crypto.lm2:11149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11149) · [crypto.h:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2202) · [LMX adapter: crypto.lm2:11149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1ed3d0bde58cbc46).

  <a id="reading-method-capi_1ed3d0bde58cbc46"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18800)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18800):**

  ```lm2
  crypto.mbedtls\psa_aead_decrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последовательность операций по расшифровке сообщения с аутентификацией следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализировать object операции одним из method, описанных в документации для #psa_aead_operation_t, например.
  #PSA_AEAD_OPERATION_INIT.
  -# Вызовите psa_aead_decrypt_setup(), чтобы указать алгоритм и ключ.
  -# При необходимости вызовите psa_aead_set_lengths(), чтобы указать длину входных данных для последующих вызовов psa_aead_update_ad() и psa_aead_update(). Подробности смотрите в документации psa_aead_set_lengths().
  -# Вызовите psa_aead_set_nonce() с nonce для расшифровки.
  -# Вызовите psa_aead_update_ad() ноль, один или несколько раз, каждый раз передавая фрагмент незашифрованных дополнительных аутентифицированных данных.
  -# Вызовите psa_aead_update() ноль, один или несколько раз, каждый раз передавая фрагмент зашифрованного текста для расшифровки.
  -# Вызов psa_aead_verify().

  Если ошибка возникает на любом этапе после вызова psa_aead_decrypt_setup(), операцию необходимо будет сбросить вызовом psa_aead_abort(). Приложение может вызвать psa_aead_abort() в любое время после инициализации операции.

  После успешного вызова psa_aead_decrypt_setup() приложение должно в конечном итоге завершить операцию. Следующие события прекращают
  операция:
  - Успешный вызов psa_aead_verify().
  - Вызов psa_aead_abort().

  Ключ несовместим с `alg.`. Алгоритм не поддерживается или не является алгоритмом AEAD.

  Установите ключ для многочастной операции расшифровки с аутентификацией.

  </details>

  **Реализация C:** [psa_crypto.c:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5195)

  Источник: [psa_crypto.c:5194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5194) · [crypto.h:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2324) · [LMX adapter: crypto.lm2:18780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9a804508be282d55).

  <a id="reading-method-capi_9a804508be282d55"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11231)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11231):**

  ```lm2
  crypto.mbedtls\psa_aead_encrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_plaintext input_plaintext_length input_ciphertext input_ciphertext_size input_ciphertext_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg, `plaintext_length`), где key_type — это type `key.`.
  - #PSA_AEAD_ENCRYPT_OUTPUT_MAX_SIZE(\p plaintext_length) оценивает максимальный размер зашифрованного текста любого поддерживаемого шифрования AEAD.
  Ключ несовместим с `alg` или `plaintext_length` не приемлем для `alg.`. Alg не поддерживается или не является алгоритмом AEAD.
  ciphertext_size слишком мал.
  #PSA_AEAD_ENCRYPT_OUTPUT_SIZE(`key_type`, `alg`,
  plaintext_length) or
  #PSA_AEAD_ENCRYPT_OUTPUT_MAX_SIZE(`plaintext_length`) можно использовать для определения необходимого размера buffer.

  </details>

  **Реализация C:** [psa_crypto.c:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4931)

  Источник: [crypto.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2060) · [LMX adapter: crypto.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11192) · [crypto.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2124) · [LMX adapter: crypto.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ab6a32337b55d92d).

  <a id="reading-method-capi_ab6a32337b55d92d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18818)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18818):**

  ```lm2
  crypto.mbedtls\psa_aead_encrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последовательность операций по шифрованию сообщения с аутентификацией следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализировать object операции одним из method, описанных в документации для #psa_aead_operation_t, например.
  #PSA_AEAD_OPERATION_INIT.
  -# Вызовите psa_aead_encrypt_setup(), чтобы указать алгоритм и ключ.
  -# При необходимости вызовите psa_aead_set_lengths(), чтобы указать длину входных данных для последующих вызовов psa_aead_update_ad() и psa_aead_update(). Подробности смотрите в документации psa_aead_set_lengths().
  -# Вызовите psa_aead_generate_nonce() или psa_aead_set_nonce(), чтобы сгенерировать или установить nonce. Вам следует использовать psa_aead_generate_nonce(), если протокол, который вы реализуете, не требует определенного значения nonce.
  -# Вызовите psa_aead_update_ad() ноль, один или несколько раз, каждый раз передавая фрагмент незашифрованных дополнительных аутентифицированных данных.
  -# Вызовите psa_aead_update() ноль, один или несколько раз, каждый раз передавая фрагмент сообщения для шифрования.
  -# Вызов psa_aead_finish().

  Если ошибка возникает на любом этапе после вызова psa_aead_encrypt_setup(), операцию необходимо будет сбросить вызовом psa_aead_abort(). Приложение может вызвать psa_aead_abort() в любое время после инициализации операции.

  После успешного вызова psa_aead_encrypt_setup() приложение должно в конечном итоге завершить операцию. Следующие события прекращают
  операция:
  - Успешный вызов psa_aead_finish().
  - Вызов psa_aead_abort().

  Ключ несовместим с `alg.`. Алгоритм не поддерживается или не является алгоритмом AEAD.

  Установите ключ для операции многочастного шифрования с проверкой подлинности.

  </details>

  **Реализация C:** [psa_crypto.c:5187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5187)

  Источник: [psa_crypto.c:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5186) · [crypto.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2254) · [LMX adapter: crypto.lm2:18780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c4e9f06ddd23307).

  <a id="reading-method-capi_0c4e9f06ddd23307"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18912)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18912):**

  ```lm2
  crypto.mbedtls\psa_aead_finish(input_operation input_ciphertext input_ciphertext_size input_ciphertext_length input_tag input_tag_size input_tag_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Операция должна быть предварительно настроена с помощью psa_aead_encrypt_setup().

  Эта function завершает authentication дополнительных данных,
  полученных конкатенацией входных данных предыдущих calls
  psa_aead_update_ad(), вместе с plaintext, полученным конкатенацией
  входных данных предыдущих calls psa_aead_update().

  У этой function два output buffers:
  - `ciphertext` содержит оставшийся ciphertext, сохранённый в buffer
  при предыдущих calls psa_aead_update().
  - `tag` содержит authentication tag.

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_aead_abort().

  alg), где `key_type` — type ключа, а `alg` — алгоритм, который использовался для настройки операции.
  - #PSA_AEAD_FINISH_OUTPUT_MAX_SIZE оценивает максимальный выходной размер любого поддерживаемого алгоритма AEAD.
  key_type и `key_bits` — это type и разрядность ключа, а `alg` — это
  алгоритм, который использовался при вызове psa_aead_encrypt_setup().
  - #PSA_AEAD_TAG_MAX_SIZE оценивает максимальный размер тега любого поддерживаемого алгоритма AEAD.
  key_bits, `alg`) или #PSA_AEAD_TAG_MAX_SIZE можно использовать для определения требуемого размера buffer `tag`.

  Завершите шифрование сообщения в составной операции AEAD.

  </details>

  **Реализация C:** [psa_crypto.c:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5538)

  Источник: [psa_crypto.c:5537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5537) · [crypto.h:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2652) · [LMX adapter: crypto.lm2:18881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a478072b569e31b1).

  <a id="reading-method-capi_a478072b569e31b1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18841)

  Создайте случайный одноразовый номер для операции шифрования с аутентификацией.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `nonce` слишком мал.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция шифрования aead без установленного значения nonce), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18841):**

  ```lm2
  crypto.mbedtls\psa_aead_generate_nonce(input_operation input_nonce input_nonce_size input_nonce_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует случайный одноразовый номер для операции шифрования с аутентификацией, размер которого соответствует выбранному алгоритму, type ключа и размеру ключа.

  Приложение должно вызвать psa_aead_encrypt_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_aead_abort().

  Создайте случайный одноразовый номер / IV для составной операции AEAD.

  </details>

  **Реализация C:** [psa_crypto.c:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5238)

  Источник: [psa_crypto.c:5237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5237) · [crypto.h:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2390) · [LMX adapter: crypto.lm2:18823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_85ead072fec7edea).

  <a id="reading-method-capi_85ead072fec7edea"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20786)

  Возвращает начальное значение для object операции AEAD.

  **Форма вызова [`psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20786):**

  ```lm2
  crypto.mbedtls\psa_aead_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-192) · [LMX adapter: crypto.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20780)

  Источник: [crypto.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2250) · [LMX adapter: crypto.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20780) · [crypto.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2252) · [LMX adapter: crypto.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_88e4c4dc89cdedee).

  <a id="reading-method-capi_88e4c4dc89cdedee"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L18932)

  Объявите длину сообщения и дополнительные данные для AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT По крайней мере одна из длин неприемлема для выбранного алгоритма.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, а psa_aead_update_ad() и psa_aead_update() еще не должны быть вызваны), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L18932):**

  ```lm2
  crypto.mbedtls\psa_aead_set_lengths(input_operation input_ad_length input_plaintext_length)
  ```

  <a id="worked-capi_1f24662b2c8e3974"></a>
  **Пример на LMX · `psa_aead_set_lengths`**

  Вызовем `psa_aead_set_lengths` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :crypto.mbedtls\psa_status_t crypto.mbedtls\psa_aead_set_lengths(operation ad_length plaintext_length)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать эту function перед вызовом psa_aead_update_ad() или psa_aead_update(), если этого требует алгоритм операции. Если алгоритм этого не требует, вызов этой function не является обязательным, но если эта function вызывается, реализация должна обеспечить соблюдение длины.

  Вы можете вызвать эту function до или после установки nonce с помощью psa_aead_set_nonce() или psa_aead_generate_nonce().

  - Для #PSA_ALG_CCM требуется вызов этой function.
  - Для #PSA_ALG_CHACHA20_POLY1305 длина открытого текста не должна превышать `UINT32_MAX * 64` byte.
  - Для других алгоритмов AEAD, определенных в этой спецификации, вызов этой function не требуется.
  - Алгоритм, определенный поставщиком, см. в документации поставщика.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_aead_abort().

  Объявите длину сообщения и дополнительные данные для составного AEAD.

  </details>

  **Реализация C:** [psa_crypto.c:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5323)

  Источник: [psa_crypto.c:5322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5322) · [crypto.h:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2469) · [LMX adapter: crypto.lm2:18917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1f24662b2c8e3974).

  <a id="reading-method-capi_1f24662b2c8e3974"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18741)

  Установите nonce для операции шифрования или дешифрования с проверкой подлинности.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT Размер `nonce` неприемлем для выбранного алгоритма.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, без установленного значения nonce), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18741):**

  ```lm2
  crypto.mbedtls\psa_aead_set_nonce(input_operation input_nonce input_nonce_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает nonce для операции шифрования или дешифрования с аутентификацией.

  Приложение должно вызвать psa_aead_encrypt_setup() или psa_aead_decrypt_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_aead_abort().

  Установите nonce для операции многочастного шифрования или дешифрования с аутентификацией.

  Примечание. При шифровании приложения должны использовать psa_aead_generate_nonce() вместо этой function, если только не реализован протокол, требующий неслучайного IV.

  </details>

  **Реализация C:** [psa_crypto.c:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5301)

  Источник: [psa_crypto.c:5299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5299) · [crypto.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2430) · [LMX adapter: crypto.lm2:18725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18725)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7c72fe519f0a209c).

  <a id="reading-method-capi_7c72fe519f0a209c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L18775)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L18775):**

  ```lm2
  crypto.mbedtls\psa_aead_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед вызовом этой function необходимо:
  1. Вызовите psa_aead_encrypt_setup() или psa_aead_decrypt_setup().
  Выбор function настройки определяет, будет ли эта function шифровать или расшифровывать входные данные.
  2. Установите nonce с помощью psa_aead_generate_nonce() или psa_aead_set_nonce().
  3. Call psa_aead_update_ad() для передачи всех дополнительных данных.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_aead_abort().

  alg, `input_length`), где key_type — type ключа, а `alg` — алгоритм, который использовался для настройки операции.
  - #PSA_AEAD_UPDATE_OUTPUT_MAX_SIZE(\p input_length) оценивает максимальный выходной размер любого поддерживаемого алгоритма AEAD.

  Зашифруйте или дешифруйте фрагмент сообщения в активной многочастной операции AEAD.

  предупреждение: при расшифровке, пока psa_aead_verify() не вернет #PSA_SUCCESS, нет гарантии, что введенные данные действительны. Поэтому, пока вы не вызовете psa_aead_verify() и она не вернет #PSA_SUCCESS:
  - Не используйте выходные данные каким-либо иным образом, кроме как сохраните их в конфиденциальном месте. Если вы предпримете какое-либо действие, зависящее от предварительных расшифрованных данных, это действие необходимо будет отменить, если введенные данные окажутся недействительными. Более того, если злоумышленник сможет заметить, что это действие имело место (например, по времени), он сможет использовать этот факт как оракул для расшифровки любого сообщения, зашифрованного тем же ключом.
  - В частности, не копируйте выходные данные куда-либо, кроме memory или места хранения, к которым у вас есть эксклюзивный доступ.

  Эта function не требует, чтобы входные данные были выровнены по какой-либо конкретной границе блока. Если реализация может обрабатывать только целый блок за раз, она должна использовать весь предоставленный ввод, но может задержать окончание соответствующего вывода до тех пор, пока последующий вызов psa_aead_update(), psa_aead_finish()  или psa_aead_verify() не предоставит достаточный ввод. Объем данных, которые могут быть задержаны таким образом, ограничен #PSA_AEAD_UPDATE_OUTPUT_SIZE.

  </details>

  **Реализация C:** [psa_crypto.c:5451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5451)

  Источник: [psa_crypto.c:5449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5449) · [crypto.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2564) · [LMX adapter: crypto.lm2:18746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ffb3c0ccbbbd0dc5).

  <a id="reading-method-capi_ffb3c0ccbbbd0dc5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18721)

  Передайте дополнительные данные в активную операцию AEAD.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT Общая длина входных данных превышает длину дополнительных данных, которая ранее была указана с помощью psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным, иметь установленный одноразовый номер, иметь установленную длину, если это требуется алгоритмом, а psa_aead_update() еще не должен быть вызван), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18721):**

  ```lm2
  crypto.mbedtls\psa_aead_update_ad(input_operation input_input input_input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнительные данные аутентифицируются, но не шифруются.

  Вы можете вызывать эту function несколько раз для передачи последовательных фрагментов дополнительных данных. Вы не можете вызывать эту function после передачи данных для шифрования или дешифрования с помощью psa_aead_update().

  Перед вызовом этой function необходимо:
  1. Вызовите psa_aead_encrypt_setup() или psa_aead_decrypt_setup().
  2. . Установите nonce с помощью psa_aead_generate_nonce() или psa_aead_set_nonce().

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_aead_abort().

  Передайте дополнительные данные в активную составную операцию AEAD.

  предупреждение: при расшифровке, пока psa_aead_verify() не вернет #PSA_SUCCESS, нет гарантии, что введенные данные действительны. Поэтому, пока вы не вызвали psa_aead_verify() и он не вернул #PSA_SUCCESS, рассматривайте входные данные как недоверенные и приготовьтесь отменить любое действие, которое зависит от входных данных, если psa_aead_verify() возвращает статус ошибки.

  </details>

  **Реализация C:** [psa_crypto.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5394)

  Источник: [psa_crypto.c:5393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5393) · [crypto.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2516) · [LMX adapter: crypto.lm2:18703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_eaee7d69ca8c9502).

  <a id="reading-method-capi_eaee7d69ca8c9502"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18876)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18876):**

  ```lm2
  crypto.mbedtls\psa_aead_verify(input_operation input_plaintext input_plaintext_size input_plaintext_length input_tag input_tag_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Операция должна быть настроена с помощью psa_aead_decrypt_setup().

  Эта function завершает аутентифицированную расшифровку сообщения.
  компоненты:

  - Дополнительные данные, состоящие из объединения входных данных, переданных предыдущим вызовам psa_aead_update_ad().
  - Зашифрованный текст, состоящий из объединения входных данных, переданных предыдущим вызовам psa_aead_update().
  — Тег, передаваемый при вызове этой function.

  Если тег аутентификации верен, эта function выводит все оставшиеся
  открытый текст и сообщает об успехе. Если тег аутентификации неверен, эта function возвращает #PSA_ERROR_INVALID_SIGNATURE.

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_aead_abort().

  alg), где `key_type` — type ключа, а `alg` — алгоритм, который использовался для настройки операции.
  - #PSA_AEAD_VERIFY_OUTPUT_MAX_SIZE оценивается как
  максимальный выходной размер любого поддерживаемого алгоритма AEAD.

  Завершите аутентификацию и расшифровку сообщения в составной операции AEAD.

  Примечание. Реализации должны приложить все усилия, чтобы гарантировать, что сравнение фактического тега и ожидаемого тега выполняется за постоянное время.

  </details>

  **Реализация C:** [psa_crypto.c:5592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5592)

  Источник: [psa_crypto.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5590) · [crypto.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2739) · [LMX adapter: crypto.lm2:18846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18846)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_42cd6bb114231ebc).

  <a id="reading-method-capi_42cd6bb114231ebc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Поток защищённых сообщений

Состояние потока связывает последовательные сообщения; push и pull обрабатывают отправку и приём.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `k`, `header` | Key — 32 байта. `init_push` создаёт `state` и `header`[24]; получатель передаёт этот `header` в init_pull с тем же ключом. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push читает сообщение и добавляет 17 байтов к ciphertext; pull восстанавливает plaintext. Длины — байты, указатели *_p получают записанный размер. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются для отдельного сообщения; pull получает те же байты. |
| `tag`, `tag_p` | Это тег типа сообщения: MESSAGE, PUSH, REKEY или FINAL. Push получает `tag`, pull записывает его в `tag_p`; MAC обрабатывается внутри ciphertext. |

- [`crypto.crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7761)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7761):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_abytes()
  ```

  <a id="worked-capi_129ebac4408885bd"></a>
  **Пример на LMX · `crypto_secretstream_xchacha20poly1305_abytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_secretstream_xchacha20poly1305_abytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_secretstream_xchacha20poly1305_abytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [secretstream_xchacha20poly1305.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-271)

  Источник: [crypto_secretstream_xchacha20poly1305.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-20) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_129ebac4408885bd).

  <a id="reading-method-capi_129ebac4408885bd"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7766)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7766):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-277)

  Источник: [crypto_secretstream_xchacha20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2626b7d5dec43b92).

  <a id="reading-method-capi_2626b7d5dec43b92"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3133)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3133):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_init_pull(input_state input_header input_k)
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-68)

  Источник: [crypto_secretstream_xchacha20poly1305.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-86) · [LMX adapter: crypto.lm2:3123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_53d0f60891f050ae).

  <a id="reading-method-capi_53d0f60891f050ae"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3198)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3198):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_init_push(input_state input_header input_k)
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-43)

  Источник: [crypto_secretstream_xchacha20poly1305.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-71) · [LMX adapter: crypto.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b64db7543d27a40d).

  <a id="reading-method-capi_b64db7543d27a40d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7771)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7771):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-283)

  Источник: [crypto_secretstream_xchacha20poly1305.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_94231f0d2a95bb91).

  <a id="reading-method-capi_94231f0d2a95bb91"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8596)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8596):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_keygen(input_k)
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-36)

  Источник: [crypto_secretstream_xchacha20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-66) · [LMX adapter: crypto.lm2:8591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e7e41a104bdb9b2b).

  <a id="reading-method-capi_e7e41a104bdb9b2b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7776)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7776):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-289)

  Источник: [crypto_secretstream_xchacha20poly1305.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a015ac5d27bc007).

  <a id="reading-method-capi_2a015ac5d27bc007"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3158)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3158):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_pull(input_state input_m input_mlen_p input_tag_p input_c input_clen input_ad input_adlen)
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-180)

  Источник: [crypto_secretstream_xchacha20poly1305.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-93) · [LMX adapter: crypto.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3138)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_152e09fea7aeacef).

  <a id="reading-method-capi_152e09fea7aeacef"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3182)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3182):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_push(input_state input_c input_clen_p input_m input_mlen input_ad input_adlen input_tag)
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-111)

  Источник: [crypto_secretstream_xchacha20poly1305.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-78) · [LMX adapter: crypto.lm2:3163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b24ee97ff44b32cc).

  <a id="reading-method-capi_b24ee97ff44b32cc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8196)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8196):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_rekey(input_state)
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-83)

  Источник: [crypto_secretstream_xchacha20poly1305.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-101) · [LMX adapter: crypto.lm2:8192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ca372a9e9888eb6f).

  <a id="reading-method-capi_ca372a9e9888eb6f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7781)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7781):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_statebytes()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-265)

  Источник: [crypto_secretstream_xchacha20poly1305.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-63) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9803c6142137e14e).

  <a id="reading-method-capi_9803c6142137e14e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8058)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8058):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_final()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-313)

  Источник: [crypto_secretstream_xchacha20poly1305.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-54) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9df39aa25ba84d7d).

  <a id="reading-method-capi_9df39aa25ba84d7d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8063)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8063):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_message()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-295)

  Источник: [crypto_secretstream_xchacha20poly1305.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-40) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_922c8d4c5faac1d5).

  <a id="reading-method-capi_922c8d4c5faac1d5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8068)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8068):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_push()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-301)

  Источник: [crypto_secretstream_xchacha20poly1305.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-44) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8c73247af09ee71).

  <a id="reading-method-capi_f8c73247af09ee71"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8073)

  **Форма вызова [`crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8073):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
  ```

  **Реализация C:** [secretstream_xchacha20poly1305.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=ru#line-307)

  Источник: [crypto_secretstream_xchacha20poly1305.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ac611aa1cc7f12b6).

  <a id="reading-method-capi_ac611aa1cc7f12b6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
