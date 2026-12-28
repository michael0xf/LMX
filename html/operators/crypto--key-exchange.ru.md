# Согласование ключей

Согласование ключей — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `crypto`. [`crypto.sodium` · Согласование ключей в Mix](#crypto-kx).

Согласование ключей получает общий секрет из своей закрытой и чужой открытой части. Функции box используют ключи сторон для защищённого обмена сообщениями; варианты beforenm/afternm позволяют отдельно подготовить и повторно использовать общее состояние.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2128) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9883) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25604) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-key-exchange"></a>
## Согласование ключей

### Защищённые сообщения между сторонами

Ключи сторон и nonce задают контекст сообщения; open проверяет и расшифровывает полученный результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt получает открытый ключ получателя и секретный ключ отправителя; open — открытый ключ отправителя и свой секретный ключ. Keypair записывает оба ключа; `seed` воспроизводит пару. |
| `m`, `mlen`, `c`, `clen` | `m` — plaintext, `c` — ciphertext; encrypt читает `m` и пишет `c`, open читает `c` и пишет `m`. Длины — байты. |
| `n`, `mac`, `k` | `n` — nonce выбранного box primitive; detached хранит `mac` отдельно. Beforenm записывает общий ключ `k`, afternm читает этот готовый ключ. |

Буферы key/nonce/`mac` имеют размеры своего семейства. Низкоуровневая padded-форма box/open использует нулевой префикс по ZEROBYTES/BOXZEROBYTES; easy и detached получают сообщение без этого префикса.

- [`crypto.crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3714)

  -- Интерфейс предварительных вычислений --

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3714):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_beforenm(input_k input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-41)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-94) · [LMX adapter: crypto.lm2:3692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3692) · [crypto_box_curve25519xchacha20poly1305.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-97) · [LMX adapter: crypto.lm2:3692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_41dcaa3eab80c653).

  <a id="reading-method-capi_41dcaa3eab80c653"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6661)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6661):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_beforenmbytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-186)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2c67e4ab2f235cfc).

  <a id="reading-method-capi_2c67e4ab2f235cfc"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4751)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4751):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-66)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-75) · [LMX adapter: crypto.lm2:4733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4733) · [box_curve25519xchacha20poly1305.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d45aa3c512685a1d).

  <a id="reading-method-capi_d45aa3c512685a1d"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4810)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4810):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-58)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-119) · [LMX adapter: crypto.lm2:4794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4794) · [box_curve25519xchacha20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3d799db22ce972c0).

  <a id="reading-method-capi_3d799db22ce972c0"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4189)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4189):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_easy(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-101)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4160) · [box_curve25519xchacha20poly1305.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_be437771e8fa0d5b).

  <a id="reading-method-capi_be437771e8fa0d5b"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4306)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4306):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_easy_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-87)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-103) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [box_curve25519xchacha20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63030973f7b3de83).

  <a id="reading-method-capi_63030973f7b3de83"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8286)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8286):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_keypair(input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-32)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-52) · [LMX adapter: crypto.lm2:8278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8278) · [box_curve25519xchacha20poly1305.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e226c1c08335c0cc).

  <a id="reading-method-capi_e226c1c08335c0cc"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6666)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6666):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_macbytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-198)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8a7ec65a5ae04e80).

  <a id="reading-method-capi_8a7ec65a5ae04e80"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6671)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6671):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_messagebytes_max()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-204)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8ca7ac853c782db8).

  <a id="reading-method-capi_8ca7ac853c782db8"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6676)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6676):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_noncebytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-192)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aba21e1f9fc78f1e).

  <a id="reading-method-capi_aba21e1f9fc78f1e"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3987)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3987):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-123)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:3969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3969) · [box_curve25519xchacha20poly1305.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1e706948ccd5dcc2).

  <a id="reading-method-capi_1e706948ccd5dcc2"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3929)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3929):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-114)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-128) · [LMX adapter: crypto.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3913) · [box_curve25519xchacha20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2ff4f378d382be1a).

  <a id="reading-method-capi_2ff4f378d382be1a"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4236)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4236):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-155)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-66) · [LMX adapter: crypto.lm2:4219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4219) · [box_curve25519xchacha20poly1305.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2c86433b427f9950).

  <a id="reading-method-capi_2c86433b427f9950"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4475)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4475):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_open_easy_afternm(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-142)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-111) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4460) · [box_curve25519xchacha20poly1305.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_03dd7d2e601bd5bb).

  <a id="reading-method-capi_03dd7d2e601bd5bb"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6681)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6681):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_publickeybytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-174)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_33736fcbab0ae76f).

  <a id="reading-method-capi_33736fcbab0ae76f"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4058)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4058):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_seal(input_c input_m input_mlen input_pk)
  ```

  **Реализация C:** [box_seal_curve25519xchacha20poly1305.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=ru#line-30)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-146) · [LMX adapter: crypto.lm2:4047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_659a4df01dede12b).

  <a id="reading-method-capi_659a4df01dede12b"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4569)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4569):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_seal_open(input_m input_c input_clen input_pk input_sk)
  ```

  **Реализация C:** [box_seal_curve25519xchacha20poly1305.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=ru#line-56)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-153) · [LMX adapter: crypto.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a43699e8e2c3c758).

  <a id="reading-method-capi_a43699e8e2c3c758"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6686)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6686):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_sealbytes()
  ```

  **Реализация C:** [box_seal_curve25519xchacha20poly1305.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=ru#line-78)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-143) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d43b81ae49224387).

  <a id="reading-method-capi_d43b81ae49224387"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6691)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6691):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_secretkeybytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-180)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-26) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7a05c2d4f2428c4d).

  <a id="reading-method-capi_7a05c2d4f2428c4d"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4687)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4687):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-18)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-46) · [LMX adapter: crypto.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4676) · [box_curve25519xchacha20poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f0918f49e4a3f42c).

  <a id="reading-method-capi_f0918f49e4a3f42c"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6696)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6696):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xchacha20poly1305_seedbytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-168)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b9bdc843978416e5).

  <a id="reading-method-capi_b9bdc843978416e5"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4203)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4203):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-72)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-75) · [LMX adapter: crypto.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4160) · [box_curve25519xsalsa20poly1305.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_80fa07e9c5887cac).

  <a id="reading-method-capi_80fa07e9c5887cac"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4318)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4318):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-52)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-93) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4281) · [box_curve25519xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2d54e27c6bb58565).

  <a id="reading-method-capi_2d54e27c6bb58565"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3724)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3724):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_beforenm(input_k input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-35)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:3692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3692) · [box_curve25519xsalsa20poly1305.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3366708b2ccf973a).

  <a id="reading-method-capi_3366708b2ccf973a"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6701)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6701):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_beforenmbytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-126)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_40484ea358fb6f45).

  <a id="reading-method-capi_40484ea358fb6f45"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6707)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6707):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
  ```

  <a id="worked-capi_d6adce4a84795977"></a>
  **Пример на LMX · `crypto_box_curve25519xsalsa20poly1305_boxzerobytes`**

  Сравним результат `crypto_box_curve25519xsalsa20poly1305_boxzerobytes` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-144)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-62) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_box_curve25519xsalsa20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-66) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d6adce4a84795977).

  <a id="reading-method-capi_d6adce4a84795977"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8294)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8294):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_keypair(input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-26)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-52) · [LMX adapter: crypto.lm2:8278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8278) · [box_curve25519xsalsa20poly1305.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b97195cdce7d0e58).

  <a id="reading-method-capi_b97195cdce7d0e58"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6712)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6712):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_macbytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-150)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-37) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_28b74d98f44e99ff).

  <a id="reading-method-capi_28b74d98f44e99ff"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6717)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6717):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_messagebytes_max()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-156)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_90af8c1dcbe8bebd).

  <a id="reading-method-capi_90af8c1dcbe8bebd"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6722)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6722):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_noncebytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-132)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0118b0c7ceb0d399).

  <a id="reading-method-capi_0118b0c7ceb0d399"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4250)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4250):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_open(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-91)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-84) · [LMX adapter: crypto.lm2:4219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4219) · [box_curve25519xsalsa20poly1305.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f5b760a9e7fbb651).

  <a id="reading-method-capi_f5b760a9e7fbb651"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4487)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4487):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_open_afternm(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-62)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-101) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4460) · [box_curve25519xsalsa20poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e63569c31022dede).

  <a id="reading-method-capi_e63569c31022dede"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6727)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6727):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_publickeybytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-114)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a24c0e4da2500fc0).

  <a id="reading-method-capi_a24c0e4da2500fc0"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6732)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6732):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_secretkeybytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-120)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ba4499e170d8b35a).

  <a id="reading-method-capi_ba4499e170d8b35a"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4697)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4697):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-12)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-46) · [LMX adapter: crypto.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4676) · [box_curve25519xsalsa20poly1305.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c231c86d93785601).

  <a id="reading-method-capi_c231c86d93785601"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6737)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6737):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_seedbytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-108)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_488be996e0cb2de9).

  <a id="reading-method-capi_488be996e0cb2de9"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6742)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6742):**

  ```lm2
  crypto.libsodium\crypto_box_curve25519xsalsa20poly1305_zerobytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-138)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9da792742a5c7c2c).

  <a id="reading-method-capi_9da792742a5c7c2c"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

<a id="crypto-kx"></a>
### Согласование ключей в Mix

При подключении к владельцу документа редактор выступает клиентом, владелец — сервером. Оба знают свою пару ключей и проверенный открытый ключ соседа. Закрытый ключ `sk` остаётся у его владельца. [Знакомство узлов](../../docs/com.mtk.map/http/network/RELAY.md#ключи) включает сверку отпечатков.

Каждая сторона получает два ключа. Для сообщения редактора нужны `tx` на клиенте и `rx` на сервере. Для ответа нужны `tx` на сервере и `rx` на клиенте. Так устроен [обмен между узлами Mix](../../docs/com.mtk.map/http/shared/secure/keys.lm2#L116).

### Вызовы пакета `crypto.sodium`

Добавьте в метод строку `import: @crypto.sodium` и вызовите `crypto.sodium\start\init()`. Отрицательный результат означает ошибку инициализации. В таблице слева — методы рабочего пакета, справа — подробная справка по соответствующим функциям библиотеки.

| Вызов LMX | Назначение | Функция |
| --- | --- | --- |
| [`crypto.sodium\pair\generate(pk sk)`](../../lmx-dev/libraries/crypto/crypto.lm2#L25) | Записывает новую пару в два буфера. | [`crypto_kx_keypair`](#crypto-kx-keypair) |
| [`crypto.sodium\seededPair\generate(pk sk seed)`](../../lmx-dev/libraries/crypto/crypto.lm2#L43) | Воспроизводит пару по секретному блоку `seed`. | [`crypto_kx_seed_keypair`](#crypto-kx-seed-keypair) |
| [`crypto.sodium\session\client(rx tx clientPk clientSk serverPk)`](../../lmx-dev/libraries/crypto/crypto.lm2#L34) | Записывает ключи приёма и отправки клиента. | [`crypto_kx_client_session_keys`](#crypto-kx-client-session-keys) |
| [`crypto.sodium\session\server(rx tx serverPk serverSk clientPk)`](../../lmx-dev/libraries/crypto/crypto.lm2#L36) | Записывает ключи приёма и отправки сервера. | [`crypto_kx_server_session_keys`](#crypto-kx-server-session-keys) |
| [`crypto.sodium\kxSize\publicKey()`](../../lmx-dev/libraries/crypto/crypto.lm2#L47) | Размер открытого ключа `pk` в байтах. | [`crypto_kx_publickeybytes`](#crypto-kx-publickeybytes) |
| [`crypto.sodium\kxSize\secretKey()`](../../lmx-dev/libraries/crypto/crypto.lm2#L49) | Размер закрытого ключа `sk` в байтах. | [`crypto_kx_secretkeybytes`](#crypto-kx-secretkeybytes) |
| [`crypto.sodium\kxSize\seed()`](../../lmx-dev/libraries/crypto/crypto.lm2#L51) | Размер исходного блока `seed` в байтах. | [`crypto_kx_seedbytes`](#crypto-kx-seedbytes) |
| [`crypto.sodium\kxSize\sessionKey()`](../../lmx-dev/libraries/crypto/crypto.lm2#L53) | Размер каждого из двух ключей `rx` и `tx` в байтах. | [`crypto_kx_sessionkeybytes`](#crypto-kx-sessionkeybytes) |
| [`crypto.sodium\kxName\primitive()`](../../lmx-dev/libraries/crypto/crypto.lm2#L58) | Имя алгоритма `x25519blake2b`. Строка принадлежит библиотеке. | [`crypto_kx_primitive`](#crypto-kx-primitive) |

Для `pk`, `sk`, `seed`, `rx` и `tx` выделяют отдельные буферы. Методам передают адреса первых байтов (`@byte`). Все четыре функции размера возвращают `size_t`. В этой версии каждое значение равно 32. Создание пары и согласование ключей возвращают `int`. Используйте результат только при коде 0.

### Проверка двух направлений

В [примере на LMX](../../lmx-dev/libraries/crypto/tests/kx.lm2) обе стороны работают в одном процессе, чтобы можно было сравнить результаты. Первые два вызова получают ключи каждой стороны. Затем программа попарно сравнивает ключи отправителя и получателя.

```lm2
if: crypto.sodium\session\client(clientRx clientTx clientPk clientSk serverPk) != 0
    return: 1
if: crypto.sodium\session\server(serverRx serverTx serverPk serverSk clientPk) != 0
    return: 2
if: c.sodium_memcmp(clientTx serverRx 32U) != 0 || c.sodium_memcmp(serverTx clientRx 32U) != 0
    return: 3
return: 0
```

[Сценарий проверки](../../lmx-dev/libraries/crypto/tests/kx.sh) проверяет все девять привязок. При коде 0 ключ отправителя совпал с ключом получателя в обоих направлениях. В сетевой программе роли разделены между двумя процессами. Сеансовые ключи по сети не пересылают.

### Справочник адаптеров `crypto.libsodium`

<a id="crypto-kx-client-session-keys"></a>

- [`crypto.libsodium\crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6188)

  **Форма вызова [`crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6188):**

  ```lm2
  crypto.libsodium\crypto_kx_client_session_keys(input_rx input_tx input_client_pk input_client_sk input_server_pk)
  ```

  **Реализация C:** [crypto_kx.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-34)

  Источник: [crypto_kx.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:6188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6188)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_71772a08077e8b9b).

  <a id="reading-method-capi_71772a08077e8b9b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-keypair"></a>

- [`crypto.libsodium\crypto_kx_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6155)

  **Форма вызова [`crypto_kx_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6155):**

  ```lm2
  crypto.libsodium\crypto_kx_keypair(input_pk input_sk)
  ```

  **Реализация C:** [crypto_kx.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-23)

  Источник: [crypto_kx.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:6155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7d50767ae7769312).

  <a id="reading-method-capi_7d50767ae7769312"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-primitive"></a>

- [`crypto.libsodium\crypto_kx_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6337)

  **Форма вызова [`crypto_kx_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6337):**

  ```lm2
  crypto.libsodium\crypto_kx_primitive()
  ```

  **Реализация C:** [crypto_kx.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-140)

  Источник: [crypto_kx.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_151cc178675cf2b8).

  <a id="reading-method-capi_151cc178675cf2b8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-publickeybytes"></a>

- [`crypto.libsodium\crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7279)

  **Форма вызова [`crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7279):**

  ```lm2
  crypto.libsodium\crypto_kx_publickeybytes()
  ```

  **Реализация C:** [crypto_kx.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-116)

  Источник: [crypto_kx.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:7279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-7279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8748a7d48209f00e).

  <a id="reading-method-capi_8748a7d48209f00e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-secretkeybytes"></a>

- [`crypto.libsodium\crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7284)

  **Форма вызова [`crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7284):**

  ```lm2
  crypto.libsodium\crypto_kx_secretkeybytes()
  ```

  **Реализация C:** [crypto_kx.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-122)

  Источник: [crypto_kx.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:7284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-7284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b776d79e737ce07).

  <a id="reading-method-capi_0b776d79e737ce07"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-seed-keypair"></a>

- [`crypto.libsodium\crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6169)

  **Форма вызова [`crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6169):**

  ```lm2
  crypto.libsodium\crypto_kx_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [crypto_kx.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-13)

  Источник: [crypto_kx.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:6169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ea00f13feea4d622).

  <a id="reading-method-capi_ea00f13feea4d622"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-seedbytes"></a>

- [`crypto.libsodium\crypto_kx_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7289)

  **Форма вызова [`crypto_kx_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7289):**

  ```lm2
  crypto.libsodium\crypto_kx_seedbytes()
  ```

  <a id="worked-capi_2e9791bb3578b8af"></a>
  **Пример на LMX · `crypto_kx_seedbytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_kx_seedbytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_kx_seedbytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_kx.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-128)

  Источник: [crypto_kx.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-7289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2e9791bb3578b8af).

  <a id="reading-method-capi_2e9791bb3578b8af"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-server-session-keys"></a>

- [`crypto.libsodium\crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6206)

  **Форма вызова [`crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6206):**

  ```lm2
  crypto.libsodium\crypto_kx_server_session_keys(input_rx input_tx input_server_pk input_server_sk input_client_pk)
  ```

  **Реализация C:** [crypto_kx.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-75)

  Источник: [crypto_kx.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-55) · [LMX adapter: crypto.lm2:6206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cfdebc6301b469e8).

  <a id="reading-method-capi_cfdebc6301b469e8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="crypto-kx-sessionkeybytes"></a>

- [`crypto.libsodium\crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7294)

  **Форма вызова [`crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7294):**

  ```lm2
  crypto.libsodium\crypto_kx_sessionkeybytes()
  ```

  **Реализация C:** [crypto_kx.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-134)

  Источник: [crypto_kx.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:7294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-7294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_36e6b0a8f6c1d4d3).

  <a id="reading-method-capi_36e6b0a8f6c1d4d3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Получение общего секрета

Вычисление использует свою закрытую и чужую открытую часть; параметры группы выбирают до обмена.

| Аргументы | Назначение и применение |
| --- | --- |
| `n`, `p`, `q`, `private_key`, `curve_point` | Scalar multiplication читает scalar `n` и point p и записывает q; Monocypher inverse получает `private_key` и `curve_point` и записывает `blind_salt`. |
| `your_secret_key`, `their_public_key`, `raw_shared_secret`, `secret_key`, `public_key`, `pk`, `sk` | X25519 использует 32-байтовые ключи и необработанный общий секрет. `public_key`-функции получают секретный ключ и записывают открытый ключ. |
| `ctx`, `dhm`, `grp`, `grp_id`, `gid`, `side`, `param` | Mbed TLS `dhm`/ECDH context и group определяют параметры обмена; `side` выбирает свою или чужую сторону при импорте ключа. |
| `output`, `output_size`, `olen`, `buf`, `blen`, `input`, `ilen`, `p`, `end` | Serialize/read/write передаёт обменные данные с длиной в байтах; `output`/`olen` принимает вычисленный секрет. ASN.1 parsing продвигает p до `end`. |
| `f_rng`, `p_rng`, `P`, `G`, `d`, `Q`, `z` | `dhm` задаёт modulus P и generator `G`; ECDH — секретный скаляр `d`, точка другой стороны Q и результат `z`. RNG передаётся со своим состоянием. |
| `dest`, `x_size`, `dhmin`, `dhminlen`, `path` | `dest` получает выбранное большое число из DHM. `x_size` задаёт размер создаваемого секретного показателя в байтах. `dhmin`/`dhminlen` — закодированные параметры DHM и их длина; PEM учитывает завершающий NUL. `path` задаёт файл этих параметров. |
| `alg`, `key`, `peer_key`, `peer_key_length`, `output_length` | В PSA `alg` выбирает алгоритм, `peer_key` содержит открытый ключ другой стороны длиной `peer_key_length` байт, `output_length` получает размер секрета. В ECDH `key` — импортируемая пара ключей Mbed TLS. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto.crypto_scalarmult`](../../docs/core_catalog/bindings/crypto.lm2#L3737)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult`](../../docs/core_catalog/bindings/crypto.lm2#L3737):**

  ```lm2
  crypto.libsodium\crypto_scalarmult(input_q input_n input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

  Или, если это не вариант, вместо этого используйте crypto_kx() API .

  </details>

  **Реализация C:** [crypto_scalarmult.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-17)

  Источник: [crypto_scalarmult.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:3728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3728) · [crypto_scalarmult.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:3728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3728)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c4ccb01e98572c3).

  <a id="reading-method-capi_5c4ccb01e98572c3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_base`](../../docs/core_catalog/bindings/crypto.lm2#L3597)

  **Форма вызова [`crypto_scalarmult_base`](../../docs/core_catalog/bindings/crypto.lm2#L3597):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_base(input_q input_n)
  ```

  **Реализация C:** [crypto_scalarmult.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-11)

  Источник: [crypto_scalarmult.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-26) · [LMX adapter: crypto.lm2:3590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4dbe1b778c7fc29e).

  <a id="reading-method-capi_4dbe1b778c7fc29e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7639)

  **Форма вызова [`crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7639):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_bytes()
  ```

  **Реализация C:** [crypto_scalarmult.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-24)

  Источник: [crypto_scalarmult.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-15) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9e9209d0ac8436cc).

  <a id="reading-method-capi_9e9209d0ac8436cc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3745)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3745):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_curve25519(input_q input_n input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

  Или, если это не вариант, вместо этого используйте crypto_kx() API .

  </details>

  **Реализация C:** [scalarmult_curve25519.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-15)

  Источник: [crypto_scalarmult_curve25519.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-20) · [LMX adapter: crypto.lm2:3728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3728) · [crypto_scalarmult_curve25519.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:3728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3728)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_81ff33abd79bf195).

  <a id="reading-method-capi_81ff33abd79bf195"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3603)

  **Форма вызова [`crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3603):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_curve25519_base(input_q input_n)
  ```

  **Реализация C:** [scalarmult_curve25519.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-31)

  Источник: [crypto_scalarmult_curve25519.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:3590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_906ae1f67710f387).

  <a id="reading-method-capi_906ae1f67710f387"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7644)

  **Форма вызова [`crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7644):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_curve25519_bytes()
  ```

  **Реализация C:** [scalarmult_curve25519.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-38)

  Источник: [crypto_scalarmult_curve25519.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-14) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_03d04b6964d23d99).

  <a id="reading-method-capi_03d04b6964d23d99"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7649)

  **Форма вызова [`crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7649):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_curve25519_scalarbytes()
  ```

  **Реализация C:** [scalarmult_curve25519.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-44)

  Источник: [crypto_scalarmult_curve25519.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d4107c57c416e135).

  <a id="reading-method-capi_d4107c57c416e135"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6372)

  **Форма вызова [`crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6372):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_primitive()
  ```

  **Реализация C:** [crypto_scalarmult.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-5)

  Источник: [crypto_scalarmult.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-23) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_260a04dcca335ace).

  <a id="reading-method-capi_260a04dcca335ace"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/crypto.lm2#L3768)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/crypto.lm2#L3768):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_ristretto255(input_q input_n input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

  Или, если это не вариант, вместо этого используйте crypto_kx() API .

  </details>

  **Реализация C:** [scalarmult_ristretto255_ref10.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-10)

  Источник: [crypto_scalarmult_ristretto255.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:3728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3728) · [crypto_scalarmult_ristretto255.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:3728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3728)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_eb11abe146ab3a3b).

  <a id="reading-method-capi_eb11abe146ab3a3b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/crypto.lm2#L3621)

  **Форма вызова [`crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/crypto.lm2#L3621):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_ristretto255_base(input_q input_n)
  ```

  **Реализация C:** [scalarmult_ristretto255_ref10.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-34)

  Источник: [crypto_scalarmult_ristretto255.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-35) · [LMX adapter: crypto.lm2:3590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b794fc5e2f7d5ea).

  <a id="reading-method-capi_6b794fc5e2f7d5ea"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7664)

  **Форма вызова [`crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7664):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_ristretto255_bytes()
  ```

  **Реализация C:** [scalarmult_ristretto255_ref10.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-54)

  Источник: [crypto_scalarmult_ristretto255.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-15) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_33e7500d6061f8f0).

  <a id="reading-method-capi_33e7500d6061f8f0"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7669)

  **Форма вызова [`crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7669):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_ristretto255_scalarbytes()
  ```

  **Реализация C:** [scalarmult_ristretto255_ref10.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-60)

  Источник: [crypto_scalarmult_ristretto255.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-19) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d7da76e9c4f5ec47).

  <a id="reading-method-capi_d7da76e9c4f5ec47"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7674)

  **Форма вызова [`crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7674):**

  ```lm2
  crypto.libsodium\crypto_scalarmult_scalarbytes()
  ```

  **Реализация C:** [crypto_scalarmult.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-30)

  Источник: [crypto_scalarmult.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-19) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1ca5b40ff9e44101).

  <a id="reading-method-capi_1ca5b40ff9e44101"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26280)

  **Форма вызова [`crypto_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26280):**

  ```lm2
  crypto.monocypher\crypto_x25519(input_raw_shared_secret input_your_secret_key input_their_public_key)
  ```

  **Реализация C:** [monocypher.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1578)

  Источник: [monocypher.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-194) · [LMX adapter: crypto.lm2:26273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26273)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_fcbcd438516c5b1d).

  <a id="reading-method-capi_fcbcd438516c5b1d"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

  <a id="scenario-monocypher-shared-secret"></a>
  **Получить общий секрет у двух участников**

  Для двух заданных секретных ключей получим открытые ключи X25519. Каждый участник выполнит обмен со своим секретным и чужим открытым ключом.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherSharedSecret:
      return: int
      run:
          [32]uint8_t: alice bob alicePublic bobPublic left right leftKey rightKey zero
          i :size_t 0
          while: i < 32
              alice[i] := i + 1
              bob[i] := 64 - i
              zero[i] := 0
              i += 1
          crypto.crypto_x25519_public_key(@alicePublic[0] @alice[0])
          crypto.crypto_x25519_public_key(@bobPublic[0] @bob[0])
          crypto.crypto_x25519(@left[0] @alice[0] @bobPublic[0])
          crypto.crypto_x25519(@right[0] @bob[0] @alicePublic[0])
          ok :int (crypto.crypto_verify32(@left[0] @right[0]) = 0 && crypto.crypto_verify32(@left[0] @zero[0]) != 0)
          crypto.crypto_blake2b(@leftKey[0] 32 @left[0] 32)
          crypto.crypto_blake2b(@rightKey[0] 32 @right[0] 32)
          if: crypto.crypto_verify32(@leftKey[0] @rightKey[0]) != 0
              ok := 0
          crypto.crypto_wipe(@alice[0] 32)
          crypto.crypto_wipe(@bob[0] 32)
          crypto.crypto_wipe(@left[0] 32)
          crypto.crypto_wipe(@right[0] 32)
          crypto.crypto_wipe(@leftKey[0] 32)
          crypto.crypto_wipe(@rightKey[0] 32)
          if: ok = 0 || crypto.crypto_verify32(@alice[0] @zero[0]) != 0
              return: 1
          standard.puts("monocypher-shared-secret: ok")
          return: 0
  ```

  Обе стороны получают один ненулевой общий секрет, затем одинаковый 32-байтный результат BLAKE2b. Временные секретные данные стираются после сравнения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.lm3&lang=ru&ref=main#line-1)

- [`crypto.crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/crypto.lm2#L26215)

  **Форма вызова [`crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/crypto.lm2#L26215):**

  ```lm2
  crypto.monocypher\crypto_x25519_dirty_fast(input_pk input_sk)
  ```

  **Реализация C:** [monocypher.c:2558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2558)

  Источник: [monocypher.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-212) · [LMX adapter: crypto.lm2:26209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26209)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_1016e58fc612ff24).

  <a id="reading-method-capi_1016e58fc612ff24"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/crypto.lm2#L26222)

  "Dirty" версии x25519_public_key(). Используйте с crypto_elligator_rev(). Утечка bit 3 private key.

  **Форма вызова [`crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/crypto.lm2#L26222):**

  ```lm2
  crypto.monocypher\crypto_x25519_dirty_small(input_pk input_sk)
  ```

  **Реализация C:** [monocypher.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2477)

  Источник: [monocypher.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-208) · [LMX adapter: crypto.lm2:26209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26209) · [monocypher.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-211) · [LMX adapter: crypto.lm2:26209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26209)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_bff702dac6edc445).

  <a id="reading-method-capi_bff702dac6edc445"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_x25519_inverse`](../../docs/core_catalog/bindings/crypto.lm2#L26269)

  скаляр "division" Используется для OPRF. Имейте в виду, что экспоненциальное ослепление менее безопасно, чем key exchange Диффи-Хеллмана.

  **Форма вызова [`crypto_x25519_inverse`](../../docs/core_catalog/bindings/crypto.lm2#L26269):**

  ```lm2
  crypto.monocypher\crypto_x25519_inverse(input_blind_salt input_private_key input_curve_point)
  ```

  **Реализация C:** [monocypher.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2822)

  Источник: [monocypher.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-201) · [LMX adapter: crypto.lm2:26260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26260) · [monocypher.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-204) · [LMX adapter: crypto.lm2:26260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26260)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9b94762901977381).

  <a id="reading-method-capi_9b94762901977381"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.crypto_x25519_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L26244)

  key exchange (X-25519) ----------------------

  **Форма вызова [`crypto_x25519_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L26244):**

  ```lm2
  crypto.monocypher\crypto_x25519_public_key(input_public_key input_secret_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Общие секреты не совсем случайны.
  Хэшируйте их, чтобы получить фактический общий ключ.

  </details>

  **Реализация C:** [monocypher.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1589)

  Источник: [monocypher.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-187) · [LMX adapter: crypto.lm2:26237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26237) · [monocypher.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-192) · [LMX adapter: crypto.lm2:26237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26237)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_ed05323c05397ef7).

  <a id="reading-method-capi_ed05323c05397ef7"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15353)

  Эта function извлекает и экспортирует общий секрет (G^Y)^X мод `P.`.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15353):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_calc_secret(input_ctx input_output input_output_size input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  argument f_rng.

  NULL, если `f_rng` не требует parameter context.

  Примечание. Если `f_rng` не `NULL`, он используется для ослепления входа в качестве меры противодействия атакам по времени. Ослепление используется только в том случае, если наш private key `X` используется повторно и не используется иначе. Мы рекомендуем всегда передавать код, отличный от NULL.

  </details>

  **Реализация C:** [dhm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-393)

  Источник: [dhm.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-256) · [LMX adapter: crypto.lm2:15333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15333) · [dhm.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-282) · [LMX adapter: crypto.lm2:15333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e74bea513a26805d).

  <a id="reading-method-capi_e74bea513a26805d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21949)

  Эта function освобождает и очищает компоненты context DHM.

  **Форма вызова [`mbedtls_dhm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21949):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите компоненты ключа DHM.

  </details>

  **Реализация C:** [dhm.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-446)

  Источник: [dhm.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-443) · [dhm.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-323) · [LMX adapter: crypto.lm2:21943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21943)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4150a3f29ff2ca5b).

  <a id="reading-method-capi_4150a3f29ff2ca5b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21240)

  Эта function возвращает размер простого модуля в bit.

  **Результат:** Размер простого модуля в bit, то есть число n такое, что 2^(n-1) <= P < 2^n.

  **Форма вызова [`mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21240):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_get_bitlen(input_ctx)
  ```

  **Реализация C:** [dhm.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-104)

  Источник: [dhm.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-287) · [LMX adapter: crypto.lm2:21233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21233) · [dhm.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-295) · [LMX adapter: crypto.lm2:21233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29eb9ccde53fa04a).

  <a id="reading-method-capi_29eb9ccde53fa04a"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21247)

  Эта function возвращает размер простого модуля в byte.

  **Результат:** Размер простого модуля в byte, т. е. число n такое, что 2^(8*(n-1)) <= P < 2^(8*n).

  **Форма вызова [`mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21247):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_get_len(input_ctx)
  ```

  <a id="worked-capi_2638bc299427e9e9"></a>
  **Пример на LMX · `mbedtls_dhm_get_len`**

  Сверим ответ `mbedtls_dhm_get_len` с контрольным значением `expected` того же типа.

  ```lm2
  observed :size_t crypto.mbedtls\mbedtls_dhm_get_len(ctx)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dhm.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-109)

  Источник: [dhm.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-297) · [LMX adapter: crypto.lm2:21233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21233) · [dhm.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-305) · [LMX adapter: crypto.lm2:21233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2638bc299427e9e9).

  <a id="reading-method-capi_2638bc299427e9e9"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/crypto.lm2#L12264)

  Эта function копирует parameter ключа DHM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_DHM_BAD_INPUT_DATA, если `param` недействителен.
  error code `MBEDTLS_ERR_MPI_XXX` в случае сбоя копирования.

  **Форма вызова [`mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/crypto.lm2#L12264):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_get_value(input_ctx input_param input_dest)
  ```

  **Реализация C:** [dhm.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-114)

  Источник: [dhm.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-307) · [LMX adapter: crypto.lm2:12252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12252) · [dhm.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-319) · [LMX adapter: crypto.lm2:12252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cffe5b006fa3aff3).

  <a id="reading-method-capi_cffe5b006fa3aff3"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21955)

  Эта function инициализирует context DHM.

  **Форма вызова [`mbedtls_dhm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21955):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_init(input_ctx)
  ```

  **Реализация C:** [dhm.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-99)

  Источник: [dhm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-119) · [LMX adapter: crypto.lm2:21943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21943) · [dhm.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-124) · [LMX adapter: crypto.lm2:21943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21943)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b63c0c380273ab07).

  <a id="reading-method-capi_b63c0c380273ab07"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15268)

  Эта function генерирует key pair DHM и экспортирует ее открытую часть вместе с parameter DHM в format, используемом в сообщении подтверждения TLS ServerKeyExchange.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15268):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_make_params(input_ctx input_x_size input_output input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` не требует parameter context.

  Примечание. Эта function предполагает, что parameter DHM `ctx`->P и `ctx`->G уже установлены правильно. Для этого используйте mbedtls_dhm_set_group() ниже в сочетании с mbedtls_mpi_read_binary() и mbedtls_mpi_read_string().

  Примечание. При рукопожатии TLS сервер генерирует и экспортирует ключевой материал DHM.

  </details>

  **Реализация C:** [dhm.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-224)

  Источник: [dhm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-152) · [LMX adapter: crypto.lm2:15245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15245) · [dhm.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-184) · [LMX adapter: crypto.lm2:15245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_64ff9a5aa4ed23eb).

  <a id="reading-method-capi_64ff9a5aa4ed23eb"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15293)

  Эта function создает key pair DHM и экспортирует необработанный public key в format с прямым порядком байтов.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15293):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_make_public(input_ctx input_x_size input_output input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. buffer назначения всегда записывается полностью, чтобы содержать представление G^X mod P с обратным порядком byte.
  Если он больше `ctx`->len, он соответственно дополняется нулевыми byte в начале.

  </details>

  **Реализация C:** [dhm.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-309)

  Источник: [dhm.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-227) · [LMX adapter: crypto.lm2:15273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15273) · [dhm.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-251) · [LMX adapter: crypto.lm2:15273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15273)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c729e349bc4d3a09).

  <a id="reading-method-capi_c729e349bc4d3a09"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/crypto.lm2#L15240)

  Эта function анализирует parameter DHM в format PEM или DER.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` или `MBEDTLS_ERR_PEM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/crypto.lm2#L15240):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_parse_dhm(input_dhm input_dhmin input_dhminlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разобрать parameter DHM

  </details>

  **Реализация C:** [dhm.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-470)

  Источник: [dhm.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-467) · [dhm.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-334) · [LMX adapter: crypto.lm2:15229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ca194a05a3571706).

  <a id="reading-method-capi_ca194a05a3571706"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/crypto.lm2#L15207)

  Эта function загружает и анализирует parameter DHM из файла.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` или `MBEDTLS_ERR_PEM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/crypto.lm2#L15207):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_parse_dhmfile(input_dhm input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузка и анализ parameter DHM

  </details>

  **Реализация C:** [dhm.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-615)

  Источник: [dhm.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-612) · [dhm.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-352) · [LMX adapter: crypto.lm2:15198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d8681b7abe988ce).

  <a id="reading-method-capi_6d8681b7abe988ce"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15328)

  Эта function анализирует parameter DHM в сообщении установления связи TLS ServerKeyExchange (модуль DHM, генератор и public key).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15328):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_read_params(input_ctx input_p input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализ parameter ServerKeyExchange

  Примечание. При рукопожатии TLS клиент настраивает свой context DHM на основе материала открытого ключа сервера DHM.

  </details>

  **Реализация C:** [dhm.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-147)

  Источник: [dhm.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-144) · [dhm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-126) · [LMX adapter: crypto.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e60ad086d4ab218).

  <a id="reading-method-capi_3e60ad086d4ab218"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15225)

  Эта function импортирует необработанное общедоступное значение узла.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15225):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_read_public(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Импортируйте общедоступное значение узла G^Y.

  Примечание. При рукопожатии TLS сервер импортирует открытый ключ DHM Клиента.

  </details>

  **Реализация C:** [dhm.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-290)

  Источник: [dhm.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-287) · [dhm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-208) · [LMX adapter: crypto.lm2:15212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_32fbaee02b6b64c1).

  <a id="reading-method-capi_32fbaee02b6b64c1"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10105)

  Процедура проверки DMH.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10105):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [dhm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-666)

  Источник: [dhm.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-663) · [dhm.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-370) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_58e3839c231bff56).

  <a id="reading-method-capi_58e3839c231bff56"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/crypto.lm2#L15308)

  Эта function устанавливает простой модуль и генератор.

  **Результат:** `0` в случае успеха.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/crypto.lm2#L15308):**

  ```lm2
  crypto.mbedtls\mbedtls_dhm_set_group(input_ctx input_P input_G)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите простой модуль и генератор

  Примечание. Эту function можно использовать для установки `ctx`->P, `ctx`->G при подготовке к mbedtls_dhm_make_params().

  </details>

  **Реализация C:** [dhm.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-273)

  Источник: [dhm.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-270) · [dhm.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-189) · [LMX adapter: crypto.lm2:15298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_901c14c73b41455c).

  <a id="reading-method-capi_901c14c73b41455c"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15447)

  Эта function извлекает и экспортирует общий секрет.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Еще один error code `MBEDTLS_ERR_ECP_XXX` при сбое.

  **Фрагмент исходного примера:**

  ```c
   * Calculate secrets
   */
  mbedtls_printf("  . Calculate secrets...");
  fflush(stdout);

  ret = mbedtls_ecdh_calc_secret(&ctx_cli, &cli_olen, secret_cli,
                                 sizeof(secret_cli),
                                 mbedtls_ctr_drbg_random, &ctr_drbg);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_calc_secret returned %d\n",
                     ret);
      goto exit;
  }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15447):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_calc_secret(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это последняя function, используемая как клиентом, так и серверами TLS.

  Примечание. Если `f_rng` не NULL, он используется для реализации контрмер против атак по побочным каналам.
  Для получения дополнительной информации см. mbedtls_ecp_mul().

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-667)

  Источник: [ecdh.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-400) · [LMX adapter: crypto.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15426) · [ecdh.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-430) · [LMX adapter: crypto.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_14b251e8ddaccc1e).

  <a id="reading-method-capi_14b251e8ddaccc1e"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10272)

  Проверьте, можно ли использовать данную группу для ECDH.

  **Результат:** `1`, если группу можно использовать, `0` в противном случае.

  **Форма вызова [`mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10272):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_can_do(input_gid)
  ```

  **Реализация C:** [ecdh.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-39)

  Источник: [ecdh.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-157) · [LMX adapter: crypto.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10265) · [ecdh.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-164) · [LMX adapter: crypto.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10265)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_582cf1f3dee3d645).

  <a id="reading-method-capi_582cf1f3dee3d645"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/crypto.lm2#L16054)

  Эта function вычисляет общий секрет.

  **Результат:** `0` об успехе.
  Другой `MBEDTLS_ERR_ECP_XXX` или

  **Форма вызова [`mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/crypto.lm2#L16054):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_compute_shared(input_grp input_z input_Q input_d input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выполняет второе из двух основных вычислений, реализованных во время key exchange ECDH. Первое основное вычисление выполняется mbedtls_ecdh_gen_public().

  NULL , если `f_rng` имеет значение `NULL` или не требует argument context.

  error code MBEDTLS_MPI_XXX при сбое.

  см.: ecp.h

  Примечание. Если `f_rng` не NULL, он используется для реализации контрмер против атак по побочным каналам.
  Для получения дополнительной информации см. mbedtls_ecp_mul().

  </details>

  **Реализация C:** [ecdh.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-124)

  Источник: [ecdh.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-195) · [LMX adapter: crypto.lm2:16036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16036) · [ecdh.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-226) · [LMX adapter: crypto.lm2:16036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e25ab38ec7f7425e).

  <a id="reading-method-capi_e25ab38ec7f7425e"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/crypto.lm2#L21976)

  Эта function позволяет перезапустить вычисления EC для этого context. (По умолчанию: отключено.)

  **Форма вызова [`mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/crypto.lm2#L21976):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_enable_restart(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включить перезапускаемые операции для context

  см.: `mbedtls_ecp_set_max_ops`()

  Примечание. Невозможно безопасно отключить перезапускаемые вычисления после их включения, кроме как путем освобождения context, который отменяет возможные выполняющиеся операции.

  </details>

  **Реализация C:** [ecdh.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-233)

  Источник: [ecdh.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-230) · [ecdh.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-436) · [LMX adapter: crypto.lm2:21971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21971)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cc8592c6ead0a671).

  <a id="reading-method-capi_cc8592c6ead0a671"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_free`](../../docs/core_catalog/bindings/crypto.lm2#L21983)

  Эта function освобождает context.

  **Фрагмент исходного примера:**

  ```c

      exit_code = MBEDTLS_EXIT_SUCCESS;

  exit:

      mbedtls_ecdh_free(&ctx_srv);
      mbedtls_ecdh_free(&ctx_cli);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_ECDH_C && MBEDTLS_ECP_DP_CURVE25519_ENABLED &&
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_free`](../../docs/core_catalog/bindings/crypto.lm2#L21983):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свободный context

  </details>

  **Реализация C:** [ecdh.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-242)

  Источник: [ecdh.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-239) · [ecdh.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-257) · [LMX adapter: crypto.lm2:21971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21971)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5f8f34bb3228620f).

  <a id="reading-method-capi_5f8f34bb3228620f"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/crypto.lm2#L16075)

  Эта function генерирует пару ключей ECDH на эллиптической кривой.

  **Результат:** `0` об успехе.
  Другой `MBEDTLS_ERR_ECP_XXX` или

  **Форма вызова [`mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/crypto.lm2#L16075):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_gen_public(input_grp input_d input_Q input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выполняет первое из двух основных вычислений, реализованных во время key exchange ECDH. Второе основное вычисление выполняется mbedtls_ecdh_compute_shared().

  NULL  в том случае, если `f_rng` не нуждается в argument context.

  error code MBEDTLS_MPI_XXX при сбое.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-81)

  Источник: [ecdh.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-166) · [LMX adapter: crypto.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16059) · [ecdh.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-191) · [LMX adapter: crypto.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_563e67105ec47fa3).

  <a id="reading-method-capi_563e67105ec47fa3"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L21967)

  Верните группу ECP для предоставленного context.

  **Результат:** `mbedtls_ecp_group_id` context.

  **Форма вызова [`mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L21967):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_get_grp_id(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Для доступа к field, специфичным для группы, пользователи должны использовать `mbedtls_ecp_curve_info_from_grp_id` или `mbedtls_ecp_group_load` для извлеченного `group_id`.

  </details>

  **Реализация C:** [ecdh.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-147)

  Источник: [ecdh.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-144) · [LMX adapter: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21960) · [ecdh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-155) · [LMX adapter: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_39acbbee270091b4).

  <a id="reading-method-capi_39acbbee270091b4"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/crypto.lm2#L15421)

  Эта function устанавливает context ECDH из ключа EC.

  **Результат:** `0` об успехе.
  Еще один error code `MBEDTLS_ERR_ECP_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/crypto.lm2#L15421):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_get_params(input_ctx input_key input_side)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он используется клиентами и серверами вместо ServerKeyExchange для статического ECDH и импортирует parameter ECDH из ключевой информации EC сертификата.

  Получить parameter из пары ключей

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-445)

  Источник: [ecdh.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-442) · [ecdh.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-324) · [LMX adapter: crypto.lm2:15409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9367fcc276d43c0d).

  <a id="reading-method-capi_9367fcc276d43c0d"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_init`](../../docs/core_catalog/bindings/crypto.lm2#L21989)

  Эта function инициализирует context ECDH.

  **Фрагмент исходного примера:**

  ```c
  const unsigned char *p_cli_to_srv = cli_to_srv;

  ((void) argc);
  ((void) argv);

  mbedtls_ecdh_init(&ctx_cli);
  mbedtls_ecdh_init(&ctx_srv);
  mbedtls_ctr_drbg_init(&ctr_drbg);

  /*
   * Initialize random number generation
   */
  mbedtls_printf("  . Seed the random number generator...");
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_init`](../../docs/core_catalog/bindings/crypto.lm2#L21989):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [ecdh.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-159)

  Источник: [ecdh.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-156) · [ecdh.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-231) · [LMX adapter: crypto.lm2:21971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21971)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_66f46bf339fab42f).

  <a id="reading-method-capi_66f46bf339fab42f"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15462)

  Эта function генерирует key pair EC и экспортирует ее в format, используемом в сообщении подтверждения связи TLS ServerKeyExchange.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Еще один error code `MBEDTLS_ERR_ECP_XXX` при сбое.

  **Фрагмент исходного примера:**

  ```c
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_setup returned %d\n", ret);
      goto exit;
  }

  ret = mbedtls_ecdh_make_params(&ctx_cli, &cli_olen, cli_to_srv,
                                 sizeof(cli_to_srv),
                                 mbedtls_ctr_drbg_random, &ctr_drbg);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_make_params returned %d\n",
                     ret);
      goto exit;
  }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15462):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_make_params(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вторая function, используемая сервером TLS для наборов шифров ECDHE. (Он вызывается после mbedtls_ecdh_setup().)

  NULL  в том случае, если `f_rng` не требует argument context.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-337)

  Источник: [ecdh.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-266) · [LMX adapter: crypto.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15426) · [ecdh.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-291) · [LMX adapter: crypto.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7b107838cfcb980e).

  <a id="reading-method-capi_7b107838cfcb980e"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15476)

  Эта function генерирует public key и экспортирует его как payload TLS ClientKeyExchange.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Еще один error code `MBEDTLS_ERR_ECP_XXX` при сбое.

  **Фрагмент исходного примера:**

  ```c
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_read_params returned %d\n",
                     ret);
      goto exit;
  }

  ret = mbedtls_ecdh_make_public(&ctx_srv, &srv_olen, srv_to_cli,
                                 sizeof(srv_to_cli),
                                 mbedtls_ctr_drbg_random, &ctr_drbg);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_make_public returned %d\n",
                     ret);
      goto exit;
  }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15476):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_make_public(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вторая function, используемая клиентом TLS для наборов шифров ECDH(E).

  NULL в случае, если `f_rng` не нуждается в argument context.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-537)

  Источник: [ecdh.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-347) · [LMX adapter: crypto.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15426) · [ecdh.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-373) · [LMX adapter: crypto.lm2:15426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dc4b62ebccfc4c0).

  <a id="reading-method-capi_1dc4b62ebccfc4c0"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15372)

  Эта function анализирует parameter ECDHE в сообщении подтверждения связи TLS ServerKeyExchange.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` при сбое.

  **Фрагмент исходного примера:**

  ```c
   * Server: initialize context and generate keypair
   */
  mbedtls_printf("  . Server: read params, generate public key...");
  fflush(stdout);

  ret = mbedtls_ecdh_read_params(&ctx_srv, &p_cli_to_srv,
                                 p_cli_to_srv + sizeof(cli_to_srv));
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_read_params returned %d\n",
                     ret);
      goto exit;
  }

  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15372):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_read_params(input_ctx input_buf input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочтите parameter ServerKeyExchange (RFC 4492)
  struct {ECParameters curve_params; ECPoint public; } ServerECDHParams;

  Примечание. При рукопожатии TLS клиент настраивает свой context ECDHE на основе материала открытого ключа сервера ECDHE.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-385)

  Источник: [ecdh.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-378) · [ecdh.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-296) · [LMX adapter: crypto.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fb2140df2921c02b).

  <a id="reading-method-capi_fb2140df2921c02b"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15390)

  Эта function анализирует и обрабатывает payload ECDHE сообщения TLS ClientKeyExchange.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` при сбое.

  **Фрагмент исходного примера:**

  ```c
   * Client: read public key
   */
  mbedtls_printf("  . Client: read public key...");
  fflush(stdout);

  ret = mbedtls_ecdh_read_public(&ctx_cli, srv_to_cli,
                                 sizeof(srv_to_cli));
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_read_public returned %d\n",
                     ret);
      goto exit;
  }

  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15390):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_read_public(input_ctx input_buf input_blen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это третья function, используемая сервером TLS для наборов шифров ECDH(E). (Он вызывается после mbedtls_ecdh_setup() и mbedtls_ecdh_make_params().)

  Разобрать и импортировать общедоступную ценность клиента

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-589)

  Источник: [ecdh.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-586) · [ecdh.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-378) · [LMX adapter: crypto.lm2:15377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e5a70c8e6e17be6a).

  <a id="reading-method-capi_e5a70c8e6e17be6a"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/crypto.lm2#L15404)

  Эта function устанавливает context ECDH с предоставленной информацией.

  **Результат:** `0` об успехе.

  **Фрагмент исходного примера:**

  ```c
   * Client: initialize context and generate keypair
   */
  mbedtls_printf("  . Set up client context, generate EC key pair...");
  fflush(stdout);

  ret = mbedtls_ecdh_setup(&ctx_cli, MBEDTLS_ECP_DP_CURVE25519);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_setup returned %d\n", ret);
      goto exit;
  }

  ret = mbedtls_ecdh_make_params(&ctx_cli, &cli_olen, cli_to_srv,
                                 sizeof(cli_to_srv),
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/crypto.lm2#L15404):**

  ```lm2
  crypto.mbedtls\mbedtls_ecdh_setup(input_ctx input_grp_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать после mbedtls_ecdh_init(), но до mbedtls_ecdh_make_params(). Нет необходимости вызывать эту function перед mbedtls_ecdh_read_params().

  Это первая function, используемая сервером TLS для наборов шифров ECDHE.

  context настройки

  </details>

  **Реализация C:** [ecdh.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-193)

  Источник: [ecdh.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-190) · [ecdh.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-238) · [LMX adapter: crypto.lm2:15395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d99a70451a69ccac).

  <a id="reading-method-capi_d99a70451a69ccac"></a>

  [По теме: Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)

- [`crypto.psa_raw_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L11767)

  Выполните соглашение о ключах и верните необработанный общий секрет.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_raw_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L11767):**

  ```lm2
  crypto.mbedtls\psa_raw_key_agreement(input_alg input_private_key input_peer_key input_peer_key_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg не является алгоритмом согласования ключей, или private_key не совместим с `alg`, или `peer_key` недействителен для `alg` или несовместим с private_key.
  output_size . Слишком маленький алгоритм alg не поддерживается.

  предупреждение: необработанный результат алгоритма согласования ключей, такого как алгоритм Диффи-Хеллмана с конечным field или эллиптическая кривая Диффи-Хеллмана, имеет отклонения и не должен использоваться непосредственно в качестве ключевого материала. Вместо этого его следует передать в качестве входных данных для алгоритма получения ключа. Чтобы связать соглашение о ключах с key derivation, используйте psa_key_derivation_key_agreement() и другие function из интерфейса key derivation.

  </details>

  **Реализация C:** [psa_crypto.c:7899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-7899)

  Источник: [crypto.h:4108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4108) · [LMX adapter: crypto.lm2:11739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11739) · [crypto.h:4158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4158) · [LMX adapter: crypto.lm2:11739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ebc04b77f0e46f9).

  <a id="reading-method-capi_6ebc04b77f0e46f9"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
