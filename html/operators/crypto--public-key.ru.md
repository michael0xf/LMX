# Асимметричное шифрование и ключи

Асимметричное шифрование и ключи — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Здесь собраны операции с открытым и закрытым ключами: подготовка ключевой пары, шифрование, расшифрование и связанные проверки. Для RSA режим padding и параметры хеша входят в выбор операции; для box отдельно задаются ключи сторон и nonce.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

<a id="purpose-public-key"></a>
## Асимметричное шифрование и ключи

### Защищённые сообщения между сторонами

Ключи сторон и nonce задают контекст сообщения; open проверяет и расшифровывает полученный результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt получает открытый ключ получателя и секретный ключ отправителя; open — открытый ключ отправителя и свой секретный ключ. Keypair записывает оба ключа; `seed` воспроизводит пару. |
| `m`, `mlen`, `c`, `clen` | `m` — plaintext, `c` — ciphertext; encrypt читает `m` и пишет `c`, open читает `c` и пишет `m`. Длины — байты. |
| `n`, `mac`, `k` | `n` — nonce выбранного box primitive; detached хранит `mac` отдельно. Beforenm записывает общий ключ `k`, afternm читает этот готовый ключ. |

Буферы key/nonce/`mac` имеют размеры своего семейства. Низкоуровневая padded-форма box/open использует нулевой префикс по ZEROBYTES/BOXZEROBYTES; easy и detached получают сообщение без этого префикса.

- [`crypto\crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L4532)

  **Форма вызова [`crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L4532):**

  ```lm2
  crypto\libsodium\crypto_box(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [crypto_box.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-101)

  Источник: [crypto_box.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-151) · [Адаптер LMX: crypto.lm2:4516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4516) · [crypto_box.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f7ea63dae2d65a18).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4651)

  **Форма вызова [`crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4651):**

  ```lm2
  crypto\libsodium\crypto_box_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_box.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-85)

  Источник: [crypto_box.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-163) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [crypto_box.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_25341e770e5b0e77).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4059)

  **Форма вызова [`crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4059):**

  ```lm2
  crypto\libsodium\crypto_box_beforenm(input_k input_pk input_sk)
  ```

  **Реализация C:** [crypto_box.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-78)

  Источник: [crypto_box.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:4048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4048) · [crypto_box.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cdf9fa6e3640be40).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7007)

  -- Интерфейс предварительных вычислений --

  **Форма вызова [`crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7007):**

  ```lm2
  crypto\libsodium\crypto_box_beforenmbytes()
  ```

  **Реализация C:** [crypto_box.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-23)

  Источник: [crypto_box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789) · [crypto_box.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-92) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96a8fd1c9797f2dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7012)

  **Форма вызова [`crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7012):**

  ```lm2
  crypto\libsodium\crypto_box_boxzerobytes()
  ```

  **Реализация C:** [crypto_box.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-41)

  Источник: [crypto_box.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-148) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_90a67baf49fb8edb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5121)

  **Форма вызова [`crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5121):**

  ```lm2
  crypto\libsodium\crypto_box_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [crypto_box_easy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-21)

  Источник: [crypto_box.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-73) · [Адаптер LMX: crypto.lm2:5089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5089) · [crypto_box_easy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_84443439cbccdad9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5178)

  **Форма вызова [`crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5178):**

  ```lm2
  crypto\libsodium\crypto_box_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_box_easy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-13)

  Источник: [crypto_box.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-111) · [Адаптер LMX: crypto.lm2:5150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5150) · [crypto_box_easy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ef569d53e6e290da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4571)

  **Форма вызова [`crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4571):**

  ```lm2
  crypto\libsodium\crypto_box_easy(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **Реализация C:** [crypto_box_easy.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-52)

  Источник: [crypto_box.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:4516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4516) · [crypto_box_easy.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_61dfce327634c93c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4684)

  **Форма вызова [`crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4684):**

  ```lm2
  crypto\libsodium\crypto_box_easy_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_box_easy.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-40)

  Источник: [crypto_box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [crypto_box_easy.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fb36dd3c87632f7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8658)

  **Форма вызова [`crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8658):**

  ```lm2
  crypto\libsodium\crypto_box_keypair(input_pk input_sk)
  ```

  **Реализация C:** [crypto_box.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-72)

  Источник: [crypto_box.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-57) · [Адаптер LMX: crypto.lm2:8634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8634) · [crypto_box.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8880c0e4885b1f72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7103)

  **Форма вызова [`crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7103):**

  ```lm2
  crypto\libsodium\crypto_box_macbytes()
  ```

  **Реализация C:** [crypto_box.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-47)

  Источник: [crypto_box.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5677616029ea101c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7108)

  **Форма вызова [`crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7108):**

  ```lm2
  crypto\libsodium\crypto_box_messagebytes_max()
  ```

  **Реализация C:** [crypto_box.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-53)

  Источник: [crypto_box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-45) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_040b59364b040e34).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7113)

  **Форма вызова [`crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7113):**

  ```lm2
  crypto\libsodium\crypto_box_noncebytes()
  ```

  **Реализация C:** [crypto_box.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-29)

  Источник: [crypto_box.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-37) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_680d0db8ab601f4e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L4619)

  **Форма вызова [`crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L4619):**

  ```lm2
  crypto\libsodium\crypto_box_open(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [crypto_box.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-109)

  Источник: [crypto_box.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-157) · [Адаптер LMX: crypto.lm2:4575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4575) · [crypto_box.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ede653abf675cd3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4854)

  **Форма вызова [`crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4854):**

  ```lm2
  crypto\libsodium\crypto_box_open_afternm(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_box.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-93)

  Источник: [crypto_box.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-168) · [Адаптер LMX: crypto.lm2:4816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4816) · [crypto_box.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-93)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e599498ea4abe2aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4356)

  **Форма вызова [`crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4356):**

  ```lm2
  crypto\libsodium\crypto_box_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [crypto_box_easy.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-74)

  Источник: [crypto_box.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:4325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4325) · [crypto_box_easy.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_23c0782bfa09636a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4296)

  **Форма вызова [`crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4296):**

  ```lm2
  crypto\libsodium\crypto_box_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_box_easy.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-64)

  Источник: [crypto_box.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-117) · [Адаптер LMX: crypto.lm2:4269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4269) · [crypto_box_easy.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d89f88b5f169fb6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4632)

  **Форма вызова [`crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4632):**

  ```lm2
  crypto\libsodium\crypto_box_open_easy(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **Реализация C:** [crypto_box_easy.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-105)

  Источник: [crypto_box.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:4575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4575) · [crypto_box_easy.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1a2749c1c87cd27d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4865)

  **Форма вызова [`crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4865):**

  ```lm2
  crypto\libsodium\crypto_box_open_easy_afternm(input_m input_c input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_box_easy.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-92)

  Источник: [crypto_box.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-105) · [Адаптер LMX: crypto.lm2:4816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4816) · [crypto_box_easy.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e72706bb6d951477).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6668)

  **Форма вызова [`crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6668):**

  ```lm2
  crypto\libsodium\crypto_box_primitive()
  ```

  **Реализация C:** [crypto_box.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-59)

  Источник: [crypto_box.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63329f1af3265a81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7118)

  **Форма вызова [`crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7118):**

  ```lm2
  crypto\libsodium\crypto_box_publickeybytes()
  ```

  **Реализация C:** [crypto_box.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-11)

  Источник: [crypto_box.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96d992bdc4473110).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4422)

  **Форма вызова [`crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4422):**

  ```lm2
  crypto\libsodium\crypto_box_seal(input_c input_m input_mlen input_pk)
  ```

  **Реализация C:** [crypto_box_seal.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=ru#line-25)

  Источник: [crypto_box.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:4403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4403)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4f90dc5fe63b38a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4934)

  **Форма вызова [`crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4934):**

  ```lm2
  crypto\libsodium\crypto_box_seal_open(input_m input_c input_clen input_pk input_sk)
  ```

  **Реализация C:** [crypto_box_seal.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=ru#line-49)

  Источник: [crypto_box.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-135) · [Адаптер LMX: crypto.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e770a2403075e51c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7124)

  -- Эфемерный интерфейс SK --

  **Форма вызова [`crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7124):**

  ```lm2
  crypto\libsodium\crypto_box_sealbytes()
  ```

  <a id="worked-capi_39d9f51ab3f8ce99"></a>
  **Пример на LMX · `crypto_box_sealbytes`**

  Сравним результат `crypto_box_sealbytes` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_box_sealbytes()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [crypto_box_seal.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=ru#line-67)

  Источник: [crypto_box.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-123) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789) · [crypto_box.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-127) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_39d9f51ab3f8ce99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7129)

  **Форма вызова [`crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7129):**

  ```lm2
  crypto\libsodium\crypto_box_secretkeybytes()
  ```

  **Реализация C:** [crypto_box.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-17)

  Источник: [crypto_box.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d73c82280fd71d0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5063)

  **Форма вызова [`crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5063):**

  ```lm2
  crypto\libsodium\crypto_box_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [crypto_box.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-65)

  Источник: [crypto_box.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:5032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5032) · [crypto_box.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d9e73ef4971ef6e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7134)

  **Форма вызова [`crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7134):**

  ```lm2
  crypto\libsodium\crypto_box_seedbytes()
  ```

  **Реализация C:** [crypto_box.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-5)

  Источник: [crypto_box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_604567f425eeb66d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7140)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7140):**

  ```lm2
  crypto\libsodium\crypto_box_zerobytes()
  ```

  **Реализация C:** [crypto_box.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-35)

  Источник: [crypto_box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-140) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789) · [crypto_box.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_91a7712d6e64cd44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Контексты открытых ключей

Контекст объединяет ключ, его формат и поддерживаемые операции шифрования и проверки.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `pk`, `pub`, `prv`, `info`, `type`, `pk_type`, `key_id`, `attributes` | `pk` context выбирает тип и ключ; `pub`/`prv` — контексты пары, PSA ID ключа связывает `pk` с ключом PSA. `attributes` определяют создаваемый или импортируемый ключ. |
| `key`, `keylen`, `pwd`, `pwdlen`, `path`, `password` | Parse получает содержимое ключа с длиной либо файл `path`; пароль передаётся отдельно для зашифрованного ключа. PEM `keylen` включает завершающий NUL. |
| `input`, `ilen`, `output`, `olen`, `osize`, `buf`, `size` | Encrypt/decrypt читает `input` и записывает `output` с ёмкостью `osize`; `olen` принимает записанную длину. Writer получает собственный буфер и его размер. |
| `md_alg`, `hash`, `hash_len`, `sig`, `sig_len`, `options`, `rs_ctx` | Verify получает `hash` и signature; `md_alg`/`options` определяют схему проверки, restart context сохраняет промежуточное вычисление. |
| `f_rng`, `p_rng`, `usage`, `alg` | RNG получает своё состояние; `usage`/`alg` задают разрешённую операцию при создании PSA-backed `pk`. |
| `p`, `end`, `start`, `items`, `pkcs7`, `buflen` | ASN.1-разбор продвигает `*p` к `end`; запись открытого ключа идёт назад от `*p` до границы `start`. `items` получает диагностические поля ключа. `pkcs7` — объект SignedData, `buflen` — длина его DER-входа. |
| `input_length`, `output_size`, `output_length`, `salt`, `salt_length` | PSA получает вход длиной `input_length`, выход ёмкостью `output_size` и записывает размер в `output_length`, всё в байтах. Для RSA-OAEP `salt` — необязательная метка длиной `salt_length`; PKCS#1 v1.5 её не использует. |

- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L14275)

  Сообщите, может ли context выполнять операцию, заданную type

  **Результат:** 1, если context может выполнять операции с данным type.
  0, если context не может выполнять операции с данным type. Это всегда относится к context, который был инициализирован, но не настроен, или был очищен с помощью mbedtls_pk_free().

  **Форма вызова [`mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L14275):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do(input_ctx input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скажите, может ли PK выполнять операции данного type.

  </details>

  **Реализация C:** [pk.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-252)

  Источник: [pk.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-249) · [pk.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-447) · [Адаптер LMX: crypto.lm2:14264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2b95ea5e89daa5c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14296)

  Сообщите, может ли context выполнить операцию, заданную алгоритмом PSA.

  **Результат:** 1, если context может выполнять операции с данным type.
  0, если context не может выполнять операции с данным type, для неразрешенных алгоритмов и flag использования или для context, который был инициализирован, но не настроен или был очищен с помощью mbedtls_pk_free().

  **Форма вызова [`mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14296):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do_ext(input_ctx input_alg input_usage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скажите, может ли PK выполнять операции данного алгоритма PSA.

  предупреждение: поскольку набор разрешенных алгоритмов и flag использования может быть расширен в будущем, return value `0` не должно учитываться для неразрешенных алгоритмов и flag использования.

  </details>

  **Реализация C:** [pk.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-268)

  Источник: [pk.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-265) · [pk.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-462) · [Адаптер LMX: crypto.lm2:14280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d49b80fdecf3b50f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L14342)

  Проверьте, совпадает ли пара открытого и закрытого ключей.

  **Результат:** `0` в случае успеха (ключи проверены и совпадают).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE, если ключи не удалось проверить - в этом случае они могут совпадать, а могут и не совпадать.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA, если context недействителен.
  Другое ненулевое значение, если ключи не совпадают.

  **Форма вызова [`mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L14342):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_check_pair(input_pub input_prv input_f_rng input_p_rng)
  ```

  **Реализация C:** [pk.c:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1513)

  Источник: [pk.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-985) · [Адаптер LMX: crypto.lm2:14328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14328) · [pk.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-999) · [Адаптер LMX: crypto.lm2:14328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8107234d0d1b37ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12950)

  Создайте context PK, начиная с ключа, хранящегося в PSA. Этот ключ: - должен быть экспортируемым и - должен быть key pair RSA или EC или public key (FFDH не поддерживается в PK).

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA в случае, если предоставленные входные parameter неверны.

  **Форма вызова [`mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12950):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_from_psa(input_key_id input_pk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результирующий object PK будет прозрачного type:
  - #MBEDTLS_PK_RSA для ключей RSA или
  - #MBEDTLS_PK_ECKEY для ключей EC.

  Как только эта function вернет результат, object PK будет полностью независим от исходного ключа PSA, из которого он был сгенерирован.
  Вызов mbedtls_pk_sign(), mbedtls_pk_verify(),
  mbedtls_pk_encrypt(), mbedtls_pk_decrypt()  в результирующем context PK выполнит соответствующий алгоритм для этого type context PK.
  * Для ECDSA выбор детерминированного или рандомизированного варианта будет основан на настройке времени компиляции #MBEDTLS_ECDSA_DETERMINISTIC.
  * Для ключа RSA выходной context PK позволит как шифровать/дешифровать, так и подписывать/проверять независимо от политики исходного ключа.
  Политика исходного ключа определяет заполнение выходного ключа.
  режим: PCKS1 v2.1 устанавливается, если политика ключей PSA равна OAEP или PSS, в противном случае устанавливается PKCS1 v1.5.

  </details>

  **Реализация C:** [pk.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1076)

  Источник: [pk.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-654) · [Адаптер LMX: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12940) · [pk.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-688) · [Адаптер LMX: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12940)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93031c841a29fd03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12958)

  Создайте context PK для public key ключа PSA.

  **Результат:** 0 об успехе.
  MBEDTLS_ERR_PK_BAD_INPUT_DATA в случае, если предоставленные входные parameter неверны.

  **Форма вызова [`mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12958):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_public_from_psa(input_key_id input_pk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть ключом RSA или ECC. Это может быть либо public key, либо key pair, при этом копируется только public key.
  Результирующий object PK будет прозрачного type:
  - #MBEDTLS_PK_RSA для ключей RSA или
  - #MBEDTLS_PK_ECKEY для ключей EC.

  Как только эта function вернет результат, object PK будет полностью независим от исходного ключа PSA, из которого он был сгенерирован.
  Вызов mbedtls_pk_verify() или mbedtls_pk_encrypt() в результирующем context PK выполнит соответствующий алгоритм для этого type context PK.

  Для ключа RSA выходной context PK позволит как шифровать, так и проверять независимо от политики исходного ключа.
  Политика исходного ключа определяет заполнение выходного ключа.
  режим: PCKS1 v2.1 устанавливается, если политика ключей PSA равна OAEP или PSS, в противном случае устанавливается PKCS1 v1.5.

  </details>

  **Реализация C:** [pk.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1082)

  Источник: [pk.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-690) · [Адаптер LMX: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12940) · [pk.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-721) · [Адаптер LMX: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12940)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d04346454d8f90b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L14378)

  Экспорт отладочной информации

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_PK_BAD_INPUT_DATA

  **Форма вызова [`mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L14378):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_debug(input_ctx input_items)
  ```

  **Реализация C:** [pk.c:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1564)

  Источник: [pk.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1004) · [Адаптер LMX: crypto.lm2:14369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14369) · [pk.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1012) · [Адаптер LMX: crypto.lm2:14369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec512e73bd701ac8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19033)

  Расшифруйте сообщение (включая заполнение, если необходимо).

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19033):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_decrypt(input_ctx input_input input_ilen input_output input_olen input_osize input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: при использовании PKCS#1 v1.5 (см. примечание ниже) это опасная по своей сути function (CWE-242) , return value чувствительно, см. mbedtls_rsa_rsaes_pkcs1_v15_decrypt().

  Примечание. Для ключей type #MBEDTLS_PK_RSA используется алгоритм шифрования PKCS#1 v1.5 или OAEP, в зависимости от режима заполнения в базовом context RSA. Для object pk, созданного путем анализа, по умолчанию это PKCS#1 v1.5.

  </details>

  **Реализация C:** [pk.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1473)

  Источник: [pk.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-930) · [Адаптер LMX: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19012) · [pk.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-954) · [Адаптер LMX: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d8ffe3657dabed3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L10198)

  Быстрый доступ к context EC внутри context PK.

  **Результат:** Внутренний context EC, содержащийся в context PK или NULL.

  **Форма вызова [`mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L10198):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_ec(input_pk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: Эту function можно использовать только в том случае, если type context, возвращаемого mbedtls_pk_get_type(), равен #MBEDTLS_PK_ECKEY,
  #MBEDTLS_PK_ECKEY_DH или #MBEDTLS_PK_ECDSA.
  Обеспечение этого является обязанностью вызывающего абонента.
  Альтернативно вы можете проверить, возвращает ли эта function NULL.

  </details>

  **Реализация в заголовке:** [pk.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1067) · [Адаптер LMX: crypto.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10190)

  Источник: [pk.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1056) · [Адаптер LMX: crypto.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10190) · [pk.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1067) · [Адаптер LMX: crypto.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d08ecb10caa4cdd2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19047)

  Зашифровать сообщение (включая заполнение, если необходимо).

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19047):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_encrypt(input_ctx input_input input_ilen input_output input_olen input_osize input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Для ключей type #MBEDTLS_PK_RSA алгоритм подписи — PKCS#1 v1.5 или OAEP, в зависимости от режима заполнения в базовом context RSA. Для object pk, созданного путем анализа, по умолчанию это PKCS#1 v1.5.

  примечание: `f_rng` используется для генерации заполнения.

  </details>

  **Реализация C:** [pk.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1493)

  Источник: [pk.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-959) · [Адаптер LMX: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19012) · [pk.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-980) · [Адаптер LMX: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d9cf6c8f299b4cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L24120)

  Освободите компоненты #mbedtls_pk_context.

  **Форма вызова [`mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L24120):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Бесплатные (компоненты) mbedtls_pk_context

  Примечание. Для context, настроенных с помощью mbedtls_pk_setup_opaque(), это не освобождает базовый ключ PSA, и вам все равно придется вызывать psa_destroy_key() независимо, если вы хотите уничтожить этот ключ.

  </details>

  **Реализация C:** [pk.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-84)

  Источник: [pk.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-81) · [pk.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-315) · [Адаптер LMX: crypto.lm2:24114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a5ab55270d7d5500).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23228)

  Получить размер в bit базового ключа

  **Результат:** Размер ключа в bit или 0 в случае ошибки.

  **Форма вызова [`mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23228):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_bitlen(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить размер ключа в bit

  </details>

  **Реализация C:** [pk.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1550)

  Источник: [pk.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1547) · [pk.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-426) · [Адаптер LMX: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f35c66358fa8b2fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23235)

  Получить длину в byte базового ключа

  **Результат:** Длина ключа в byte или 0 в случае ошибки.

  **Форма вызова [`mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23235):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_len(input_ctx)
  ```

  <a id="worked-capi_0c98c202987af0aa"></a>
  **Пример на LMX · `mbedtls_pk_get_len`**

  Сверим ответ `mbedtls_pk_get_len` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := crypto\mbedtls\mbedtls_pk_get_len(ctx)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pk.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-442) · [Адаптер LMX: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23221)

  Источник: [pk.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-435) · [Адаптер LMX: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23221) · [pk.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-442) · [Адаптер LMX: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c98c202987af0aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L23206)

  Доступ к имени type

  **Результат:** Введите имя в случае успеха или "invalid PK".

  **Форма вызова [`mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L23206):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_name(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Доступ к имени type PK.

  </details>

  **Реализация C:** [pk.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1581)

  Источник: [pk.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1578) · [pk.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1014) · [Адаптер LMX: crypto.lm2:23199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_31bfe5f6d6318b19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L14323)

  Определите допустимые атрибуты PSA, которые можно использовать для импорта ключа в PSA.

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH, если `pk` не содержит ключ type, указанного в `attributes.`. Другой error code при других сбоях.

  **Форма вызова [`mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L14323):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_psa_attributes(input_pk input_usage input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибуты, определенные этой function, подходят для вызова mbedtls_pk_import_into_psa() для создания ключа PSA с тем же материалом ключа.

  Типичный поток операций с использованием этой function:

  ```
  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  int ret = mbedtls_pk_get_psa_attributes(pk, &attributes);
  if (ret != 0) ...; // error handling omitted
  // Tweak attributes if desired
  psa_key_id_t key_id = 0;
  ret = mbedtls_pk_import_into_psa(pk, &attributes, &key_id);
  if (ret != 0) ...; // error handling omitted
  ```

  атрибуты будут содержать type public key.
  - #PSA_KEY_USAGE_SIGN_HASH: `pk`  должен содержать key pair. Выходные данные `attributes` будут содержать type key pair, и политика использования позволит
  #PSA_KEY_USAGE_VERIFY_HASH, а также
  #PSA_KEY_USAGE_SIGN_HASH.
  - #PSA_KEY_USAGE_SIGN_MESSAGE: `pk`  должен содержать key pair. Выходные данные `attributes` будут содержать type key pair, а политика использования позволит
  #PSA_KEY_USAGE_VERIFY_MESSAGE а также
  #PSA_KEY_USAGE_SIGN_MESSAGE.
  - #PSA_KEY_USAGE_VERIFY_HASH: выходные атрибуты будут содержать type public key.
  - #PSA_KEY_USAGE_VERIFY_MESSAGE: выходные атрибуты будут содержать type public key.
  использование. Если context PK содержит public key, type ключа является type public key.
  - Политика ключа определяется type ключа и parameter `usage`. Использование всегда разрешает использование, экспорт и копирование ключа и, возможно, другие разрешения, как описано для parameter использования.
  Разрешенная политика алгоритма определяется следующим образом на основе type #mbedtls_pk_type_t `pk`, выбранного `usage` и других факторов:
  - #MBEDTLS_PK_RSA, чьи базовые
  #mbedtls_rsa_context имеет режим заполнения.
  #MBEDTLS_RSA_PKCS_V15:
  #PSA_ALG_RSA_PKCS1V15_SIGN(#PSA_ALG_ANY_HASH), если `usage` равен SIGN/VERIFY, and
  #PSA_ALG_RSA_PKCS1V15_CRYPT, если `usage` — это ENCRYPT/DECRYPT.
  - #MBEDTLS_PK_RSA, базовый актив которого
  #mbedtls_rsa_context имеет режим заполнения.
  #MBEDTLS_RSA_PKCS_V21 и type дайджеста, соответствующий алгоритму PSA `hash`:
  #PSA_ALG_RSA_PSS_ANY_SALT(#PSA_ALG_ANY_HASH), если `usage` равен SIGN/VERIFY, and
  #PSA_ALG_RSA_OAEP(`hash`)
  если `usage` — ENCRYPT/DECRYPT.
  - #MBEDTLS_PK_RSA_ALT: не поддерживается.
  - #MBEDTLS_PK_ECDSA или #MBEDTLS_PK_ECKEY, если `usage` равен SIGN/VERIFY:
  #PSA_ALG_DETERMINISTIC_ECDSA(#PSA_ALG_ANY_HASH), если #MBEDTLS_ECDSA_DETERMINISTIC включен, в противном случае #PSA_ALG_ECDSA(#PSA_ALG_ANY_HASH).
  - #MBEDTLS_PK_ECKEY_DH или #MBEDTLS_PK_ECKEY, если `usage` равен DERIVE:
  #PSA_ALG_ECDH.
  - #MBEDTLS_PK_OPAQUE: тот же, что и основной алгоритм, установленный для базового ключа PSA, за исключением того, что flag подписи/расшифровки удаляются, если для type установлен type public key.
  Базовый ключ должен разрешать `usage.`. Обратите внимание, что алгоритм регистрации, установленный с помощью psa_set_key_enrollment_algorithm(), не копируется.

  Примечание. Эта function не поддерживает context RSA-alt (настраивается с помощью mbedtls_pk_setup_rsa_alt()).

  </details>

  **Реализация C:** [pk.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-425)

  Источник: [pk.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-494) · [Адаптер LMX: crypto.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14301) · [pk.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-603) · [Адаптер LMX: crypto.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a50e63960ac5933d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23217)

  Получить type ключа

  **Результат:** Напечатайте об успехе.
  #MBEDTLS_PK_NONE для context, который не настроен.

  **Форма вызова [`mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23217):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_type(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Доступ к type PK

  </details>

  **Реализация C:** [pk.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1593)

  Источник: [pk.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1590) · [pk.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1023) · [Адаптер LMX: crypto.lm2:23210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6fa96dfead3d1562).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14364)

  Импортируйте ключ в хранилище ключей PSA.

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH, если `pk` не содержит ключ type, указанного в `attributes.`. Другой error code при других сбоях.

  **Форма вызова [`mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14364):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_import_into_psa(input_pk input_attributes input_key_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function эквивалентна вызову psa_import_key() с использованием ключа из `pk.`.

  Типичный способ использования этой function:
  -# Вызовите mbedtls_pk_get_psa_attributes(), чтобы получить атрибуты для данного ключа.
  -# При желании измените атрибуты, например:
  - Чтобы создать постоянный ключ, вызовите psa_set_key_identifier() и, при необходимости, psa_set_key_lifetime().
  - Чтобы импортировать только открытую часть key pair:

  psa_set_key_type(&атрибуты, PSA_KEY_TYPE_PUBLIC_KEY_OF_KEY_PAIR(
  psa_get_key_type(&атрибуты)));
  - При желании ограничьте использование ключа.
  -# Вызов mbedtls_pk_import_into_psa().

  Примечание. Эта function не поддерживает context RSA-alt (настраивается с помощью mbedtls_pk_setup_rsa_alt()).

  </details>

  **Реализация C:** [pk.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-895)

  Источник: [pk.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-607) · [Адаптер LMX: crypto.lm2:14347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14347) · [pk.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-650) · [Адаптер LMX: crypto.lm2:14347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_da3f0c10419d964a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L11387)

  Возвращаемая информация, связанная с данным type PK.

  **Результат:** Информация PK, связанная с type, или NULL, если она не найдена.

  **Форма вызова [`mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L11387):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_info_from_type(input_pk_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить structure pk_info из type

  </details>

  **Реализация C:** [pk.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-135)

  Источник: [pk.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-132) · [pk.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-298) · [Адаптер LMX: crypto.lm2:11380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11380)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bf6c4de3bd09274a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L24126)

  Инициализируйте #mbedtls_pk_context (как NONE).

  **Форма вызова [`mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L24126):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализируйте mbedtls_pk_context

  </details>

  **Реализация C:** [pk.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-66)

  Источник: [pk.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-63) · [pk.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-307) · [Адаптер LMX: crypto.lm2:24114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8546f429adf56f98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L19007)

  Разобрать private key в format PEM или DER.

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L19007):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_key(input_ctx input_key input_keylen input_pwd input_pwdlen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  Примечание. При вводе ctx должен быть пустым, либо заново инициализированным с помощью mbedtls_pk_init(), либо сброшенным с помощью mbedtls_pk_free(). Если вам нужен определенный type ключа, проверьте результат с помощью mbedtls_pk_can_do().

  Примечание. Ключ также проверяется на правильность.

  </details>

  **Реализация C:** [pkparse.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-973)

  Источник: [pk.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1082) · [Адаптер LMX: crypto.lm2:18984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18984) · [pk.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1116) · [Адаптер LMX: crypto.lm2:18984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18984)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7a609588ee961337).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18945)

  Загрузить и проанализировать private key

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18945):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_keyfile(input_ctx input_path input_password input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  Примечание. При вводе ctx должен быть пустым, либо заново инициализированным с помощью mbedtls_pk_init(), либо сброшенным с помощью mbedtls_pk_free(). Если вам нужен определенный type ключа, проверьте результат с помощью mbedtls_pk_can_do().

  Примечание. Ключ также проверяется на правильность.

  </details>

  **Реализация C:** [pkparse.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-1347)

  Источник: [pk.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1155) · [Адаптер LMX: crypto.lm2:18929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18929) · [pk.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1181) · [Адаптер LMX: crypto.lm2:18929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18929)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_254dfd4c6ae848c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L18979)

  Разобрать public key в format PEM или DER.

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L18979):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_key(input_ctx input_key input_keylen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разобрать public key

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  Примечание. При вводе ctx должен быть пустым, либо заново инициализированным с помощью mbedtls_pk_init(), либо сброшенным с помощью mbedtls_pk_free(). Если вам нужен определенный type ключа, проверьте результат с помощью mbedtls_pk_can_do().

  примечание: ограничения по сжатым точкам см. в #MBEDTLS_ECP_PF_COMPRESSED.

  Примечание. Ключ также проверяется на правильность.

  </details>

  **Реализация C:** [pkparse.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-1180)

  Источник: [pkparse.c:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-1177) · [pk.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1122) · [Адаптер LMX: crypto.lm2:18966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a641d8fd4ac8cb84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18924)

  Загрузить и проанализировать public key

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18924):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_keyfile(input_ctx input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При вводе ctx должен быть пустым, либо заново инициализированным с помощью mbedtls_pk_init(), либо сброшенным с помощью mbedtls_pk_free(). Если вам нужен определенный type ключа, проверьте результат с помощью mbedtls_pk_can_do().

  Примечание. Ключ также проверяется на правильность.

  </details>

  **Реализация C:** [pkparse.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-1374)

  Источник: [pk.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1186) · [Адаптер LMX: crypto.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18915) · [pk.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1202) · [Адаптер LMX: crypto.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18915)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_32125b301ff6ecb8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21801)

  Разбор structure SubjectPublicKeyInfo DER

  **Результат:** 0 в случае успеха или конкретный error code PK.

  **Форма вызова [`mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21801):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_subpubkey(input_p input_end input_pk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SubjectPublicKeyInfo  ::=  SEQUENCE  {
  algorithm            AlgorithmIdentifier,
  subjectPublicKey     BIT STRING }

  </details>

  **Реализация C:** [pkparse.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-517)

  Источник: [pkparse.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-512) · [pk.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1270) · [Адаптер LMX: crypto.lm2:21790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_308de695d08b630d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24137)

  Освободите компоненты context перезапуска.

  **Форма вызова [`mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24137):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_free(input_ctx)
  ```

  **Реализация C:** [pk.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-118)

  Источник: [pk.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-337) · [Адаптер LMX: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24131) · [pk.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-343) · [Адаптер LMX: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_25cdef416491fad8).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24143)

  Инициализировать context перезапуска

  **Форма вызова [`mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24143):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_init(input_ctx)
  ```

  **Реализация C:** [pk.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-109)

  Источник: [pk.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-329) · [Адаптер LMX: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24131) · [pk.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-335) · [Адаптер LMX: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c58c82c36ba84d1c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19195)

  Инициализируйте context PK с предоставленной информацией и выделяйте подконтекст PK для конкретного type.

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_PK_BAD_INPUT_DATA в случае неверного ввода, MBEDTLS_ERR_PK_ALLOC_FAILED в случае неудачного выделения.

  **Форма вызова [`mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19195):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup(input_ctx input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этого mbedtls_pk_setup_rsa_alt().

  Инициализировать context

  Примечание. Для context, содержащих клавишу RSA-alt, используйте

  </details>

  **Реализация C:** [pk.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-161)

  Источник: [pk.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-158) · [pk.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-346) · [Адаптер LMX: crypto.lm2:19185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d64be4ff96709c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L18961)

  Инициализируйте context PK, чтобы обернуть ключ PSA.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA при неверном вводе (context уже использован, неверный идентификатор ключа).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE, если ключ не является key pair ECC или RSA.
  #MBEDTLS_ERR_PK_ALLOC_FAILED при ошибке выделения.

  **Форма вызова [`mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L18961):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_opaque(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function создает context PK, который оборачивает ключ PSA. Завернутый ключ PSA должен представлять собой key pair EC или RSA (DH не поддерживается в модуле PK).

  Под капотом function PSA будут использоваться для выполнения необходимых операций, и в зависимости от type ключа используемые алгоритмы будут следующими:
  * EC:
  * проверить, verify_ext, подписать, sign_ext: ECDSA.
  * RSA:
  * sign, расшифровать: использовать основной алгоритм в завернутом ключе PSA;
  * sign_ext: RSA PSS , если pk_type — #MBEDTLS_PK_RSASSA_PSS, в противном случае он возвращается к случаю Sign();
  * проверка, verify_ext, шифрование: не поддерживается.

  Чтобы вышеуказанные операции завершились успешно, политика упакованного ключа PSA должна разрешать указанный алгоритм.

  Непрозрачные context PK, обертывающие ключи EC, также поддерживают `mbedtls_pk_check_pair`(), а context RSA — нет.

  Инициализируйте context упаковки PSA.

  предупреждение: Обернутый ключ PSA должен оставаться действительным до тех пор, пока используется context обертки PK, то есть, по крайней мере, между точкой вызова этой function и точкой mbedtls_pk_free(), вызываемой в этом context.

  </details>

  **Реализация C:** [pk.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-181)

  Источник: [pk.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-178) · [pk.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-364) · [Адаптер LMX: crypto.lm2:18950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18950)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_32b3db19a789645c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19097)

  Проверьте подпись (включая дополнение, если необходимо).

  **Результат:** 0 в случае успеха (подпись действительна),
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH, если в `sig` есть действительная подпись, но ее длина меньше `sig_len`, или указан конкретный error code.

  **Форма вызова [`mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19097):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  хэш — это structure DigestInfo, используемая шагами RFC 8017
  §9.2 3–6. Если `md_alg` — допустимый алгоритм хеширования, то `hash` — это сам дайджест, и эта function вычисляет кодировку DigestInfo внутри себя.

  Проверка подписи

  Примечание. Для ключей type #MBEDTLS_PK_RSA алгоритмом подписи является либо PKCS#1 v1.5, либо PSS (принимается любая длина соли), в зависимости от режима заполнения в базовом context RSA.
  Для object pk, созданного путем анализа, по умолчанию это PKCS#1 v1.5. Используйте mbedtls_pk_verify_ext(), чтобы явно выбрать другой алгоритм.

  </details>

  **Реализация C:** [pk.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1187)

  Источник: [pk.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1184) · [pk.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-724) · [Адаптер LMX: crypto.lm2:19077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19077)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d6a590d7bdebf3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12397)

  Проверьте подпись с опциями. (Включает проверку заполнения в зависимости от type.)

  **Результат:** 0 в случае успеха (подпись действительна),
  #MBEDTLS_ERR_PK_TYPE_MISMATCH, если context PK нельзя использовать для этого type подписей,
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH, если в `sig` есть действительная подпись, но ее длина меньше `sig_len`, или указан конкретный error code.

  **Форма вызова [`mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12397):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_ext(input_type input_options input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверка подписи с опциями

  Примечание. Если hash_len равен 0, то вместо этого используется длина, связанная с md_alg, или возвращается ошибка, если она недействительна.

  примечание: md_alg может быть MBEDTLS_MD_NONE, только если hash_len != 0

  Примечание. Если type MBEDTLS_PK_RSASSA_PSS, параметры должны указывать на structure mbedtls_pk_rsassa_pss_options, в противном случае это должна быть NULL. Обратите внимание, что если
  #MBEDTLS_USE_PSA_CRYPTO определен, длина соли не проверяется, поскольку используется PSA_ALG_RSA_PSS_ANY_SALT.

  </details>

  **Реализация C:** [pk.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1198)

  Источник: [pk.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1195) · [pk.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-784) · [Адаптер LMX: crypto.lm2:12374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_68472de8d1629442).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L19072)

  Перезапускаемая версия `mbedtls_pk_verify`()

  **Результат:** См. `mbedtls_pk_verify`() или
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().

  **Форма вызова [`mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L19072):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_restartable(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ecp_set_max_ops() для уменьшения блокировки операций ECC. Для RSA то же, что и `mbedtls_pk_verify`().

  Проверка подписи (перезапускаемый)

  примечание: выполняет ту же работу, что и `mbedtls_pk_verify`(), но может вернуться раньше и перезапуститься в соответствии с ограничением, установленным с помощью

  </details>

  **Реализация C:** [pk.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1137)

  Источник: [pk.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1134) · [pk.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-758) · [Адаптер LMX: crypto.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_baf4c1f361578b5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L14395)

  Запишите private key в structure PKCS#1 или SEC1 DER .

  **Результат:** длина записываемых данных в случае успеха или конкретный error code

  **Форма вызова [`mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L14395):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_der(input_ctx input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запишите private key в structure PKCS#1 или SEC1 DER .

  Примечание: данные записываются в конец buffer! Используйте return value, чтобы определить, где вам следует начать использовать buffer.

  </details>

  **Реализация C:** [pkwrite.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-514)

  Источник: [pk.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1207) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383) · [pk.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1220) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9aea9817f8491cf2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14404)

  Запишите private key в string PKCS#1 или SEC1 PEM .

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14404):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_pem(input_ctx input_buf input_size)
  ```

  **Реализация C:** [pkwrite.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-581)

  Источник: [pk.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1250) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383) · [pk.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1260) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7ffb36a8de4eba15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21941)

  Запишите данные subjectPublicKey в ASN.1 .

  **Результат:** написанная длина или отрицательный error code

  **Форма вызова [`mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21941):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey(input_p input_start input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запишите данные subjectPublicKey в ASN.1 .

  Примечание: function работает в buffer данных в обратном направлении.

  **************************************************************************** Публичные function для записи частных/публичных ключей DER.
  *************************************************************************

  </details>

  **Реализация C:** [pkwrite.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-421)

  Источник: [pkwrite.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-418) · [pk.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1285) · [Адаптер LMX: crypto.lm2:21930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21930)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_525201d459a7171a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L14414)

  Запишите public key в structure SubjectPublicKeyInfo DER.

  **Результат:** длина записываемых данных в случае успеха или конкретный error code

  **Форма вызова [`mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L14414):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_der(input_ctx input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запишите public key в structure SubjectPublicKeyInfo DER.

  Примечание: данные записываются в конец buffer! Используйте return value, чтобы определить, где вам следует начать использовать buffer.

  </details>

  **Реализация C:** [pkwrite.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-447)

  Источник: [pk.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1222) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383) · [pk.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1235) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9579e4bee48d51ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14423)

  Запишите public key в string PEM.

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14423):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_pem(input_ctx input_buf input_size)
  ```

  **Реализация C:** [pkwrite.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-554)

  Источник: [pk.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1238) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383) · [pk.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1248) · [Адаптер LMX: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e6a89cc11152952a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L24154)

  Освободите все данные PKCS #7 и обнулите memory. Сам `pkcs7` не освобождается. Это должен сделать вызывающий абонент.

  **Форма вызова [`mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L24154):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_free(input_pkcs7)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободить все данные pkcs7

  </details>

  **Реализация C:** [pkcs7.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-761)

  Источник: [pkcs7.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-758) · [pkcs7.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:24148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9489ce524b072228).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L24160)

  Инициализируйте structure mbedtls_pkcs7.

  **Форма вызова [`mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L24160):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_init(input_pkcs7)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализирует structure mbedtls_pkcs7.

  </details>

  **Реализация C:** [pkcs7.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-35)

  Источник: [pkcs7.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-32) · [pkcs7.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-150) · [Адаптер LMX: crypto.lm2:24148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7748819bca37d704).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L19212)

  Разберите отдельную подпись DER в формате PKCS #7.

  **Результат:** `mbedtls_pkcs7_type` или `buf`, в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L19212):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_parse_der(input_pkcs7 input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  буф. В частности, `buf` может быть уничтожен или повторно использован после возврата этого вызова.

  Примечание. Эта function создает внутреннюю копию buffer PKCS #7.
  Примечание. Подписи с внутренними данными не поддерживаются.

  </details>

  **Реализация C:** [pkcs7.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-553)

  Источник: [pkcs7.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-157) · [Адаптер LMX: crypto.lm2:19200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19200) · [pkcs7.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-173) · [Адаптер LMX: crypto.lm2:19200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8bec2419e34e334b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12538)

  Расшифруйте короткое сообщение с помощью private key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `output` слишком мал. Вы можете определить достаточный размер buffer, вызвав
  #PSA_ASYMMETRIC_DECRYPT_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  , где `key_type` и `key_bits` — это type и разрядность `key.` соответственно.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INVALID_PADDING \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12538):**

  ```lm2
  crypto\mbedtls\psa_asymmetric_decrypt(input_key input_alg input_input input_input_length input_salt input_salt_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: если `alg` имеет значение #PSA_ALG_RSA_PKCS1V15_CRYPT, это опасная по своей сути function (CWE-242): , если только она не используется в свободном и безопасном побочном канале, вызывающий код уязвим.
  В частности, вызывающие программы должны гарантировать, что злоумышленник не сможет различить успех, #PSA_ERROR_INVALID_PADDING и
  #PSA_ERROR_BUFFER_TOO_SMALL. Кроме того, в последних двух случаях значения выходных byte должны игнорироваться, опять же без указания того, так ли это.

  </details>

  **Реализация C:** [psa_crypto.c:3515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3515)

  Источник: [crypto.h:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3136) · [Адаптер LMX: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12503) · [crypto.h:3197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3197) · [Адаптер LMX: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3af4f8f0e3a217f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12565)

  Зашифруйте короткое сообщение public key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `output` слишком мал. Вы можете определить достаточный размер buffer, вызвав
  #PSA_ASYMMETRIC_ENCRYPT_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  , где `key_type` и `key_bits` — это type и разрядность `key.` соответственно.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12565):**

  ```lm2
  crypto\mbedtls\psa_asymmetric_encrypt(input_key input_alg input_input input_input_length input_salt input_salt_length input_output input_output_size input_output_length)
  ```

  **Реализация C:** [psa_crypto.c:3456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3456)

  Источник: [crypto.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3075) · [Адаптер LMX: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12503) · [crypto.h:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3126) · [Адаптер LMX: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_22aaa933232a0d8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### RSA: ключи, padding и операции

Контекст хранит компоненты ключа и выбранные параметры; операции используют этот подготовленный контекст.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `pub`, `prv`, `dst`, `src`, `key` | RSA context хранит параметры ключа; pair check получает контексты открытого/закрытого ключа, copy — источник и назначение. |
| `N`, `P`, `Q`, `D`, `E`, `DP`, `DQ`, `QP` | RSA-компоненты: modulus `N`, простые `P`/`Q`, закрытая/открытая экспонента `D`/`E` и CRT-параметры. Raw import/export передаёт для них отдельные длины в байтах. |
| `nbits`, `exponent`, `f_rng`, `p_rng` | Generation получает разрядность модуля в битах, открытую экспоненту и RNG со своим состоянием. |
| `padding`, `hash_id`, `label`, `label_len`, `mgf1_hash_id`, `expected_salt_len` | `padding`/`hash` задают PKCS#1-схему; OAEP использует отдельный `label`, PSS — MGF1 `hash` и ожидаемую salt length. |
| `input`, `output`, `output_max_len`, `olen`, `hash`, `hashlen`, `sig` | RSA операции получают `input`/`hash`/signature в формате выбранной схемы. Decrypt ограничивается `output_max_len` и записывает длину в `olen`. |
| `decrypt_func`, `sign_func`, `key_len_func` | Callbacks выполняют операции внешнего RSA `key` и сообщают его размер. |
| `N_len`, `P_len`, `Q_len`, `D_len`, `E_len`, `ilen`, `md_alg`, `pk` | `N_len`…`E_len` — длины входных компонентов при raw-import или ёмкости выходов при raw-export. `ilen` — длина шифруемого сообщения в байтах; `md_alg` выбирает алгоритм проверяемого хеша. `pk` — общий контейнер ключа, из которого получают контекст RSA. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L10210)

  Быстрый доступ к context RSA внутри context PK.

  **Результат:** Внутренний context RSA, содержащийся в context PK или NULL.

  **Форма вызова [`mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L10210):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_rsa(input_pk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: Эту function можно использовать только в том случае, если type context, возвращаемый function mbedtls_pk_get_type(), равен #MBEDTLS_PK_RSA.
  Обеспечение этого является обязанностью вызывающего абонента.
  Альтернативно вы можете проверить, возвращает ли эта function NULL.

  </details>

  **Реализация в заголовке:** [pk.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1044) · [Адаптер LMX: crypto.lm2:10202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10202)

  Источник: [pk.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1034) · [Адаптер LMX: crypto.lm2:10202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10202) · [pk.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1044) · [Адаптер LMX: crypto.lm2:10202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29f715854c3614be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L19180)

  Инициализируйте альтернативный context RSA.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_PK_BAD_INPUT_DATA, если context еще не был инициализирован как RSA_ALT.

  **Форма вызова [`mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L19180):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_rsa_alt(input_ctx input_key input_decrypt_func input_sign_func input_key_len_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: эта function заменяет `mbedtls_pk_setup`() на RSA-alt.

  </details>

  **Реализация C:** [pk.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-220)

  Источник: [pk.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-405) · [Адаптер LMX: crypto.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19165) · [pk.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-420) · [Адаптер LMX: crypto.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16f01f0b9033ed11).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L23247)

  Эта function проверяет, содержит ли context private key RSA, и выполняет базовые проверки согласованности.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L23247):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_privkey(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте согласованность всех field в context private key RSA.

  Примечание. Проверки согласованности, выполняемые этой function, не только гарантируют, что mbedtls_rsa_private() может быть успешно вызван в данном context, но и что различные parameter взаимно согласованы с высокой вероятностью, в том смысле, что mbedtls_rsa_public() и mbedtls_rsa_private() являются обратными.

  предупреждение: эта function должна обнаруживать случайные неправильные настройки, такие как замена parameter, но она не может установить полную уверенность ни в качестве, ни в согласованности ключевого материала, который использовался для настройки данного context RSA:
  <ul><li>Consistency: импортированные parameter, не имеющие отношения к реализации, могут быть автоматически удалены. В случае удаления текущая function не имеет к ним доступа и, следовательно, не может их проверить. См. mbedtls_rsa_complete().
  Например, если вы хотите проверить согласованность всего содержимого private key PKCS1, закодированного в RSA, вам следует использовать mbedtls_rsa_validate_params() перед настройкой context RSA.
  Кроме того, если реализация выполняет эмпирические проверки, эти проверки подтверждают, но не гарантируют согласованность. </li>
  <li>Quality: эта function не предназначена для выполнения расширенных оценок качества, таких как проверка безопасности простых факторов. Кроме того, пользователь несет ответственность за обеспечение достоверности источника его parameter RSA, что выходит за рамки того, что может быть эффективно проверено библиотекой. </li></ul>

  </details>

  **Реализация C:** [rsa.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1180)

  Источник: [rsa.c:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1177) · [rsa.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-488) · [Адаптер LMX: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8a45d9135d59c5d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L23298)

  Эта function проверяет пару открытых и частных ключей RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L23298):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pub_priv(input_pub input_prv)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он проверяет каждый context и убеждается, что они совпадают.

  Проверьте, совпадают ли context, содержащие открытый и private key.

  </details>

  **Реализация C:** [rsa.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1205)

  Источник: [rsa.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1202) · [rsa.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-526) · [Адаптер LMX: crypto.lm2:23290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23290)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90c8e067237fabc1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L23254)

  Эта function проверяет, содержит ли context хотя бы public key RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L23254):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pubkey(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если function выполняется успешно, гарантируется наличие достаточного количества информации для выполнения операции с public key RSA с использованием mbedtls_rsa_public().

  Проверьте public key RSA

  </details>

  **Реализация C:** [rsa.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1158)

  Источник: [rsa.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1155) · [rsa.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-472) · [Адаптер LMX: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ae5dfbf4c871e606).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24248)

  Эта function дополняет context RSA из набора импортированных основных parameter.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA, если попытка деривации не удалась.

  **Форма вызова [`mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24248):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_complete(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы настроить public key RSA, должны быть импортированы именно `N` и `E`.

  Чтобы настроить private key RSA, необходимо наличие достаточной информации для получения других parameter.

  Реализация по умолчанию поддерживает следующее:
  <ul><li>Произведите `P`, `Q`  из `N`, `D`, `E.`</li>
  <li>Произведите `N`, `D`  из `P`, `Q`, `E.`</li></ul>
  Альтернативные реализации не обязательно поддерживают их.

  Если эта function выполняется успешно, она гарантирует, что context RSA можно использовать для операций RSA без риска сбоя или сбоя.

  предупреждение: этой function не требуется выполнять проверку согласованности импортированных parameter. В частности, parameter, которые не нужны реализации, могут быть молча отброшены и оставлены непроверенными. Чтобы проверить согласованность материала ключа, см. mbedtls_rsa_check_privkey().

  </details>

  **Реализация C:** [rsa.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-723)

  Источник: [rsa.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-275) · [Адаптер LMX: crypto.lm2:24241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24241) · [rsa.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-307) · [Адаптер LMX: crypto.lm2:24241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93e7a084d69c1bd9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L19561)

  Эта function копирует компоненты context RSA.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при ошибке memory allocation.

  **Форма вызова [`mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L19561):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_copy(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скопируйте компоненты ключа RSA.

  </details>

  **Реализация C:** [rsa.c:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2828)

  Источник: [rsa.c:2825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2825) · [rsa.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-1134) · [Адаптер LMX: crypto.lm2:19552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0e9a421b92d72e9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L14446)

  Эта function экспортирует основные parameter ключа RSA.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED, если экспорт запрошенных parameter невозможен из-за отсутствия функциональности или политик безопасности.
  Ненулевой код возврата в случае любого другого сбоя.

  **Форма вызова [`mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L14446):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export(input_ctx input_N input_P input_Q input_D input_E)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если эта function выполняется успешно, buffer, отличные от NULL, на которые указывают `N`, `P`, `Q`, `D`,  и `E`, записываются полностью, с заполнением дополнительного неиспользуемого пространства, начиная с нуля byte.

  Возможные причины возврата
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED:<ul>
  <li>Используется альтернативная реализация RSA, которая хранит ключ снаружи и не может или не должна экспортировать его в RAM.</li>
  <li>A. Реализация SW или HW может не поддерживать определенный вывод. Например, `P`, `Q`  из `N`, `D`,
   и `E`, если первые не являются частью реализации. </li></ul>

  Если function завершается сбоем из-за неподдерживаемой операции, context RSA остается нетронутым и остается пригодным для использования.

  </details>

  **Реализация C:** [rsa.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-873)

  Источник: [rsa.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-309) · [Адаптер LMX: crypto.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14428) · [rsa.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-349) · [Адаптер LMX: crypto.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14428)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5dac373e97dafe62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L14462)

  Эта function экспортирует parameter CRT частного ключа RSA.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L14462):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_crt(input_ctx input_DP input_DQ input_QP)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспорт parameter CRT Это также необходимо реализовать, если CRT не используется, для возможности записи ключей RSA в кодировке DER. В этом случае можно использовать вспомогательную function mbedtls_rsa_deduce_crt.

  Примечание. Альтернативные реализации RSA, не использующие внутренние parameter CRT, могут реализовать эту function на основе mbedtls_rsa_deduce_opt().

  </details>

  **Реализация C:** [rsa.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-916)

  Источник: [rsa.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-910) · [rsa.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-407) · [Адаптер LMX: crypto.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14451)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_19a011ef9d36d7fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L14499)

  Эта function экспортирует основные parameter ключа RSA в необработанный двоичный format с прямым порядком байтов.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED, если экспорт запрошенных parameter невозможен из-за отсутствия функциональности или политик безопасности.
  Ненулевой код возврата в случае любого другого сбоя.

  **Форма вызова [`mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L14499):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_raw(input_ctx input_N input_N_len input_P input_P_len input_Q input_Q_len input_D input_D_len input_E input_E_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если эта function выполняется успешно, buffer, отличные от NULL, на которые указывают `N`, `P`, `Q`, `D`,  и `E`, записываются полностью, с заполнением дополнительного неиспользуемого пространства, начиная с нуля byte.

  Возможные причины возврата
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED:<ul>
  <li>Используется альтернативная реализация RSA, которая хранит ключ снаружи и не может или не должна экспортировать его в RAM.</li>
  <li>A. Реализация SW или HW может не поддерживать определенный вывод. Например, `P`, `Q`  из `N`, `D`,
   и `E`, если первые не являются частью реализации. </li></ul>
  Если function завершается сбоем из-за неподдерживаемой операции, context RSA остается нетронутым и остается пригодным для использования.

  Примечание. parameter длины игнорируются, если соответствующие pointer buffer имеют вид NULL.

  </details>

  **Реализация C:** [rsa.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-821)

  Источник: [rsa.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-353) · [Адаптер LMX: crypto.lm2:14467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14467) · [rsa.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-400) · [Адаптер LMX: crypto.lm2:14467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e61ac86364298276).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L24258)

  Эта function освобождает компоненты ключа RSA.

  **Форма вызова [`mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L24258):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите компоненты ключа RSA.

  </details>

  **Реализация C:** [rsa.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2868)

  Источник: [rsa.c:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2865) · [rsa.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-1145) · [Адаптер LMX: crypto.lm2:24252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_784ab9f539691812).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L19849)

  Эта function генерирует пару ключей RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L19849):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_gen_key(input_ctx input_f_rng input_p_rng input_nbits input_exponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание: mbedtls_rsa_init() должен быть вызван перед этой function, чтобы настроить context RSA.

  </details>

  **Реализация C:** [rsa.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1045)

  Источник: [rsa.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-449) · [Адаптер LMX: crypto.lm2:19833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19833) · [rsa.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-467) · [Адаптер LMX: crypto.lm2:19833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19833)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_11ee47934a25a9cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23279)

  Эта function извлекает длину модуля RSA в bit.

  **Результат:** Длина модуля RSA в bit.

  **Форма вызова [`mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23279):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_bitlen(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить длину в bit по модулю RSA.

  </details>

  **Реализация C:** [rsa.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1024)

  Источник: [rsa.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1021) · [rsa.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-429) · [Адаптер LMX: crypto.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_521f27be886869e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23286)

  Эта function получает длину модуля RSA в byte.

  **Результат:** Длина модуля RSA в byte.

  **Форма вызова [`mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23286):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_len(input_ctx)
  ```

  <a id="worked-capi_9276a00f80261aff"></a>
  **Пример на LMX · `mbedtls_rsa_get_len`**

  Сверим ответ `mbedtls_rsa_get_len` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := crypto\mbedtls\mbedtls_rsa_get_len(ctx)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить длину в byte модуля RSA.

  </details>

  **Реализация C:** [rsa.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1032)

  Источник: [rsa.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1029) · [rsa.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-439) · [Адаптер LMX: crypto.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9276a00f80261aff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L23261)

  Эта function получает хеш-идентификатор type mbedtls_md_type_t.

  **Результат:** Хэш-идентификатор type mbedtls_md_type_t.

  **Форма вызова [`mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L23261):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_md_alg(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить хэш-идентификатор type mbedtls_md_type_t.

  </details>

  **Реализация C:** [rsa.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1016)

  Источник: [rsa.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1013) · [rsa.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-189) · [Адаптер LMX: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c2705d6164da1f43).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L23268)

  Эта function извлекает режим заполнения инициализированного context RSA.

  **Результат:** RSA режим заполнения.

  **Форма вызова [`mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L23268):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_padding_mode(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить режим заполнения инициализированного context RSA

  </details>

  **Реализация C:** [rsa.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1008)

  Источник: [rsa.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1005) · [rsa.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-178) · [Адаптер LMX: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_356b179b2b52438d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L19547)

  Эта function импортирует набор основных parameter в context RSA.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L19547):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import(input_ctx input_N input_P input_Q input_D input_E)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эту function можно вызывать несколько раз для последовательного импорта, если parameter не присутствуют одновременно.

  Любая последовательность вызовов этой function должна сопровождаться вызовом mbedtls_rsa_complete(), который проверяет и дополняет предоставленную информацию готовым к использованию открытым или закрытым ключом RSA.

  Примечание. См. mbedtls_rsa_complete() для получения дополнительной информации о том, какие parameter необходимы для настройки частного или публичного ключа RSA.

  Примечание. Импортированные parameter копируются, и их не нужно сохранять в течение всего времени существования настраиваемого context RSA.

  </details>

  **Реализация C:** [rsa.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-573)

  Источник: [rsa.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-200) · [Адаптер LMX: crypto.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19534) · [rsa.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-229) · [Адаптер LMX: crypto.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_81502c84ee19c76a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L19427)

  Эта function импортирует основные parameter RSA в необработанном двоичном format с прямым порядком байтов в context RSA.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L19427):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import_raw(input_ctx input_N input_N_len input_P input_P_len input_Q input_Q_len input_D input_D_len input_E input_E_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эту function можно вызывать несколько раз для последовательного импорта, если parameter не присутствуют одновременно.

  Любая последовательность вызовов этой function должна сопровождаться вызовом mbedtls_rsa_complete(), который проверяет и дополняет предоставленную информацию готовым к использованию открытым или закрытым ключом RSA.

  Примечание. См. mbedtls_rsa_complete() для получения дополнительной информации о том, какие parameter необходимы для настройки частного или публичного ключа RSA.

  Примечание. Импортированные parameter копируются, и их не нужно сохранять в течение всего времени существования настраиваемого context RSA.

  </details>

  **Реализация C:** [rsa.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-595)

  Источник: [rsa.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-234) · [Адаптер LMX: crypto.lm2:19400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19400) · [rsa.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-268) · [Адаптер LMX: crypto.lm2:19400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2af0ca13be10bd65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L24264)

  Эта function инициализирует context RSA.

  **Форма вызова [`mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L24264):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализируйте context RSA.

  Примечание. Эта function инициализирует заполнение и хеш-идентификатор соответственно #MBEDTLS_RSA_PKCS_V15 и
  #MBEDTLS_MD_NONE. См. mbedtls_rsa_set_padding() для получения дополнительной информации об этих parameter.

  </details>

  **Реализация C:** [rsa.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-954)

  Источник: [rsa.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-951) · [rsa.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:24252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dfb6897d3b607f5e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19773)

  Эта function выполняет операцию RSA, а затем удаляет заполнение сообщения.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19773):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_decrypt(input_ctx input_f_rng input_p_rng input_olen input_input input_output input_output_max_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это общая оболочка для выполнения операции расшифровки PKCS#1.

  NULL, если `f_rng` не требует context.

  предупреждение: когда для `ctx`->padding установлено значение #MBEDTLS_RSA_PKCS_V15,
  mbedtls_rsa_rsaes_pkcs1_v15_decrypt() , вызывается опасная function (CWE-242). ). В этом случае return value этой function является чувствительным, см. документацию mbedtls_rsa_rsaes_pkcs1_v15_decrypt().

  Примечание. Длина output buffer `output_max_len` должна быть равна размеру `ctx`->len `ctx`->N (например, 128 byte, если используется RSA-1024 ), чтобы иметь возможность хранить произвольное расшифрованное сообщение. Если он недостаточно велик для расшифровки конкретного предоставленного зашифрованного текста, function возвращает `MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE.`.

  </details>

  **Реализация C:** [rsa.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2139)

  Источник: [rsa.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-690) · [Адаптер LMX: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19751) · [rsa.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-727) · [Адаптер LMX: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e1d7cac41c49078).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19813)

  Эта function добавляет заполнение сообщения, а затем выполняет операцию RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19813):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_encrypt(input_ctx input_f_rng input_p_rng input_ilen input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это общая оболочка для выполнения операции шифрования PKCS#1.

  NULL, если `f_rng` не требует argument context.

  </details>

  **Реализация C:** [rsa.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1942)

  Источник: [rsa.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-598) · [Адаптер LMX: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19794) · [rsa.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-621) · [Адаптер LMX: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c1df8b61094a6245).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19499)

  Эта function выполняет общедоступную операцию RSA и проверяет дайджест сообщения.

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19499):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это общая оболочка для выполнения проверки PKCS#1.

  hash_id.

  Выполните операцию RSA и проверьте дайджест сообщения.

  примечание: для кодировки PKCS#1 v2.1 см. комментарии к mbedtls_rsa_rsassa_pss_verify() о `md_alg` и

  </details>

  **Реализация C:** [rsa.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2797)

  Источник: [rsa.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2794) · [rsa.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-1000) · [Адаптер LMX: crypto.lm2:19481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19481)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8729aba5ad91c020).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L19643)

  Эта function выполняет операцию с private key RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L19643):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_private(input_ctx input_f_rng input_p_rng input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Ослепление используется тогда и только тогда, когда указан PRNG.

  Примечание. Если используется ослепление, то и основание возведения в степень, и показатель степени будут скрыты, что обеспечивает защиту от некоторых атак по побочным каналам.

  предупреждение: это устарело, и не указывать здесь PRNG и тем самым предотвратить использование ослепления представляет собой угрозу безопасности.
  В будущих версиях библиотеки может быть обязательно наличие PRNG.

  </details>

  **Реализация C:** [rsa.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1476)

  Источник: [rsa.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-563) · [Адаптер LMX: crypto.lm2:19626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19626) · [rsa.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-592) · [Адаптер LMX: crypto.lm2:19626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e7eedb46d7479bd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L19395)

  Эта function выполняет операцию с public key RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L19395):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_public(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните операцию с public key RSA.

  Примечание. Эта function не обрабатывает заполнение сообщений.

  примечание: обязательно установите `input`[0] = 0  или убедитесь, что ввод меньше `N.`.

  </details>

  **Реализация C:** [rsa.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1224)

  Источник: [rsa.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1221) · [rsa.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-540) · [Адаптер LMX: crypto.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19382)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_65cd701baf36af32).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19592)

  Эта function выполняет операцию дешифрования PKCS#1 v2.1 OAEP  (RSAES-OAEP-DECRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19592):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_decrypt(input_ctx input_f_rng input_p_rng input_label input_label_len input_olen input_input input_output input_output_max_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` не требует context.

  Примечание. Длина output buffer `output_max_len` должна быть равна размеру `ctx`->len `ctx`->N, например, 128 Bytes, если используется RSA-1024 , чтобы иметь возможность хранить произвольное расшифрованное сообщение. Если он недостаточно велик для хранения расшифровки конкретного предоставленного зашифрованного текста, function возвращает
  #MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE.

  </details>

  **Реализация C:** [rsa.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1971)

  Источник: [rsa.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-781) · [Адаптер LMX: crypto.lm2:19566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19566) · [rsa.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-814) · [Адаптер LMX: crypto.lm2:19566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19566)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b930219bb984af6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19621)

  Эта function выполняет операцию шифрования PKCS#1 v2.1 OAEP  (RSAES-OAEP-ENCRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19621):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_encrypt(input_ctx input_f_rng input_p_rng input_label input_label_len input_ilen input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Размер output buffer должен быть равен размеру ctx->N. Например, 128 byte, если используется RSA-1024 .

  </details>

  **Реализация C:** [rsa.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1816)

  Источник: [rsa.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-655) · [Адаптер LMX: crypto.lm2:19597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19597) · [rsa.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-682) · [Адаптер LMX: crypto.lm2:19597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51bc6bb25b0785c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19789)

  Эта function выполняет операцию расшифровки PKCS#1 v1.5 (RSAES-PKCS1-v1_5-DECRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19789):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_decrypt(input_ctx input_f_rng input_p_rng input_olen input_input input_output input_output_max_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` не требует context.

  предупреждение: это опасная по своей сути function (CWE-242). ). Если она не используется в бесплатном и безопасном побочном канале, вызывающий код уязвим.
  В частности, вызывающие программы должны гарантировать, что злоумышленник не сможет отличить успех MBEDTLS_ERR_RSA_INVALID_PADDING от MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE. Кроме того, в последних двух случаях значения выходных byte должны игнорироваться, опять же не раскрывая, так ли это.

  Примечание. Длина output buffer `output_max_len` должна быть равна размеру `ctx`->len `ctx`->N, например, 128 Bytes, если используется RSA-1024 , чтобы иметь возможность хранить произвольное расшифрованное сообщение. Если он недостаточно велик для расшифровки конкретного предоставленного зашифрованного текста, function возвращает #MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE.

  </details>

  **Реализация C:** [rsa.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2098)

  Источник: [rsa.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-735) · [Адаптер LMX: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19751) · [rsa.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-773) · [Адаптер LMX: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc88657cbdc693e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19828)

  Эта function выполняет операцию шифрования PKCS#1 v1.5 (RSAES-PKCS1-v1_5-ENCRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19828):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_encrypt(input_ctx input_f_rng input_p_rng input_ilen input_input input_output)
  ```

  **Реализация C:** [rsa.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1888)

  Источник: [rsa.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-628) · [Адаптер LMX: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19794) · [rsa.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-648) · [Адаптер LMX: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1631a6a5daef5f35).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19514)

  Эта function выполняет операцию проверки PKCS#1 v1.5 (RSASSA-PKCS1-v1_5-VERIFY).

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19514):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализация function PKCS#1 v2.1 RSASSA-PKCS1-v1_5-VERIFY

  </details>

  **Реализация C:** [rsa.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2730)

  Источник: [rsa.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2727) · [rsa.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-1032) · [Адаптер LMX: crypto.lm2:19481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19481)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c1bd5c95ff7248e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19529)

  Эта function выполняет операцию проверки PKCS#1 v2.1 PSS  (RSASSA-PSS-VERIFY).

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19529):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Упрощенная function PKCS#1 v2.1 RSASSA-PSS-VERIFY

  Примечание. `hash_id`, установленный в `ctx` путем вызова mbedtls_rsa_set_padding(), выбирает хэш, используемый для операции кодирования и для function генерации mask (MGF1). Дополнительные сведения об операции кодирования и function генерации mask см. в RFC-3447: Cryptography Standards (PKCS) #1 v2.1: RSA Cryptography Specs. Если `hash_id`, установленный в `ctx` с помощью mbedtls_rsa_set_padding(), равен #MBEDTLS_MD_NONE, используется parameter `md_alg`.

  </details>

  **Реализация C:** [rsa.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2702)

  Источник: [rsa.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2699) · [rsa.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-1057) · [Адаптер LMX: crypto.lm2:19481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19481)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e26e409df2eafab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19476)

  Эта function выполняет операцию проверки PKCS#1 v2.1 PSS  (RSASSA-PSS-VERIFY).

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19476):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify_ext(input_ctx input_md_alg input_hashlen input_hash input_mgf1_hash_id input_expected_salt_len input_sig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализация function PKCS#1 v2.1 RSASSA-PSS-VERIFY

  Примечание. Размер buffer `sig` должен быть равен размеру `ctx`->N. Например, 128 byte, если используется RSA-1024 .

  Примечание. `hash_id`, установленный в `ctx` с помощью mbedtls_rsa_set_padding(), игнорируется.

  </details>

  **Реализация C:** [rsa.c:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2585)

  Источник: [rsa.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2582) · [rsa.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-1092) · [Адаптер LMX: crypto.lm2:19450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d9a47b2ac7bc6a9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10410)

  Процедура проверки RSA.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10410):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [rsa.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2972)

  Источник: [rsa.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2969) · [rsa.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-1156) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_aaf2e9530e115465).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L19445)

  Эта function устанавливает заполнение для уже инициализированного context RSA.

  **Результат:** `0` об успехе.
  Ошибка #MBEDTLS_ERR_RSA_INVALID_PADDING:

  **Форма вызова [`mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L19445):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_set_padding(input_ctx input_padding input_hash_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function mbedtls_rsa_rsaes_xxx или `mbedtls_rsa_rsassa_xxx`.

  заполнение или `hash_id` недействительны.

  Установить дополнение для существующего context RSA.

  Примечание. Установите дополнение #MBEDTLS_RSA_PKCS_V21 для схемы шифрования RSAES-OAEP
   и схемы подписи RSASSA-PSS .

  примечание: parameter `hash_id` игнорируется при использовании
  Отступ #MBEDTLS_RSA_PKCS_V15.

  Примечание. Выбор режима заполнения строго обязателен для операций с private key, поскольку при смешивании режимов заполнения могут возникнуть проблемы с безопасностью. Для операций с public key это значение по умолчанию, которое можно переопределить, вызвав специальный
  Примечание. Хэш, выбранный в `hash_id`, всегда используется для шифрования OEAP. Для подписей PSS он всегда используется для создания подписей, но его можно переопределить для их проверки.
  Если установлено значение #MBEDTLS_MD_NONE, оно всегда переопределяется.

  </details>

  **Реализация C:** [rsa.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-972)

  Источник: [rsa.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-969) · [rsa.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-141) · [Адаптер LMX: crypto.lm2:19432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19432)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e03ff27511647862).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
