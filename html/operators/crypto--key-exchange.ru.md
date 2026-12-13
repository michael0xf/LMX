# Согласование ключей

Согласование ключей — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Согласование ключей получает общий секрет из своей закрытой и чужой открытой части. Функции box используют ключи сторон для защищённого обмена сообщениями; варианты beforenm/afternm позволяют отдельно подготовить и повторно использовать общее состояние.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2136) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L9986) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L25774) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3966)

  -- Интерфейс предварительных вычислений --

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3966):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenm(input_k input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-41)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-94) · [Адаптер LMX: crypto.lm2:3943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3943) · [crypto_box_curve25519xchacha20poly1305.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:3943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3943)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_41dcaa3eab80c653).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6982)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6982):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenmbytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-186)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2c67e4ab2f235cfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5026)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5026):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-66)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-75) · [Адаптер LMX: crypto.lm2:5005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5005) · [box_curve25519xchacha20poly1305.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d45aa3c512685a1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5089)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5089):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-58)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-119) · [Адаптер LMX: crypto.lm2:5071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5071) · [box_curve25519xchacha20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3d799db22ce972c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4454)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4454):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-101)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-57) · [Адаптер LMX: crypto.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4423) · [box_curve25519xchacha20poly1305.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_be437771e8fa0d5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4574)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4574):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-87)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-103) · [Адаптер LMX: crypto.lm2:4548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4548) · [box_curve25519xchacha20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63030973f7b3de83).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8608)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8608):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_keypair(input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-32)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8599) · [box_curve25519xchacha20poly1305.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e226c1c08335c0cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6987)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6987):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_macbytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-198)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8a7ec65a5ae04e80).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6992)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6992):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_messagebytes_max()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-204)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8ca7ac853c782db8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6997)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6997):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_noncebytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-192)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aba21e1f9fc78f1e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4250)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4250):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-123)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-85) · [Адаптер LMX: crypto.lm2:4229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4229) · [box_curve25519xchacha20poly1305.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1e706948ccd5dcc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4189)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4189):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-114)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-128) · [Адаптер LMX: crypto.lm2:4171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4171) · [box_curve25519xchacha20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2ff4f378d382be1a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4503)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4503):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-155)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4484) · [box_curve25519xchacha20poly1305.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2c86433b427f9950).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4744)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4744):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy_afternm(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-142)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-111) · [Адаптер LMX: crypto.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4728) · [box_curve25519xchacha20poly1305.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_03dd7d2e601bd5bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7002)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7002):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_publickeybytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-174)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-22) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_33736fcbab0ae76f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4321)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4321):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal(input_c input_m input_mlen input_pk)
  ```

  **Реализация C:** [box_seal_curve25519xchacha20poly1305.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=ru#line-30)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-146) · [Адаптер LMX: crypto.lm2:4310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_659a4df01dede12b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4839)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4839):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal_open(input_m input_c input_clen input_pk input_sk)
  ```

  **Реализация C:** [box_seal_curve25519xchacha20poly1305.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=ru#line-56)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-153) · [Адаптер LMX: crypto.lm2:4826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a43699e8e2c3c758).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7007)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7007):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_sealbytes()
  ```

  **Реализация C:** [box_seal_curve25519xchacha20poly1305.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=ru#line-78)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-143) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d43b81ae49224387).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7012)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7012):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_secretkeybytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-180)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7a05c2d4f2428c4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4959)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4959):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-18)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:4947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4947) · [box_curve25519xchacha20poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f0918f49e4a3f42c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7017)

  **Форма вызова [`crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7017):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seedbytes()
  ```

  **Реализация C:** [box_curve25519xchacha20poly1305.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=ru#line-168)

  Источник: [crypto_box_curve25519xchacha20poly1305.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b9bdc843978416e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4468)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4468):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-72)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-75) · [Адаптер LMX: crypto.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4423) · [box_curve25519xsalsa20poly1305.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_80fa07e9c5887cac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4586)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4586):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-52)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-93) · [Адаптер LMX: crypto.lm2:4548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4548) · [box_curve25519xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2d54e27c6bb58565).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3976)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3976):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_beforenm(input_k input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-35)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-57) · [Адаптер LMX: crypto.lm2:3943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3943) · [box_curve25519xsalsa20poly1305.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3366708b2ccf973a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7022)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7022):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_beforenmbytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-126)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_40484ea358fb6f45).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7028)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7028):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
  ```

  <a id="worked-capi_d6adce4a84795977"></a>
  **Пример на LMX · `crypto_box_curve25519xsalsa20poly1305_boxzerobytes`**

  Сравним результат `crypto_box_curve25519xsalsa20poly1305_boxzerobytes` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-144)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754) · [crypto_box_curve25519xsalsa20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d6adce4a84795977).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8616)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8616):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_keypair(input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-26)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8599) · [box_curve25519xsalsa20poly1305.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b97195cdce7d0e58).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7033)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7033):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_macbytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-150)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-37) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_28b74d98f44e99ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7038)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7038):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_messagebytes_max()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-156)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_90af8c1dcbe8bebd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7043)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7043):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_noncebytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-132)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0118b0c7ceb0d399).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4517)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4517):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-91)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4484) · [box_curve25519xsalsa20poly1305.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f5b760a9e7fbb651).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4756)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4756):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open_afternm(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-62)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-101) · [Адаптер LMX: crypto.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4728) · [box_curve25519xsalsa20poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e63569c31022dede).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7048)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7048):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_publickeybytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-114)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a24c0e4da2500fc0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7053)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7053):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_secretkeybytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-120)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ba4499e170d8b35a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4969)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4969):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-12)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:4947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4947) · [box_curve25519xsalsa20poly1305.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c231c86d93785601).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7058)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7058):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_seedbytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-108)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_488be996e0cb2de9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7063)

  **Форма вызова [`crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7063):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_zerobytes()
  ```

  **Реализация C:** [box_curve25519xsalsa20poly1305.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=ru#line-138)

  Источник: [crypto_box_curve25519xsalsa20poly1305.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9da792742a5c7c2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Ключи направлений сеанса

Клиентская и серверная формы получают отдельные ключи для приёма и передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk`, `seed` | Keypair записывает открытый ключ и секретный ключ; seed_keypair получает `seed` для воспроизводимой пары. |
| `client_pk`, `client_sk`, `server_pk`, `server_sk` | Client/server session keys получает свою пару и открытый ключ другой стороны. |
| `rx`, `tx` | Выходные ключи приёма и передачи: client `rx` соответствует server `tx`, client `tx` — server `rx`. Размеры ключей возвращают size-функции семейства. |

- [`crypto\crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6506)

  **Форма вызова [`crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6506):**

  ```lm2
  crypto\libsodium\crypto_kx_client_session_keys(input_rx input_tx input_client_pk input_client_sk input_server_pk)
  ```

  **Реализация C:** [crypto_kx.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-34)

  Источник: [crypto_kx.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:6489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_71772a08077e8b9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6469)

  **Форма вызова [`crypto_kx_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6469):**

  ```lm2
  crypto\libsodium\crypto_kx_keypair(input_pk input_sk)
  ```

  **Реализация C:** [crypto_kx.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-23)

  Источник: [crypto_kx.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:6462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7d50767ae7769312).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6658)

  **Форма вызова [`crypto_kx_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6658):**

  ```lm2
  crypto\libsodium\crypto_kx_primitive()
  ```

  **Реализация C:** [crypto_kx.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-140)

  Источник: [crypto_kx.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_151cc178675cf2b8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7600)

  **Форма вызова [`crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7600):**

  ```lm2
  crypto\libsodium\crypto_kx_publickeybytes()
  ```

  **Реализация C:** [crypto_kx.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-116)

  Источник: [crypto_kx.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8748a7d48209f00e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7605)

  **Форма вызова [`crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7605):**

  ```lm2
  crypto\libsodium\crypto_kx_secretkeybytes()
  ```

  **Реализация C:** [crypto_kx.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-122)

  Источник: [crypto_kx.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b776d79e737ce07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6484)

  **Форма вызова [`crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6484):**

  ```lm2
  crypto\libsodium\crypto_kx_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [crypto_kx.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-13)

  Источник: [crypto_kx.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ea00f13feea4d622).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7610)

  **Форма вызова [`crypto_kx_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7610):**

  ```lm2
  crypto\libsodium\crypto_kx_seedbytes()
  ```

  <a id="worked-capi_2e9791bb3578b8af"></a>
  **Пример на LMX · `crypto_kx_seedbytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_kx_seedbytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_kx_seedbytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_kx.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-128)

  Источник: [crypto_kx.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2e9791bb3578b8af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6527)

  **Форма вызова [`crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6527):**

  ```lm2
  crypto\libsodium\crypto_kx_server_session_keys(input_rx input_tx input_server_pk input_server_sk input_client_pk)
  ```

  **Реализация C:** [crypto_kx.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-75)

  Источник: [crypto_kx.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cfdebc6301b469e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7615)

  **Форма вызова [`crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7615):**

  ```lm2
  crypto\libsodium\crypto_kx_sessionkeybytes()
  ```

  **Реализация C:** [crypto_kx.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=ru#line-134)

  Источник: [crypto_kx.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_36e6b0a8f6c1d4d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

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

- [`crypto\crypto_scalarmult`](../../docs/core_catalog/bindings/crypto.lm2#L3990)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult`](../../docs/core_catalog/bindings/crypto.lm2#L3990):**

  ```lm2
  crypto\libsodium\crypto_scalarmult(input_q input_n input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

  Или, если это не вариант, вместо этого используйте crypto_kx() API .

  </details>

  **Реализация C:** [crypto_scalarmult.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-17)

  Источник: [crypto_scalarmult.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980) · [crypto_scalarmult.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c4ccb01e98572c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_base`](../../docs/core_catalog/bindings/crypto.lm2#L3848)

  **Форма вызова [`crypto_scalarmult_base`](../../docs/core_catalog/bindings/crypto.lm2#L3848):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_base(input_q input_n)
  ```

  **Реализация C:** [crypto_scalarmult.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-11)

  Источник: [crypto_scalarmult.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4dbe1b778c7fc29e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7960)

  **Форма вызова [`crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7960):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_bytes()
  ```

  **Реализация C:** [crypto_scalarmult.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-24)

  Источник: [crypto_scalarmult.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-15) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9e9209d0ac8436cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3998)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3998):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519(input_q input_n input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

  Или, если это не вариант, вместо этого используйте crypto_kx() API .

  </details>

  **Реализация C:** [scalarmult_curve25519.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-15)

  Источник: [crypto_scalarmult_curve25519.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-20) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980) · [crypto_scalarmult_curve25519.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_81ff33abd79bf195).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3854)

  **Форма вызова [`crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3854):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519_base(input_q input_n)
  ```

  **Реализация C:** [scalarmult_curve25519.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-31)

  Источник: [crypto_scalarmult_curve25519.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_906ae1f67710f387).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7965)

  **Форма вызова [`crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7965):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519_bytes()
  ```

  **Реализация C:** [scalarmult_curve25519.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-38)

  Источник: [crypto_scalarmult_curve25519.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-14) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_03d04b6964d23d99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7970)

  **Форма вызова [`crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7970):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519_scalarbytes()
  ```

  **Реализация C:** [scalarmult_curve25519.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=ru#line-44)

  Источник: [crypto_scalarmult_curve25519.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d4107c57c416e135).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6693)

  **Форма вызова [`crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6693):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_primitive()
  ```

  **Реализация C:** [crypto_scalarmult.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-5)

  Источник: [crypto_scalarmult.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_260a04dcca335ace).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/crypto.lm2#L4021)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/crypto.lm2#L4021):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255(input_q input_n input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

  Или, если это не вариант, вместо этого используйте crypto_kx() API .

  </details>

  **Реализация C:** [scalarmult_ristretto255_ref10.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-10)

  Источник: [crypto_scalarmult_ristretto255.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980) · [crypto_scalarmult_ristretto255.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_eb11abe146ab3a3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/crypto.lm2#L3872)

  **Форма вызова [`crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/crypto.lm2#L3872):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255_base(input_q input_n)
  ```

  **Реализация C:** [scalarmult_ristretto255_ref10.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-34)

  Источник: [crypto_scalarmult_ristretto255.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b794fc5e2f7d5ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7985)

  **Форма вызова [`crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7985):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255_bytes()
  ```

  **Реализация C:** [scalarmult_ristretto255_ref10.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-54)

  Источник: [crypto_scalarmult_ristretto255.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-15) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_33e7500d6061f8f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7990)

  **Форма вызова [`crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7990):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255_scalarbytes()
  ```

  **Реализация C:** [scalarmult_ristretto255_ref10.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=ru#line-60)

  Источник: [crypto_scalarmult_ristretto255.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d7da76e9c4f5ec47).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7995)

  **Форма вызова [`crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7995):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_scalarbytes()
  ```

  **Реализация C:** [crypto_scalarmult.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=ru#line-30)

  Источник: [crypto_scalarmult.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1ca5b40ff9e44101).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26548)

  **Форма вызова [`crypto_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26548):**

  ```lm2
  crypto\monocypher\crypto_x25519(input_raw_shared_secret input_your_secret_key input_their_public_key)
  ```

  **Реализация C:** [monocypher.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1578)

  Источник: [monocypher.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-194) · [Адаптер LMX: crypto.lm2:26540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26540)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_fcbcd438516c5b1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:194 (monocypher: crypto_x25519)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-194) · [Адаптер LMX: crypto.lm2:26540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26540)

  <a id="scenario-monocypher-shared-secret"></a>
  **Получить общий секрет у двух участников**

  Для двух заданных секретных ключей получим открытые ключи X25519. Каждый участник выполнит обмен со своим секретным и чужим открытым ключом.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherSharedSecret:
      return: int
      run:
          [32]uint8_t: alice
          [32]uint8_t: bob
          [32]uint8_t: alicePublic
          [32]uint8_t: bobPublic
          [32]uint8_t: left
          [32]uint8_t: right
          [32]uint8_t: leftKey
          [32]uint8_t: rightKey
          [32]uint8_t: zero
          size_t: i := 0
          while: i < 32
              alice[i] := i + 1
              bob[i] := 64 - i
              zero[i] := 0
              i += 1
          crypto\crypto_x25519_public_key(@alicePublic[0] @alice[0])
          crypto\crypto_x25519_public_key(@bobPublic[0] @bob[0])
          crypto\crypto_x25519(@left[0] @alice[0] @bobPublic[0])
          crypto\crypto_x25519(@right[0] @bob[0] @alicePublic[0])
          int: ok := crypto\crypto_verify32(@left[0] @right[0]) = 0 && crypto\crypto_verify32(@left[0] @zero[0]) != 0
          crypto\crypto_blake2b(@leftKey[0] 32 @left[0] 32)
          crypto\crypto_blake2b(@rightKey[0] 32 @right[0] 32)
          if: crypto\crypto_verify32(@leftKey[0] @rightKey[0]) != 0
              ok := 0
          crypto\crypto_wipe(@alice[0] 32)
          crypto\crypto_wipe(@bob[0] 32)
          crypto\crypto_wipe(@left[0] 32)
          crypto\crypto_wipe(@right[0] 32)
          crypto\crypto_wipe(@leftKey[0] 32)
          crypto\crypto_wipe(@rightKey[0] 32)
          if: ok = 0 || crypto\crypto_verify32(@alice[0] @zero[0]) != 0
              return: 1
          Standard\puts("monocypher-shared-secret: ok")
          return: 0
  ```

  Обе стороны получают один ненулевой общий секрет, затем одинаковый 32-байтный результат BLAKE2b. Временные секретные данные стираются после сравнения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.lm3&lang=ru&ref=main#line-1)

- [`crypto\crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/crypto.lm2#L26481)

  **Форма вызова [`crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/crypto.lm2#L26481):**

  ```lm2
  crypto\monocypher\crypto_x25519_dirty_fast(input_pk input_sk)
  ```

  **Реализация C:** [monocypher.c:2558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2558)

  Источник: [monocypher.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-212) · [Адаптер LMX: crypto.lm2:26475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_1016e58fc612ff24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:212 (monocypher: crypto_x25519_dirty_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-212) · [Адаптер LMX: crypto.lm2:26475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)

- [`crypto\crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/crypto.lm2#L26488)

  "Dirty" версии x25519_public_key(). Используйте с crypto_elligator_rev(). Утечка bit 3 private key.

  **Форма вызова [`crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/crypto.lm2#L26488):**

  ```lm2
  crypto\monocypher\crypto_x25519_dirty_small(input_pk input_sk)
  ```

  **Реализация C:** [monocypher.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2477)

  Источник: [monocypher.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-208) · [Адаптер LMX: crypto.lm2:26475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475) · [monocypher.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-211) · [Адаптер LMX: crypto.lm2:26475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_bff702dac6edc445).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:211 (monocypher: crypto_x25519_dirty_small)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-211) · [Адаптер LMX: crypto.lm2:26475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26475)

- [`crypto\crypto_x25519_inverse`](../../docs/core_catalog/bindings/crypto.lm2#L26536)

  скаляр "division" Используется для OPRF. Имейте в виду, что экспоненциальное ослепление менее безопасно, чем key exchange Диффи-Хеллмана.

  **Форма вызова [`crypto_x25519_inverse`](../../docs/core_catalog/bindings/crypto.lm2#L26536):**

  ```lm2
  crypto\monocypher\crypto_x25519_inverse(input_blind_salt input_private_key input_curve_point)
  ```

  **Реализация C:** [monocypher.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2822)

  Источник: [monocypher.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-201) · [Адаптер LMX: crypto.lm2:26526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26526) · [monocypher.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:26526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26526)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9b94762901977381).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:204 (monocypher: crypto_x25519_inverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:26526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26526)

- [`crypto\crypto_x25519_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L26510)

  key exchange (X-25519) ----------------------

  **Форма вызова [`crypto_x25519_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L26510):**

  ```lm2
  crypto\monocypher\crypto_x25519_public_key(input_public_key input_secret_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Общие секреты не совсем случайны.
  Хэшируйте их, чтобы получить фактический общий ключ.

  </details>

  **Реализация C:** [monocypher.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1589)

  Источник: [monocypher.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-187) · [Адаптер LMX: crypto.lm2:26503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26503) · [monocypher.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-192) · [Адаптер LMX: crypto.lm2:26503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26503)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_ed05323c05397ef7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Curve25519](https://ru.wikipedia.org/wiki/Curve25519) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:192 (monocypher: crypto_x25519_public_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-192) · [Адаптер LMX: crypto.lm2:26503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26503)

- [`crypto\mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L16479)

  Эта function извлекает и экспортирует общий секрет (G^Y)^X мод `P.`.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L16479):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_calc_secret(input_ctx input_output input_output_size input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  argument f_rng.

  NULL, если `f_rng` не требует parameter context.

  Примечание. Если `f_rng` не `NULL`, он используется для ослепления входа в качестве меры противодействия атакам по времени. Ослепление используется только в том случае, если наш private key `X` используется повторно и не используется иначе. Мы рекомендуем всегда передавать код, отличный от NULL.

  </details>

  **Реализация C:** [dhm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-393)

  Источник: [dhm.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-256) · [Адаптер LMX: crypto.lm2:16459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16459) · [dhm.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-282) · [Адаптер LMX: crypto.lm2:16459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e74bea513a26805d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_free`](../../docs/core_catalog/bindings/crypto.lm2#L23424)

  Эта function освобождает и очищает компоненты context DHM.

  **Форма вызова [`mbedtls_dhm_free`](../../docs/core_catalog/bindings/crypto.lm2#L23424):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите компоненты ключа DHM.

  </details>

  **Реализация C:** [dhm.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-446)

  Источник: [dhm.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-443) · [dhm.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-323) · [Адаптер LMX: crypto.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4150a3f29ff2ca5b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22712)

  Эта function возвращает размер простого модуля в bit.

  **Результат:** Размер простого модуля в bit, то есть число n такое, что 2^(n-1) <= P < 2^n.

  **Форма вызова [`mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22712):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_get_bitlen(input_ctx)
  ```

  **Реализация C:** [dhm.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-104)

  Источник: [dhm.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-287) · [Адаптер LMX: crypto.lm2:22705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22705) · [dhm.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-295) · [Адаптер LMX: crypto.lm2:22705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29eb9ccde53fa04a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L22719)

  Эта function возвращает размер простого модуля в byte.

  **Результат:** Размер простого модуля в byte, т. е. число n такое, что 2^(8*(n-1)) <= P < 2^(8*n).

  **Форма вызова [`mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L22719):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_get_len(input_ctx)
  ```

  <a id="worked-capi_2638bc299427e9e9"></a>
  **Пример на LMX · `mbedtls_dhm_get_len`**

  Сверим ответ `mbedtls_dhm_get_len` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := crypto\mbedtls\mbedtls_dhm_get_len(ctx)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dhm.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-109)

  Источник: [dhm.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-297) · [Адаптер LMX: crypto.lm2:22705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22705) · [dhm.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-305) · [Адаптер LMX: crypto.lm2:22705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2638bc299427e9e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/crypto.lm2#L13373)

  Эта function копирует parameter ключа DHM.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_DHM_BAD_INPUT_DATA, если `param` недействителен.
  error code `MBEDTLS_ERR_MPI_XXX` в случае сбоя копирования.

  **Форма вызова [`mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/crypto.lm2#L13373):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_get_value(input_ctx input_param input_dest)
  ```

  **Реализация C:** [dhm.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-114)

  Источник: [dhm.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-307) · [Адаптер LMX: crypto.lm2:13361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13361) · [dhm.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-319) · [Адаптер LMX: crypto.lm2:13361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cffe5b006fa3aff3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_init`](../../docs/core_catalog/bindings/crypto.lm2#L23430)

  Эта function инициализирует context DHM.

  **Форма вызова [`mbedtls_dhm_init`](../../docs/core_catalog/bindings/crypto.lm2#L23430):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_init(input_ctx)
  ```

  **Реализация C:** [dhm.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-99)

  Источник: [dhm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-119) · [Адаптер LMX: crypto.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23418) · [dhm.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-124) · [Адаптер LMX: crypto.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b63c0c380273ab07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L16393)

  Эта function генерирует key pair DHM и экспортирует ее открытую часть вместе с parameter DHM в format, используемом в сообщении подтверждения TLS ServerKeyExchange.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L16393):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_make_params(input_ctx input_x_size input_output input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` не требует parameter context.

  Примечание. Эта function предполагает, что parameter DHM `ctx`->P и `ctx`->G уже установлены правильно. Для этого используйте mbedtls_dhm_set_group() ниже в сочетании с mbedtls_mpi_read_binary() и mbedtls_mpi_read_string().

  Примечание. При рукопожатии TLS сервер генерирует и экспортирует ключевой материал DHM.

  </details>

  **Реализация C:** [dhm.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-224)

  Источник: [dhm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-152) · [Адаптер LMX: crypto.lm2:16370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16370) · [dhm.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-184) · [Адаптер LMX: crypto.lm2:16370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_64ff9a5aa4ed23eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L16418)

  Эта function создает key pair DHM и экспортирует необработанный public key в format с прямым порядком байтов.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L16418):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_make_public(input_ctx input_x_size input_output input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. buffer назначения всегда записывается полностью, чтобы содержать представление G^X mod P с обратным порядком byte.
  Если он больше `ctx`->len, он соответственно дополняется нулевыми byte в начале.

  </details>

  **Реализация C:** [dhm.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-309)

  Источник: [dhm.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-227) · [Адаптер LMX: crypto.lm2:16398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16398) · [dhm.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-251) · [Адаптер LMX: crypto.lm2:16398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c729e349bc4d3a09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/crypto.lm2#L16365)

  Эта function анализирует parameter DHM в format PEM или DER.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` или `MBEDTLS_ERR_PEM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/crypto.lm2#L16365):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_parse_dhm(input_dhm input_dhmin input_dhminlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разобрать parameter DHM

  </details>

  **Реализация C:** [dhm.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-470)

  Источник: [dhm.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-467) · [dhm.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-334) · [Адаптер LMX: crypto.lm2:16354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ca194a05a3571706).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/crypto.lm2#L16332)

  Эта function загружает и анализирует parameter DHM из файла.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` или `MBEDTLS_ERR_PEM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/crypto.lm2#L16332):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_parse_dhmfile(input_dhm input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузка и анализ parameter DHM

  </details>

  **Реализация C:** [dhm.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-615)

  Источник: [dhm.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-612) · [dhm.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-352) · [Адаптер LMX: crypto.lm2:16323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16323)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d8681b7abe988ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L16454)

  Эта function анализирует parameter DHM в сообщении установления связи TLS ServerKeyExchange (модуль DHM, генератор и public key).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L16454):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_read_params(input_ctx input_p input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализ parameter ServerKeyExchange

  Примечание. При рукопожатии TLS клиент настраивает свой context DHM на основе материала открытого ключа сервера DHM.

  </details>

  **Реализация C:** [dhm.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-147)

  Источник: [dhm.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-144) · [dhm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-126) · [Адаптер LMX: crypto.lm2:16439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16439)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e60ad086d4ab218).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L16350)

  Эта function импортирует необработанное общедоступное значение узла.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L16350):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_read_public(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Импортируйте общедоступное значение узла G^Y.

  Примечание. При рукопожатии TLS сервер импортирует открытый ключ DHM Клиента.

  </details>

  **Реализация C:** [dhm.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-290)

  Источник: [dhm.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-287) · [dhm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-208) · [Адаптер LMX: crypto.lm2:16337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_32fbaee02b6b64c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10207)

  Процедура проверки DMH.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10207):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [dhm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-666)

  Источник: [dhm.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-663) · [dhm.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-370) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_58e3839c231bff56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/crypto.lm2#L16434)

  Эта function устанавливает простой модуль и генератор.

  **Результат:** `0` в случае успеха.
  error code `MBEDTLS_ERR_DHM_XXX` при сбое.

  **Форма вызова [`mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/crypto.lm2#L16434):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_set_group(input_ctx input_P input_G)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите простой модуль и генератор

  Примечание. Эту function можно использовать для установки `ctx`->P, `ctx`->G при подготовке к mbedtls_dhm_make_params().

  </details>

  **Реализация C:** [dhm.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-273)

  Источник: [dhm.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=ru#line-270) · [dhm.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=ru#line-189) · [Адаптер LMX: crypto.lm2:16423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16423)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_901c14c73b41455c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L16573)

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

  **Форма вызова [`mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L16573):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_calc_secret(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это последняя function, используемая как клиентом, так и серверами TLS.

  Примечание. Если `f_rng` не NULL, он используется для реализации контрмер против атак по побочным каналам.
  Для получения дополнительной информации см. mbedtls_ecp_mul().

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-667)

  Источник: [ecdh.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-400) · [Адаптер LMX: crypto.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16552) · [ecdh.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-430) · [Адаптер LMX: crypto.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_14b251e8ddaccc1e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10734)

  Проверьте, можно ли использовать данную группу для ECDH.

  **Результат:** `1`, если группу можно использовать, `0` в противном случае.

  **Форма вызова [`mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10734):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_can_do(input_gid)
  ```

  **Реализация C:** [ecdh.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-39)

  Источник: [ecdh.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-157) · [Адаптер LMX: crypto.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10727) · [ecdh.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-164) · [Адаптер LMX: crypto.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_582cf1f3dee3d645).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/crypto.lm2#L17182)

  Эта function вычисляет общий секрет.

  **Результат:** `0` об успехе.
  Другой `MBEDTLS_ERR_ECP_XXX` или

  **Форма вызова [`mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/crypto.lm2#L17182):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_compute_shared(input_grp input_z input_Q input_d input_f_rng input_p_rng)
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

  Источник: [ecdh.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-195) · [Адаптер LMX: crypto.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17164) · [ecdh.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-226) · [Адаптер LMX: crypto.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17164)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e25ab38ec7f7425e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/crypto.lm2#L23451)

  Эта function позволяет перезапустить вычисления EC для этого context. (По умолчанию: отключено.)

  **Форма вызова [`mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/crypto.lm2#L23451):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_enable_restart(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включить перезапускаемые операции для context

  см.: `mbedtls_ecp_set_max_ops`()

  Примечание. Невозможно безопасно отключить перезапускаемые вычисления после их включения, кроме как путем освобождения context, который отменяет возможные выполняющиеся операции.

  </details>

  **Реализация C:** [ecdh.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-233)

  Источник: [ecdh.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-230) · [ecdh.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-436) · [Адаптер LMX: crypto.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cc8592c6ead0a671).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_free`](../../docs/core_catalog/bindings/crypto.lm2#L23458)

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

  **Форма вызова [`mbedtls_ecdh_free`](../../docs/core_catalog/bindings/crypto.lm2#L23458):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свободный context

  </details>

  **Реализация C:** [ecdh.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-242)

  Источник: [ecdh.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-239) · [ecdh.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-257) · [Адаптер LMX: crypto.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5f8f34bb3228620f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/crypto.lm2#L17203)

  Эта function генерирует пару ключей ECDH на эллиптической кривой.

  **Результат:** `0` об успехе.
  Другой `MBEDTLS_ERR_ECP_XXX` или

  **Форма вызова [`mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/crypto.lm2#L17203):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_gen_public(input_grp input_d input_Q input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выполняет первое из двух основных вычислений, реализованных во время key exchange ECDH. Второе основное вычисление выполняется mbedtls_ecdh_compute_shared().

  NULL  в том случае, если `f_rng` не нуждается в argument context.

  error code MBEDTLS_MPI_XXX при сбое.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-81)

  Источник: [ecdh.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-166) · [Адаптер LMX: crypto.lm2:17187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17187) · [ecdh.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-191) · [Адаптер LMX: crypto.lm2:17187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_563e67105ec47fa3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L23442)

  Верните группу ECP для предоставленного context.

  **Результат:** `mbedtls_ecp_group_id` context.

  **Форма вызова [`mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L23442):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_get_grp_id(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Для доступа к field, специфичным для группы, пользователи должны использовать `mbedtls_ecp_curve_info_from_grp_id` или `mbedtls_ecp_group_load` для извлеченного `group_id`.

  </details>

  **Реализация C:** [ecdh.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-147)

  Источник: [ecdh.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:23435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23435) · [ecdh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-155) · [Адаптер LMX: crypto.lm2:23435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23435)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_39acbbee270091b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/crypto.lm2#L16547)

  Эта function устанавливает context ECDH из ключа EC.

  **Результат:** `0` об успехе.
  Еще один error code `MBEDTLS_ERR_ECP_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/crypto.lm2#L16547):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_get_params(input_ctx input_key input_side)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он используется клиентами и серверами вместо ServerKeyExchange для статического ECDH и импортирует parameter ECDH из ключевой информации EC сертификата.

  Получить parameter из пары ключей

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-445)

  Источник: [ecdh.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-442) · [ecdh.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-324) · [Адаптер LMX: crypto.lm2:16535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9367fcc276d43c0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_init`](../../docs/core_catalog/bindings/crypto.lm2#L23464)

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

  **Форма вызова [`mbedtls_ecdh_init`](../../docs/core_catalog/bindings/crypto.lm2#L23464):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [ecdh.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-159)

  Источник: [ecdh.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-156) · [ecdh.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-231) · [Адаптер LMX: crypto.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_66f46bf339fab42f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L16588)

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

  **Форма вызова [`mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L16588):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_make_params(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вторая function, используемая сервером TLS для наборов шифров ECDHE. (Он вызывается после mbedtls_ecdh_setup().)

  NULL  в том случае, если `f_rng` не требует argument context.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-337)

  Источник: [ecdh.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-266) · [Адаптер LMX: crypto.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16552) · [ecdh.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-291) · [Адаптер LMX: crypto.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7b107838cfcb980e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L16602)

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

  **Форма вызова [`mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L16602):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_make_public(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вторая function, используемая клиентом TLS для наборов шифров ECDH(E).

  NULL в случае, если `f_rng` не нуждается в argument context.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-537)

  Источник: [ecdh.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-347) · [Адаптер LMX: crypto.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16552) · [ecdh.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-373) · [Адаптер LMX: crypto.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dc4b62ebccfc4c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L16498)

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

  **Форма вызова [`mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L16498):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_read_params(input_ctx input_buf input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочтите parameter ServerKeyExchange (RFC 4492)
  struct {ECParameters curve_params; ECPoint public; } ServerECDHParams;

  Примечание. При рукопожатии TLS клиент настраивает свой context ECDHE на основе материала открытого ключа сервера ECDHE.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-385)

  Источник: [ecdh.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-378) · [ecdh.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-296) · [Адаптер LMX: crypto.lm2:16484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fb2140df2921c02b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L16516)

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

  **Форма вызова [`mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L16516):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_read_public(input_ctx input_buf input_blen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это третья function, используемая сервером TLS для наборов шифров ECDH(E). (Он вызывается после mbedtls_ecdh_setup() и mbedtls_ecdh_make_params().)

  Разобрать и импортировать общедоступную ценность клиента

  см.: ecp.h

  </details>

  **Реализация C:** [ecdh.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-589)

  Источник: [ecdh.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-586) · [ecdh.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-378) · [Адаптер LMX: crypto.lm2:16503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e5a70c8e6e17be6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16530)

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

  **Форма вызова [`mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16530):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_setup(input_ctx input_grp_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать после mbedtls_ecdh_init(), но до mbedtls_ecdh_make_params(). Нет необходимости вызывать эту function перед mbedtls_ecdh_read_params().

  Это первая function, используемая сервером TLS для наборов шифров ECDHE.

  context настройки

  </details>

  **Реализация C:** [ecdh.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-193)

  Источник: [ecdh.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=ru#line-190) · [ecdh.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=ru#line-238) · [Адаптер LMX: crypto.lm2:16521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d99a70451a69ccac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Протокол Диффи — Хеллмана](https://ru.wikipedia.org/wiki/%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB_%D0%94%D0%B8%D1%84%D1%84%D0%B8_%E2%80%94_%D0%A5%D0%B5%D0%BB%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_raw_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L12875)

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

  **Форма вызова [`psa_raw_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L12875):**

  ```lm2
  crypto\mbedtls\psa_raw_key_agreement(input_alg input_private_key input_peer_key input_peer_key_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg не является алгоритмом согласования ключей, или private_key не совместим с `alg`, или `peer_key` недействителен для `alg` или несовместим с private_key.
  output_size . Слишком маленький алгоритм alg не поддерживается.

  предупреждение: необработанный результат алгоритма согласования ключей, такого как алгоритм Диффи-Хеллмана с конечным field или эллиптическая кривая Диффи-Хеллмана, имеет отклонения и не должен использоваться непосредственно в качестве ключевого материала. Вместо этого его следует передать в качестве входных данных для алгоритма получения ключа. Чтобы связать соглашение о ключах с key derivation, используйте psa_key_derivation_key_agreement() и другие function из интерфейса key derivation.

  </details>

  **Реализация C:** [psa_crypto.c:7899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-7899)

  Источник: [crypto.h:4108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4108) · [Адаптер LMX: crypto.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12847) · [crypto.h:4158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4158) · [Адаптер LMX: crypto.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12847)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ebc04b77f0e46f9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
