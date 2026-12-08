# Асимметричное шифрование и ключи

Асимметричное шифрование и ключи — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Здесь собраны операции с открытым и закрытым ключами: подготовка ключевой пары, шифрование, расшифрование и связанные проверки. Для RSA режим padding и параметры хеша входят в выбор операции; для box отдельно задаются ключи сторон и nonce.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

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

- [`crypto\crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L4866)

  **Форма вызова [`crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L4866):**

  ```lm2
  crypto\libsodium\crypto_box(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-101)

  Источник: [crypto_box.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L151) · [crypto_box.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f7ea63dae2d65a18).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4988)

  **Форма вызова [`crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4988):**

  ```lm2
  crypto\libsodium\crypto_box_afternm(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-85)

  Источник: [crypto_box.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L163) · [crypto_box.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_25341e770e5b0e77).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4381)

  **Форма вызова [`crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4381):**

  ```lm2
  crypto\libsodium\crypto_box_beforenm(input_k input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-78)

  Источник: [crypto_box.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L95) · [crypto_box.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cdf9fa6e3640be40).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7343)

  -- Интерфейс предварительных вычислений --

  **Форма вызова [`crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7343):**

  ```lm2
  crypto\libsodium\crypto_box_beforenmbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-23)

  Источник: [crypto_box.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L88) · [crypto_box.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96a8fd1c9797f2dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7348)

  **Форма вызова [`crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7348):**

  ```lm2
  crypto\libsodium\crypto_box_boxzerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-41)

  Источник: [crypto_box.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_90a67baf49fb8edb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5464)

  **Форма вызова [`crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5464):**

  ```lm2
  crypto\libsodium\crypto_box_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-21)

  Источник: [crypto_box.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L73) · [crypto_box_easy.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_84443439cbccdad9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5525)

  **Форма вызова [`crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5525):**

  ```lm2
  crypto\libsodium\crypto_box_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-13)

  Источник: [crypto_box.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L111) · [crypto_box_easy.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ef569d53e6e290da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4905)

  **Форма вызова [`crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4905):**

  ```lm2
  crypto\libsodium\crypto_box_easy(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-52)

  Источник: [crypto_box.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L61) · [crypto_box_easy.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_61dfce327634c93c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5021)

  **Форма вызова [`crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5021):**

  ```lm2
  crypto\libsodium\crypto_box_easy_afternm(input_c input_m input_mlen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-40)

  Источник: [crypto_box.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L100) · [crypto_box_easy.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fb36dd3c87632f7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8995)

  **Форма вызова [`crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8995):**

  ```lm2
  crypto\libsodium\crypto_box_keypair(input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-72)

  Источник: [crypto_box.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L57) · [crypto_box.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8880c0e4885b1f72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7439)

  **Форма вызова [`crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7439):**

  ```lm2
  crypto\libsodium\crypto_box_macbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-47)

  Источник: [crypto_box.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5677616029ea101c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7444)

  **Форма вызова [`crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7444):**

  ```lm2
  crypto\libsodium\crypto_box_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-53)

  Источник: [crypto_box.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_040b59364b040e34).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7449)

  **Форма вызова [`crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7449):**

  ```lm2
  crypto\libsodium\crypto_box_noncebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-29)

  Источник: [crypto_box.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_680d0db8ab601f4e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L4955)

  **Форма вызова [`crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L4955):**

  ```lm2
  crypto\libsodium\crypto_box_open(input_m input_c input_clen input_n input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-109)

  Источник: [crypto_box.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L157) · [crypto_box.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ede653abf675cd3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5192)

  **Форма вызова [`crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5192):**

  ```lm2
  crypto\libsodium\crypto_box_open_afternm(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-93)

  Источник: [crypto_box.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L168) · [crypto_box.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e599498ea4abe2aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4688)

  **Форма вызова [`crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4688):**

  ```lm2
  crypto\libsodium\crypto_box_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-74)

  Источник: [crypto_box.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L80) · [crypto_box_easy.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_23c0782bfa09636a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4625)

  **Форма вызова [`crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4625):**

  ```lm2
  crypto\libsodium\crypto_box_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-64)

  Источник: [crypto_box.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L117) · [crypto_box_easy.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d89f88b5f169fb6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4968)

  **Форма вызова [`crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4968):**

  ```lm2
  crypto\libsodium\crypto_box_open_easy(input_m input_c input_clen input_n input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-105)

  Источник: [crypto_box.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L67) · [crypto_box_easy.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1a2749c1c87cd27d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5203)

  **Форма вызова [`crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5203):**

  ```lm2
  crypto\libsodium\crypto_box_open_easy_afternm(input_m input_c input_clen input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_easy.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=ru#line-92)

  Источник: [crypto_box.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L105) · [crypto_box_easy.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box_easy.c#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e72706bb6d951477).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7004)

  **Форма вызова [`crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7004):**

  ```lm2
  crypto\libsodium\crypto_box_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-59)

  Источник: [crypto_box.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63329f1af3265a81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7454)

  **Форма вызова [`crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7454):**

  ```lm2
  crypto\libsodium\crypto_box_publickeybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-11)

  Источник: [crypto_box.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96d992bdc4473110).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4754)

  **Форма вызова [`crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4754):**

  ```lm2
  crypto\libsodium\crypto_box_seal(input_c input_m input_mlen input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_seal.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=ru#line-25)

  Источник: [crypto_box.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4f90dc5fe63b38a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L5273)

  **Форма вызова [`crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L5273):**

  ```lm2
  crypto\libsodium\crypto_box_seal_open(input_m input_c input_clen input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box_seal.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=ru#line-49)

  Источник: [crypto_box.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e770a2403075e51c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7460)

  -- Эфемерный интерфейс SK --

  **Форма вызова [`crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7460):**

  ```lm2
  crypto\libsodium\crypto_box_sealbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box_seal.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=ru#line-67)

  Источник: [crypto_box.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L123) · [crypto_box.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_39d9f51ab3f8ce99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7465)

  **Форма вызова [`crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7465):**

  ```lm2
  crypto\libsodium\crypto_box_secretkeybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-17)

  Источник: [crypto_box.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d73c82280fd71d0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5403)

  **Форма вызова [`crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5403):**

  ```lm2
  crypto\libsodium\crypto_box_seed_keypair(input_pk input_sk input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_box.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-65)

  Источник: [crypto_box.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L52) · [crypto_box.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_box/crypto_box.c#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d9e73ef4971ef6e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7470)

  **Форма вызова [`crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7470):**

  ```lm2
  crypto\libsodium\crypto_box_seedbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-5)

  Источник: [crypto_box.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_604567f425eeb66d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7476)

  -- Интерфейс совместимости с NaCl ; Требует заполнения -

  **Форма вызова [`crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7476):**

  ```lm2
  crypto\libsodium\crypto_box_zerobytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_box.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=ru#line-35)

  Источник: [crypto_box.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L140) · [crypto_box.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L144)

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

- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L15239)

  Сообщите, может ли context выполнять операцию, заданную type

  **Результат:** 1, если context может выполнять операции с данным type.
  0, если context не может выполнять операции с данным type. Это всегда относится к context, который был инициализирован, но не настроен, или был очищен с помощью mbedtls_pk_free().

  **Форма вызова [`mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L15239):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do(input_ctx input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-252)

  Источник: [pk.c:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L249) · [pk.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2b95ea5e89daa5c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15260)

  Сообщите, может ли context выполнить операцию, заданную алгоритмом PSA.

  **Результат:** 1, если context может выполнять операции с данным type.
  0, если context не может выполнять операции с данным type, для неразрешенных алгоритмов и flag использования или для context, который был инициализирован, но не настроен или был очищен с помощью mbedtls_pk_free().

  **Форма вызова [`mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15260):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do_ext(input_ctx input_alg input_usage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-268)

  Источник: [pk.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L265) · [pk.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d49b80fdecf3b50f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L15307)

  Проверьте, совпадает ли пара открытого и закрытого ключей.

  **Результат:** `0` в случае успеха (ключи проверены и совпадают).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE, если ключи не удалось проверить - в этом случае они могут совпадать, а могут и не совпадать.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA, если context недействителен.
  Другое ненулевое значение, если ключи не совпадают.

  **Форма вызова [`mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L15307):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_check_pair(input_pub input_prv input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1513)

  Источник: [pk.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L985) · [pk.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8107234d0d1b37ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13912)

  Создайте context PK, начиная с ключа, хранящегося в PSA. Этот ключ: - должен быть экспортируемым и - должен быть key pair RSA или EC или public key (FFDH не поддерживается в PK).

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA в случае, если предоставленные входные parameter неверны.

  **Форма вызова [`mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13912):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_from_psa(input_key_id input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1076)

  Источник: [pk.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L654) · [pk.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93031c841a29fd03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13920)

  Создайте context PK для public key ключа PSA.

  **Результат:** 0 об успехе.
  MBEDTLS_ERR_PK_BAD_INPUT_DATA в случае, если предоставленные входные parameter неверны.

  **Форма вызова [`mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13920):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_public_from_psa(input_key_id input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1082)

  Источник: [pk.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L690) · [pk.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L721)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d04346454d8f90b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L15343)

  Экспорт отладочной информации

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_PK_BAD_INPUT_DATA

  **Форма вызова [`mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L15343):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_debug(input_ctx input_items)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1564)

  Источник: [pk.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1004) · [pk.h:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec512e73bd701ac8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20032)

  Расшифруйте сообщение (включая заполнение, если необходимо).

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20032):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_decrypt(input_ctx input_input input_ilen input_output input_olen input_osize input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1473)

  Источник: [pk.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L930) · [pk.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d8ffe3657dabed3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L11175)

  Быстрый доступ к context EC внутри context PK.

  **Результат:** Внутренний context EC, содержащийся в context PK или NULL.

  **Форма вызова [`mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L11175):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_ec(input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pk.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1067)

  Источник: [pk.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1056) · [pk.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d08ecb10caa4cdd2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20046)

  Зашифровать сообщение (включая заполнение, если необходимо).

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20046):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_encrypt(input_ctx input_input input_ilen input_output input_olen input_osize input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1493)

  Источник: [pk.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L959) · [pk.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d9cf6c8f299b4cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L25035)

  Освободите компоненты #mbedtls_pk_context.

  **Форма вызова [`mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L25035):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-84)

  Источник: [pk.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L81) · [pk.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a5ab55270d7d5500).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L24143)

  Получить размер в bit базового ключа

  **Результат:** Размер ключа в bit или 0 в случае ошибки.

  **Форма вызова [`mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L24143):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_bitlen(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1550)

  Источник: [pk.c:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1547) · [pk.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f35c66358fa8b2fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L24150)

  Получить длину в byte базового ключа

  **Результат:** Длина ключа в byte или 0 в случае ошибки.

  **Форма вызова [`mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L24150):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_len(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pk.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-442)

  Источник: [pk.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L435) · [pk.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c98c202987af0aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L24121)

  Доступ к имени type

  **Результат:** Введите имя в случае успеха или "invalid PK".

  **Форма вызова [`mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L24121):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_name(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1581)

  Источник: [pk.c:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1578) · [pk.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_31bfe5f6d6318b19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L15287)

  Определите допустимые атрибуты PSA, которые можно использовать для импорта ключа в PSA.

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH, если `pk` не содержит ключ type, указанного в `attributes.`. Другой error code при других сбоях.

  **Форма вызова [`mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L15287):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_psa_attributes(input_pk input_usage input_attributes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-425)

  Источник: [pk.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L494) · [pk.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a50e63960ac5933d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L24132)

  Получить type ключа

  **Результат:** Напечатайте об успехе.
  #MBEDTLS_PK_NONE для context, который не настроен.

  **Форма вызова [`mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L24132):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_type(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1593)

  Источник: [pk.c:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1590) · [pk.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6fa96dfead3d1562).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L15329)

  Импортируйте ключ в хранилище ключей PSA.

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH, если `pk` не содержит ключ type, указанного в `attributes.`. Другой error code при других сбоях.

  **Форма вызова [`mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L15329):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_import_into_psa(input_pk input_attributes input_key_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-895)

  Источник: [pk.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L607) · [pk.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_da3f0c10419d964a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L12448)

  Возвращаемая информация, связанная с данным type PK.

  **Результат:** Информация PK, связанная с type, или NULL, если она не найдена.

  **Форма вызова [`mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L12448):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_info_from_type(input_pk_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-135)

  Источник: [pk.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L132) · [pk.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bf6c4de3bd09274a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L25041)

  Инициализируйте #mbedtls_pk_context (как NONE).

  **Форма вызова [`mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L25041):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-66)

  Источник: [pk.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L63) · [pk.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8546f429adf56f98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L20006)

  Разобрать private key в format PEM или DER.

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L20006):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_key(input_ctx input_key input_keylen input_pwd input_pwdlen input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkparse.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-973)

  Источник: [pk.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1082) · [pk.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7a609588ee961337).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L19944)

  Загрузить и проанализировать private key

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L19944):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_keyfile(input_ctx input_path input_password input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkparse.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-1347)

  Источник: [pk.h:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1155) · [pk.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_254dfd4c6ae848c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L19978)

  Разобрать public key в format PEM или DER.

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L19978):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_key(input_ctx input_key input_keylen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkparse.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-1180)

  Источник: [pkparse.c:1177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkparse.c#L1177) · [pk.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a641d8fd4ac8cb84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L19922)

  Загрузить и проанализировать public key

  **Результат:** 0 в случае успеха или конкретный error code PK или PEM.

  **Форма вызова [`mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L19922):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_keyfile(input_ctx input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkparse.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-1374)

  Источник: [pk.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1186) · [pk.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_32125b301ff6ecb8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L22812)

  Разбор structure SubjectPublicKeyInfo DER

  **Результат:** 0 в случае успеха или конкретный error code PK.

  **Форма вызова [`mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L22812):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_subpubkey(input_p input_end input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkparse.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=ru#line-517)

  Источник: [pkparse.c:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkparse.c#L512) · [pk.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_308de695d08b630d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L25052)

  Освободите компоненты context перезапуска.

  **Форма вызова [`mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L25052):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-118)

  Источник: [pk.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L337) · [pk.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_25cdef416491fad8).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L25058)

  Инициализировать context перезапуска

  **Форма вызова [`mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L25058):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-109)

  Источник: [pk.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L329) · [pk.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c58c82c36ba84d1c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20194)

  Инициализируйте context PK с предоставленной информацией и выделяйте подконтекст PK для конкретного type.

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_PK_BAD_INPUT_DATA в случае неверного ввода, MBEDTLS_ERR_PK_ALLOC_FAILED в случае неудачного выделения.

  **Форма вызова [`mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20194):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup(input_ctx input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-161)

  Источник: [pk.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L158) · [pk.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d64be4ff96709c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L19960)

  Инициализируйте context PK, чтобы обернуть ключ PSA.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA при неверном вводе (context уже использован, неверный идентификатор ключа).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE, если ключ не является key pair ECC или RSA.
  #MBEDTLS_ERR_PK_ALLOC_FAILED при ошибке выделения.

  **Форма вызова [`mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L19960):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_opaque(input_ctx input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-181)

  Источник: [pk.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L178) · [pk.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_32b3db19a789645c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20096)

  Проверьте подпись (включая дополнение, если необходимо).

  **Результат:** 0 в случае успеха (подпись действительна),
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH, если в `sig` есть действительная подпись, но ее длина меньше `sig_len`, или указан конкретный error code.

  **Форма вызова [`mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20096):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1187)

  Источник: [pk.c:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1184) · [pk.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d6a590d7bdebf3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13359)

  Проверьте подпись с опциями. (Включает проверку заполнения в зависимости от type.)

  **Результат:** 0 в случае успеха (подпись действительна),
  #MBEDTLS_ERR_PK_TYPE_MISMATCH, если context PK нельзя использовать для этого type подписей,
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH, если в `sig` есть действительная подпись, но ее длина меньше `sig_len`, или указан конкретный error code.

  **Форма вызова [`mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13359):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_ext(input_type input_options input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1198)

  Источник: [pk.c:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1195) · [pk.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_68472de8d1629442).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L20071)

  Перезапускаемая версия `mbedtls_pk_verify`()

  **Результат:** См. `mbedtls_pk_verify`() или
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().

  **Форма вызова [`mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L20071):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_restartable(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len input_rs_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1137)

  Источник: [pk.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1134) · [pk.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_baf4c1f361578b5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L15360)

  Запишите private key в structure PKCS#1 или SEC1 DER . Примечание: данные записываются в конец buffer! Используйте return value, чтобы определить, где вам следует начать использовать buffer.

  **Результат:** длина записываемых данных в случае успеха или конкретный error code

  **Форма вызова [`mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L15360):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_der(input_ctx input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkwrite.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-514)

  Источник: [pk.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1207) · [pk.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9aea9817f8491cf2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L15369)

  Запишите private key в string PKCS#1 или SEC1 PEM .

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L15369):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_pem(input_ctx input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkwrite.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-581)

  Источник: [pk.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1250) · [pk.h:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7ffb36a8de4eba15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L22955)

  Запишите данные subjectPublicKey в ASN.1 . Примечание: function работает в buffer данных в обратном направлении.

  **Результат:** написанная длина или отрицательный error code

  **Форма вызова [`mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L22955):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey(input_p input_start input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkwrite.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-421)

  Источник: [pkwrite.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkwrite.c#L418) · [pk.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_525201d459a7171a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L15379)

  Запишите public key в structure SubjectPublicKeyInfo DER. Примечание: данные записываются в конец buffer! Используйте return value, чтобы определить, где вам следует начать использовать buffer.

  **Результат:** длина записываемых данных в случае успеха или конкретный error code

  **Форма вызова [`mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L15379):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_der(input_ctx input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkwrite.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-447)

  Источник: [pk.h:1222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1222) · [pk.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9579e4bee48d51ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L15388)

  Запишите public key в string PEM.

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L15388):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_pem(input_ctx input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkwrite.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=ru#line-554)

  Источник: [pk.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1238) · [pk.h:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e6a89cc11152952a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L25069)

  Освободите все данные PKCS #7 и обнулите memory. Сам `pkcs7` не освобождается. Это должен сделать вызывающий абонент.

  **Форма вызова [`mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L25069):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_free(input_pkcs7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkcs7.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-761)

  Источник: [pkcs7.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkcs7.c#L758) · [pkcs7.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9489ce524b072228).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L25075)

  Инициализируйте structure mbedtls_pkcs7.

  **Форма вызова [`mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L25075):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_init(input_pkcs7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkcs7.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-35)

  Источник: [pkcs7.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkcs7.c#L32) · [pkcs7.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7748819bca37d704).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L20211)

  Разберите отдельную подпись DER в формате PKCS #7.

  **Результат:** `mbedtls_pkcs7_type` или `buf`, в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L20211):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_parse_der(input_pkcs7 input_buf input_buflen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkcs7.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-553)

  Источник: [pkcs7.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L157) · [pkcs7.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8bec2419e34e334b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13500)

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
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13500):**

  ```lm2
  crypto\mbedtls\psa_asymmetric_decrypt(input_key input_alg input_input input_input_length input_salt input_salt_length input_output input_output_size input_output_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3515)

  Источник: [crypto.h:3136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3136) · [crypto.h:3197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3af4f8f0e3a217f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13527)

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
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13527):**

  ```lm2
  crypto\mbedtls\psa_asymmetric_encrypt(input_key input_alg input_input input_input_length input_salt input_salt_length input_output input_output_size input_output_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3456)

  Источник: [crypto.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3075) · [crypto.h:3126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3126)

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

- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L11186)

  Быстрый доступ к context RSA внутри context PK.

  **Результат:** Внутренний context RSA, содержащийся в context PK или NULL.

  **Форма вызова [`mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L11186):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_rsa(input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pk.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-1044)

  Источник: [pk.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1034) · [pk.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1044)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29f715854c3614be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L20179)

  Инициализируйте альтернативный context RSA.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_PK_BAD_INPUT_DATA, если context еще не был инициализирован как RSA_ALT.

  **Форма вызова [`mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L20179):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_rsa_alt(input_ctx input_key input_decrypt_func input_sign_func input_key_len_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-220)

  Источник: [pk.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L405) · [pk.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16f01f0b9033ed11).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L24162)

  Эта function проверяет, содержит ли context private key RSA, и выполняет базовые проверки согласованности.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L24162):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_privkey(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1180)

  Источник: [rsa.c:1177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1177) · [rsa.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8a45d9135d59c5d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L24214)

  Эта function проверяет пару открытых и частных ключей RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L24214):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pub_priv(input_pub input_prv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1205)

  Источник: [rsa.c:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1202) · [rsa.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90c8e067237fabc1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L24169)

  Эта function проверяет, содержит ли context хотя бы public key RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L24169):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pubkey(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1158)

  Источник: [rsa.c:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1155) · [rsa.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ae5dfbf4c871e606).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L25162)

  Эта function дополняет context RSA из набора импортированных основных parameter.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA, если попытка деривации не удалась.

  **Форма вызова [`mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L25162):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_complete(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-723)

  Источник: [rsa.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L275) · [rsa.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93e7a084d69c1bd9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L20565)

  Эта function копирует компоненты context RSA.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при ошибке memory allocation.

  **Форма вызова [`mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L20565):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_copy(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2828)

  Источник: [rsa.c:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2825) · [rsa.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0e9a421b92d72e9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L15415)

  Эта function экспортирует основные parameter ключа RSA.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED, если экспорт запрошенных parameter невозможен из-за отсутствия функциональности или политик безопасности.
  Ненулевой код возврата в случае любого другого сбоя.

  **Форма вызова [`mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L15415):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export(input_ctx input_N input_P input_Q input_D input_E)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-873)

  Источник: [rsa.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L309) · [rsa.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5dac373e97dafe62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L15433)

  Эта function экспортирует parameter CRT частного ключа RSA.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L15433):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_crt(input_ctx input_DP input_DQ input_QP)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-916)

  Источник: [rsa.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L910) · [rsa.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_19a011ef9d36d7fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L15470)

  Эта function экспортирует основные parameter ключа RSA в необработанный двоичный format с прямым порядком байтов.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED, если экспорт запрошенных parameter невозможен из-за отсутствия функциональности или политик безопасности.
  Ненулевой код возврата в случае любого другого сбоя.

  **Форма вызова [`mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L15470):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_raw(input_ctx input_N input_N_len input_P input_P_len input_Q input_Q_len input_D input_D_len input_E input_E_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-821)

  Источник: [rsa.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L353) · [rsa.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e61ac86364298276).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L25172)

  Эта function освобождает компоненты ключа RSA.

  **Форма вызова [`mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L25172):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2868)

  Источник: [rsa.c:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2865) · [rsa.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_784ab9f539691812).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L20854)

  Эта function генерирует пару ключей RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L20854):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_gen_key(input_ctx input_f_rng input_p_rng input_nbits input_exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1045)

  Источник: [rsa.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L449) · [rsa.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_11ee47934a25a9cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L24194)

  Эта function извлекает длину модуля RSA в bit.

  **Результат:** Длина модуля RSA в bit.

  **Форма вызова [`mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L24194):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_bitlen(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1024)

  Источник: [rsa.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1021) · [rsa.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_521f27be886869e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L24201)

  Эта function получает длину модуля RSA в byte.

  **Результат:** Длина модуля RSA в byte.

  **Форма вызова [`mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L24201):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_len(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1032)

  Источник: [rsa.c:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1029) · [rsa.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9276a00f80261aff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L24176)

  Эта function получает хеш-идентификатор type mbedtls_md_type_t.

  **Результат:** Хэш-идентификатор type mbedtls_md_type_t.

  **Форма вызова [`mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L24176):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_md_alg(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1016)

  Источник: [rsa.c:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1013) · [rsa.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c2705d6164da1f43).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L24183)

  Эта function извлекает режим заполнения инициализированного context RSA.

  **Результат:** RSA режим заполнения.

  **Форма вызова [`mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L24183):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_padding_mode(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1008)

  Источник: [rsa.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1005) · [rsa.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_356b179b2b52438d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L20551)

  Эта function импортирует набор основных parameter в context RSA.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L20551):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import(input_ctx input_N input_P input_Q input_D input_E)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-573)

  Источник: [rsa.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L200) · [rsa.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_81502c84ee19c76a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L20426)

  Эта function импортирует основные parameter RSA в необработанном двоичном format с прямым порядком байтов в context RSA.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L20426):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import_raw(input_ctx input_N input_N_len input_P input_P_len input_Q input_Q_len input_D input_D_len input_E input_E_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-595)

  Источник: [rsa.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L234) · [rsa.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2af0ca13be10bd65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L25178)

  Эта function инициализирует context RSA.

  **Форма вызова [`mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L25178):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-954)

  Источник: [rsa.c:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L951) · [rsa.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dfb6897d3b607f5e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20778)

  Эта function выполняет операцию RSA, а затем удаляет заполнение сообщения.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20778):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_decrypt(input_ctx input_f_rng input_p_rng input_olen input_input input_output input_output_max_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2139)

  Источник: [rsa.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L690) · [rsa.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e1d7cac41c49078).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20818)

  Эта function добавляет заполнение сообщения, а затем выполняет операцию RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20818):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_encrypt(input_ctx input_f_rng input_p_rng input_ilen input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1942)

  Источник: [rsa.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L598) · [rsa.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c1df8b61094a6245).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20499)

  Эта function выполняет общедоступную операцию RSA и проверяет дайджест сообщения.

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20499):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2797)

  Источник: [rsa.c:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2794) · [rsa.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8729aba5ad91c020).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L20648)

  Эта function выполняет операцию с private key RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L20648):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_private(input_ctx input_f_rng input_p_rng input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1476)

  Источник: [rsa.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L563) · [rsa.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e7eedb46d7479bd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L20394)

  Эта function выполняет операцию с public key RSA.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L20394):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_public(input_ctx input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1224)

  Источник: [rsa.c:1221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1221) · [rsa.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_65cd701baf36af32).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20596)

  Эта function выполняет операцию дешифрования PKCS#1 v2.1 OAEP  (RSAES-OAEP-DECRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20596):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_decrypt(input_ctx input_f_rng input_p_rng input_label input_label_len input_olen input_input input_output input_output_max_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1971)

  Источник: [rsa.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L781) · [rsa.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b930219bb984af6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20626)

  Эта function выполняет операцию шифрования PKCS#1 v2.1 OAEP  (RSAES-OAEP-ENCRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20626):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_encrypt(input_ctx input_f_rng input_p_rng input_label input_label_len input_ilen input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1816)

  Источник: [rsa.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L655) · [rsa.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L682)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51bc6bb25b0785c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20794)

  Эта function выполняет операцию расшифровки PKCS#1 v1.5 (RSAES-PKCS1-v1_5-DECRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20794):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_decrypt(input_ctx input_f_rng input_p_rng input_olen input_input input_output input_output_max_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2098)

  Источник: [rsa.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L735) · [rsa.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc88657cbdc693e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20833)

  Эта function выполняет операцию шифрования PKCS#1 v1.5 (RSAES-PKCS1-v1_5-ENCRYPT).

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L20833):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_encrypt(input_ctx input_f_rng input_p_rng input_ilen input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-1888)

  Источник: [rsa.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L628) · [rsa.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1631a6a5daef5f35).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20514)

  Эта function выполняет операцию проверки PKCS#1 v1.5 (RSASSA-PKCS1-v1_5-VERIFY).

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20514):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2730)

  Источник: [rsa.c:2727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2727) · [rsa.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c1bd5c95ff7248e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20529)

  Эта function выполняет операцию проверки PKCS#1 v2.1 PSS  (RSASSA-PSS-VERIFY).

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20529):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2702)

  Источник: [rsa.c:2699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2699) · [rsa.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1057)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e26e409df2eafab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L20475)

  Эта function выполняет операцию проверки PKCS#1 v2.1 PSS  (RSASSA-PSS-VERIFY).

  **Результат:** `0`, если операция проверки прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L20475):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify_ext(input_ctx input_md_alg input_hashlen input_hash input_mgf1_hash_id input_expected_salt_len input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2585)

  Источник: [rsa.c:2582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2582) · [rsa.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d9a47b2ac7bc6a9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11646)

  Процедура проверки RSA.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11646):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2972)

  Источник: [rsa.c:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2969) · [rsa.h:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_aaf2e9530e115465).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L20444)

  Эта function устанавливает заполнение для уже инициализированного context RSA.

  **Результат:** `0` об успехе.
  Ошибка #MBEDTLS_ERR_RSA_INVALID_PADDING:

  **Форма вызова [`mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L20444):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_set_padding(input_ctx input_padding input_hash_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-972)

  Источник: [rsa.c:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L969) · [rsa.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e03ff27511647862).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
