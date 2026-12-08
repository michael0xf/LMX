# Проверка подлинности сообщений

Проверка подлинности сообщений — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

MAC — проверяемый код подлинности сообщения, вычисленный с секретным ключом. Одна сторона получает код, другая проверяет его для тех же данных. Для большого сообщения используют последовательность init, update и final; verify выполняет проверку готового кода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-mac"></a>
## Проверка подлинности сообщений

### Общий MAC-контекст

Контекст удерживает алгоритм и ключ между последовательными частями сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `cipher_info`, `alg` | Context/`operation` хранит вычисление `mac`; `cipher_info` или PSA `alg` выбирает схему. |
| `k`, `key`, `key_len`, `keylen`, `keybits` | `key` задаёт секрет `mac`; длины в байтах относятся к байтам ключа, `keybits` — к числу битов. В PSA `key` является ID ключа. |
| `in`, `inlen`, `input`, `in_len`, `ilen`, `input_length` | Входные байты сообщения и их длина; update добавляет очередную часть. |
| `out`, `h`, `output`, `output_len`, `mac`, `mac_size`, `mac_length` | Compute/final пишет `mac`; verify читает ожидаемый `mac`. `mac_size` — ёмкость, `mac_length` — фактическая либо проверяемая длина по форме вызова. |
| `iv`, `iv_len`, `ad`, `ad_len`, `olen`, `tag_len` | Cipher_auth encrypt/decrypt получает `iv` и дополнительные аутентифицируемые данные; `output` принимает преобразованные байты вместе с tag выбранной длины. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4769)

  **Форма вызова [`crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4769):**

  ```lm2
  crypto\libsodium\crypto_auth(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_auth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-24)

  Источник: [crypto_auth.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L29) · [crypto_auth.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c0ba52ce84984f2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7287)

  **Форма вызова [`crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7287):**

  ```lm2
  crypto\libsodium\crypto_auth_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_auth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-6)

  Источник: [crypto_auth.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_26e022e0ce201d66).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7337)

  **Форма вызова [`crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7337):**

  ```lm2
  crypto\libsodium\crypto_auth_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_auth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-12)

  Источник: [crypto_auth.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f957b926af37c02a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9206)

  **Форма вызова [`crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9206):**

  ```lm2
  crypto\libsodium\crypto_auth_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_auth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-38)

  Источник: [crypto_auth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L39) · [crypto_auth.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e85cab647dfbc680).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6999)

  **Форма вызова [`crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6999):**

  ```lm2
  crypto\libsodium\crypto_auth_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_auth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-18)

  Источник: [crypto_auth.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4bb59685766adba9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3146)

  **Форма вызова [`crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3146):**

  ```lm2
  crypto\libsodium\crypto_auth_verify(input_h input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_auth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-31)

  Источник: [crypto_auth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L34) · [crypto_auth.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f6a07b9818f271c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L13002)

  Эта function реализует pseudorandom function AES-CMAC-PRF-128, определённую в RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L13002):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_cmac_prf_128(input_key input_key_len input_input input_in_len input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmac.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-387)

  Источник: [cmac.c:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cmac.c#L384) · [cmac.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ac0e16b86dc86be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17094)

  Аутентифицированное шифрование (AEAD/NIST_KW) function.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_AUTH_FAILED, если данные не являются подлинными.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17094):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_decrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cipher.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1665)

  Источник: [cipher.c:1662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cipher.c#L1662) · [cipher.h:1190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b2f92cea7a075354).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17122)

  Аутентифицированное шифрование (AEAD/NIST_KW) function.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17122):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_encrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cipher.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1614)

  Источник: [cipher.c:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cipher.c#L1611) · [cipher.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2568bde1fa3abe31).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L14630)

  Эта function вычисляет полный общий CMAC во input buffer с предоставленным ключом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L14630):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac(input_cipher_info input_key input_keylen input_input input_ilen input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmac.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-347)

  Источник: [cmac.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L170) · [cmac.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d2e7a726cbf5b01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17247)

  Эта function завершает текущую операцию CMAC и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17247):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmac.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-268)

  Источник: [cmac.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L133) · [cmac.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c189ed6174dc8454).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24574)

  Эта function запускает новую операцию CMAC с тем же ключом, что и предыдущая.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24574):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_reset(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmac.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-327)

  Источник: [cmac.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L152) · [cmac.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f06f5bab4ac9b320).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L17034)

  Эта function запускает новое вычисление CMAC, устанавливая ключ CMAC и готовясь к аутентификации входных данных. Его необходимо вызывать с инициализированным context шифрования.

  **Результат:** `0` об успехе.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L17034):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_starts(input_ctx input_key input_keybits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmac.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-156)

  Источник: [cmac.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L75) · [cmac.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9eb517507d8b4c2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16998)

  Эта function передает input buffer в текущие вычисления CMAC.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16998):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmac.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-198)

  Источник: [cmac.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L108) · [cmac.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_527e85bc2a9c7fe6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11548)

  Процедура проверки CMAC.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11548):**

  ```lm2
  crypto\mbedtls\mbedtls_cmac_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmac.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-915)

  Источник: [cmac.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L226) · [cmac.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf99d7e45cabf378).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25357)

  Прервите операцию MAC.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

  ```c
      PSA_CHECK(psa_mac_update(&op, msg2_part2, sizeof(msg2_part2)));
      PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
      print_buf("msg2", out, out_len);

  exit:
      psa_mac_abort(&op);   // needed on error, harmless on success
      psa_destroy_key(key);
      mbedtls_platform_zeroize(out, sizeof(out));

      return status;
  }

  int main(void)
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25357):**

  ```lm2
  crypto\mbedtls\psa_mac_abort(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2626)

  Источник: [crypto.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1561) · [crypto.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f82cf22b2ca924a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13772)

  Вычислите MAC (код аутентификации сообщения) сообщения.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE Не удалось получить ключ из storage.
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13772):**

  ```lm2
  crypto\mbedtls\psa_mac_compute(input_key input_alg input_input input_input_length input_mac input_mac_size input_mac_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2958)

  Источник: [crypto.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1184) · [crypto.h:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d47e92e105ed2d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23267)

  Возвращает начальное значение для object операции MAC.

  **Форма вызова [`psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23267):**

  ```lm2
  crypto\mbedtls\psa_mac_operation_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [crypto_struct.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-153)

  Источник: [crypto.h:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1311) · [crypto.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_36314240f19bb551).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L21953)

  Добавьте фрагмент сообщения в составную операцию MAC.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

  ```c
  psa_mac_operation_t op = PSA_MAC_OPERATION_INIT;
  size_t out_len = 0;

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg1_part1, sizeof(msg1_part1)));
  PSA_CHECK(psa_mac_update(&op, msg1_part2, sizeof(msg1_part2)));
  PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
  print_buf("msg1", out, out_len);

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg2_part1, sizeof(msg2_part1)));
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L21953):**

  ```lm2
  crypto\mbedtls\psa_mac_update(input_operation input_input input_input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2771)

  Источник: [crypto.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1439) · [crypto.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1593997f40b2bd65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13675)

  Рассчитайте MAC сообщения и сравните его с эталонным значением.

  **Результат:** #PSA_SUCCESS Ожидаемый MAC идентичен фактическому входному MAC.
  #PSA_ERROR_INVALID_SIGNATURE Значение MAC сообщения было успешно вычислено, но оно отличается от ожидаемого значения.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE Не удалось получить ключ из storage.
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13675):**

  ```lm2
  crypto\mbedtls\psa_mac_verify(input_key input_alg input_input input_input_length input_mac input_mac_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2985)

  Источник: [crypto.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1234) · [crypto.h:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c03a37f58005a0d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21974)

  Завершите расчет MAC сообщения и сравните его с ожидаемым значением.

  **Результат:** #PSA_SUCCESS Ожидаемый MAC идентичен фактическому MAC сообщения.
  #PSA_ERROR_INVALID_SIGNATURE MAC сообщения был рассчитан успешно, но он отличается от ожидаемого MAC.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция проверки Mac), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21974):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_finish(input_operation input_mac input_mac_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2864)

  Источник: [crypto.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1519) · [crypto.h:1557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_20e39c52d33234c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22017)

  Настройте многочастную операцию проверки MAC.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE Не удалось получить ключ из storage.
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22017):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_setup(input_operation input_key input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2764)

  Источник: [crypto.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1377) · [crypto.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b0252a0d38180575).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### HMAC

HMAC связывает ключ с выбранной хеш-функцией и поддерживает однократное или потоковое вычисление.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `ctx`, `md_info` | HMAC `state` сохраняется между init/starts, update и final/finish; `md_info` выбирает hash. HMAC-DRBG использует отдельный тип `ctx` для генерации. |
| `k`, `key`, `keylen`, `in`, `inlen`, `input`, `ilen` | HMAC получает ключ и байты сообщения с длинами; keygen заполняет ключ. |
| `out`, `h`, `output`, `out_len`, `output_len` | HMAC final пишет MAC, verify читает `h`. DRBG random пишет запрошенное число случайных байтов в `output`. |
| `f_entropy`, `p_entropy`, `p_rng`, `additional`, `add_len`, `custom`, `len`, `data`, `data_len` | DRBG получает entropy callback с состоянием, необязательные дополнительные данные, буферы персонализации и seed. |
| `resistance`, `interval`, `path`, `verbose` | Prediction `resistance` выбирает reseed перед генерацией; `interval` — число запросов до reseed. `path` выбирает файл seed, `verbose` включает вывод результатов самопроверки. |
| `oid`, `md_hmac` | `oid` — входной ASN.1 OID HMAC; `md_hmac` получает идентификатор соответствующего алгоритма хеширования. |

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4779)

  **Форма вызова [`crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4779):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha256.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-101)

  Источник: [crypto_auth_hmacsha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L24) · [auth_hmacsha256.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_15608a5ff450979b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7292)

  **Форма вызова [`crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7292):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-14)

  Источник: [crypto_auth_hmacsha256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bb479689fe7f751f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3316)

  **Форма вызова [`crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3316):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-86)

  Источник: [crypto_auth_hmacsha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L58) · [auth_hmacsha256.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8eefc3d4e6e8e138).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3288)

  **Форма вызова [`crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3288):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_init(input_state input_key input_keylen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha256.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-38)

  Источник: [crypto_auth_hmacsha256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L47) · [auth_hmacsha256.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c57e05a076ff78e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7297)

  **Форма вызова [`crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7297):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-20)

  Источник: [crypto_auth_hmacsha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e083b2c7e1c12b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9226)

  **Форма вызова [`crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9226):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-32)

  Источник: [crypto_auth_hmacsha256.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L63) · [auth_hmacsha256.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_af1b42114e9ab769).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7302)

  **Форма вызова [`crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7302):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-26)

  Источник: [crypto_auth_hmacsha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96b912fbd8710d7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3303)

  **Форма вызова [`crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3303):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha256.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-77)

  Источник: [crypto_auth_hmacsha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L52) · [auth_hmacsha256.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_af8d29ede30e8ba5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3117)

  **Форма вызова [`crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3117):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_verify(input_h input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha256.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-114)

  Источник: [crypto_auth_hmacsha256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L30) · [auth_hmacsha256.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d46596dc5f5c23c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4789)

  **Форма вызова [`crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4789):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-101)

  Источник: [crypto_auth_hmacsha512.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L24) · [auth_hmacsha512.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_194eab06bed6c0fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4799)

  **Форма вызова [`crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4799):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512256.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-69)

  Источник: [crypto_auth_hmacsha512256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L24) · [auth_hmacsha512256.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_154adb4b3bae77f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7307)

  **Форма вызова [`crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7307):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha512256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-14)

  Источник: [crypto_auth_hmacsha512256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_91dbbb81c5de9ef4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3360)

  **Форма вызова [`crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3360):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512256.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-56)

  Источник: [crypto_auth_hmacsha512256.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L54) · [auth_hmacsha512256.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d4274a469239859c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3331)

  **Форма вызова [`crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3331):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_init(input_state input_key input_keylen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512256.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-39)

  Источник: [crypto_auth_hmacsha512256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L44) · [auth_hmacsha512256.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8eaaff07c0867f23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7312)

  **Форма вызова [`crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7312):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha512256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-20)

  Источник: [crypto_auth_hmacsha512256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_035a9201a5bde98b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9246)

  **Форма вызова [`crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9246):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-32)

  Источник: [crypto_auth_hmacsha512256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L58) · [auth_hmacsha512256.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b8db7c5fdf895ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7317)

  **Форма вызова [`crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7317):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha512256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-26)

  Источник: [crypto_auth_hmacsha512256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_24b60472dcd94627).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3346)

  **Форма вызова [`crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3346):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512256.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-47)

  Источник: [crypto_auth_hmacsha512256.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L49) · [auth_hmacsha512256.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6d401919d355cdf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3127)

  **Форма вызова [`crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3127):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_verify(input_h input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512256.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-83)

  Источник: [crypto_auth_hmacsha512256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L30) · [auth_hmacsha512256.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec45865cab411620).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7322)

  **Форма вызова [`crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7322):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha512.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-14)

  Источник: [crypto_auth_hmacsha512.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a8f4657e08dbc7f9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3403)

  **Форма вызова [`crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3403):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-86)

  Источник: [crypto_auth_hmacsha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L57) · [auth_hmacsha512.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a896eb390c4b60af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3375)

  **Форма вызова [`crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3375):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_init(input_state input_key input_keylen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-38)

  Источник: [crypto_auth_hmacsha512.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L47) · [auth_hmacsha512.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f4e15ae7dbe53b0c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7327)

  **Форма вызова [`crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7327):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha512.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-20)

  Источник: [crypto_auth_hmacsha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_710cae41e80c3892).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9266)

  **Форма вызова [`crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9266):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-32)

  Источник: [crypto_auth_hmacsha512.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L61) · [auth_hmacsha512.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0cf75ed2c27946a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7332)

  **Форма вызова [`crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7332):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [auth_hmacsha512.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-26)

  Источник: [crypto_auth_hmacsha512.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f57a9f719c7bf6bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3390)

  **Форма вызова [`crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3390):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-77)

  Источник: [crypto_auth_hmacsha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L52) · [auth_hmacsha512.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ccfb3e0fc234ed0f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3137)

  **Форма вызова [`crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3137):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_verify(input_h input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [auth_hmacsha512.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-114)

  Источник: [crypto_auth_hmacsha512.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L30) · [auth_hmacsha512.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5854a33ab64cf428).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L24863)

  Эта function сбрасывает context HMAC_DRBG в состояние сразу после первоначального вызова mbedtls_hmac_drbg_init().

  **Форма вызова [`mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L24863):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-408)

  Источник: [hmac_drbg.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L380) · [hmac_drbg.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_642521a4a248e004).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L24869)

  HMAC_DRBG Инициализация context.

  **Форма вызова [`mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L24869):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-33)

  Источник: [hmac_drbg.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L30) · [hmac_drbg.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9acee963d3abc690).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L14221)

  out_len > #MBEDTLS_HMAC_DRBG_MAX_REQUEST.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов источника энтропии не удался.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG, если

  **Форма вызова [`mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L14221):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random(input_p_rng input_output input_out_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-382)

  Источник: [hmac_drbg.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L379) · [hmac_drbg.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_11ee9e8f76f7bb68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L14292)

  Эта function обновляет instance HMAC_DRBG дополнительными данными и использует их для генерации случайных данных.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов источника энтропии не удался.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG, если
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG, если

  **Форма вызова [`mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L14292):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random_with_add(input_p_rng input_output input_output_len input_additional input_add_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-306)

  Источник: [hmac_drbg.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L302) · [hmac_drbg.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7b10f9e2222587a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L18954)

  Эта function повторно заполняет context HMAC_DRBG, то есть извлекает данные из источника энтропии.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов function энтропии завершился неудачно.

  **Форма вызова [`mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L18954):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_reseed(input_ctx input_additional input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-210)

  Источник: [hmac_drbg.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L207) · [hmac_drbg.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6672c5538fe5ed9a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L19024)

  context p_entropy, buffer для заполнения и длина buffer. f_entropy всегда вызывается с длиной, меньшей или равной энтропийной длине.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если `md_info` недействителен.
  #MBEDTLS_ERR_MD_ALLOC_FAILED, если не хватило memory для выделения контекстных данных.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов `f_entropy` не удался.

  **Форма вызова [`mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L19024):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed(input_ctx input_md_info input_f_entropy input_p_entropy input_custom input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-222)

  Источник: [hmac_drbg.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L216) · [hmac_drbg.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52d7173a2eee6814).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18996)

  Упрощенная инициализация HMAC_DRBG (для использования с детерминированным ECDSA)

  **Результат:** `0` в случае успеха. или
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если `md_info` недействителен.
  #MBEDTLS_ERR_MD_ALLOC_FAILED, если не хватило memory для выделения контекстных данных.

  **Форма вызова [`mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18996):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed_buf(input_ctx input_md_info input_data input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-97)

  Источник: [hmac_drbg.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L94) · [hmac_drbg.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_622c34d0b93c5147).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11590)

  Процедура проверки HMAC_DRBG.

  **Результат:** `0` в случае успеха.
  `1`, если тест не пройден.

  **Форма вызова [`mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11590):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [hmac_drbg.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-503) · [hmac_drbg.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-568)

  Источник: [hmac_drbg.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L421) · [hmac_drbg.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d7c399fec9194fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L19036)

  Эта function устанавливает количество энтропии, захватываемой каждым начальным или повторным начальным числом.

  **Форма вызова [`mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L19036):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_entropy_len(input_ctx input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-289)

  Источник: [hmac_drbg.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L286) · [hmac_drbg.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02abfda5a54db2d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L18977)

  Эта function включает или выключает сопротивление прогнозированию. Значение по умолчанию выключено.

  **Форма вызова [`mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L18977):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_prediction_resistance(input_ctx input_resistance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-280)

  Источник: [hmac_drbg.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L277) · [hmac_drbg.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf65ad5013bf240c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L18966)

  Установите интервал повторного заполнения.

  **Форма вызова [`mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L18966):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_reseed_interval(input_ctx input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-297)

  Источник: [hmac_drbg.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L294) · [hmac_drbg.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c89cea180accd91d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L18935)

  Эта function обновляет состояние context HMAC_DRBG.

  **Результат:** `0` в случае успеха или ошибки базового вычисления хэша.

  **Форма вызова [`mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L18935):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update(input_ctx input_additional input_add_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-43)

  Источник: [hmac_drbg.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L40) · [hmac_drbg.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a3bc0eac37987444).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18909)

  Эта function читает и обновляет исходный файл. К этому instance добавляется начальное число.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR при ошибке файла.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED при ошибке повторного заполнения.
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG, если существующий исходный файл слишком велик.

  **Форма вызова [`mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18909):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update_seed_file(input_ctx input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-457)

  Источник: [hmac_drbg.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L402) · [hmac_drbg.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_85b8bc38cef8c5fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18918)

  Эта function записывает исходный файл.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR при ошибке файла.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED при ошибке повторного заполнения.

  **Форма вызова [`mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18918):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_write_seed_file(input_ctx input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hmac_drbg.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-426)

  Источник: [hmac_drbg.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L389) · [hmac_drbg.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8f65459252632033).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L15029)

  Эта function вычисляет полный общий HMAC во input buffer с предоставленным ключом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L15029):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac(input_md_info input_key input_keylen input_input input_ilen input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [md.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1072)

  Источник: [md.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L495) · [md.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e22a7d0ca1d07b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19297)

  Эта function завершает операцию HMAC и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Фрагмент исходного примера:**

  ```c
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19297):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [md.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1026)

  Источник: [md.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L456) · [md.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9ee75deb1aa92996).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24940)

  Эта function подготавливает аутентификацию нового сообщения с тем же ключом, что и предыдущая операция HMAC.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Фрагмент исходного примера:**

  ```c
      CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg1", out, mbedtls_md_get_size(info));

      /* compute HMAC(key, msg2_part1 | msg2_part2) */
      CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg2", out, mbedtls_md_get_size(info));

  exit:
      mbedtls_md_free(&ctx);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24940):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_reset(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [md.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1055)

  Источник: [md.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L477) · [md.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dd67acf25fc10d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19215)

  Эта function устанавливает ключ HMAC и готовится к аутентификации нового сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Фрагмент исходного примера:**

  ```c

  /* prepare context and load key */
  // the last argument to setup is 1 to enable HMAC (not just hashing)
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19215):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_starts(input_ctx input_key input_keylen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [md.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-969)

  Источник: [md.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L411) · [md.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f11d89508e881d6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L19191)

  Эта function передает input buffer в текущие вычисления HMAC.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Фрагмент исходного примера:**

  ```c
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L19191):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [md.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1017)

  Источник: [md.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L433) · [md.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_38720656d901e7d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14546)

  Перевести алгоритм hmac OID в md_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14546):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_hmac(input_oid input_md_hmac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-879) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L643) · [oid.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c070e91e68a2af3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Poly1305 и одноразовые коды

Создание кода и его проверка используют ключ и точную последовательность байтов сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `key` | Poly1305 получает 32-байтовый одноразовый ключ; один такой ключ относится к одному сообщению. |
| `in`, `inlen`, `message`, `message_size`, `input`, `ilen` | Байты сообщения и их длина; update добавляет очередную часть того же сообщения. |
| `out`, `h`, `mac` | Результат Poly1305 — 16 байтов. Final/finish пишет `mac`, verify читает ожидаемый `h`. |
| `state`, `ctx`, `verbose` | Состояние хранит обработанные части до завершения; `verbose` включает вывод результатов самопроверки. |

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4809)

  **Форма вызова [`crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4809):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_onetimeauth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-24)

  Источник: [crypto_onetimeauth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L34) · [crypto_onetimeauth.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e0a08d902c238b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7991)

  **Форма вызова [`crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7991):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_onetimeauth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-12)

  Источник: [crypto_onetimeauth.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0a742400fb68cc48).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3794)

  **Форма вызова [`crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3794):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_onetimeauth.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-55)

  Источник: [crypto_onetimeauth.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L54) · [crypto_onetimeauth.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_32d7ceed00ce6a7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3767)

  **Форма вызова [`crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3767):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_init(input_state input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_onetimeauth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-38)

  Источник: [crypto_onetimeauth.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L44) · [crypto_onetimeauth.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d6461aa8bc98b8aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7996)

  **Форма вызова [`crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7996):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_onetimeauth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-18)

  Источник: [crypto_onetimeauth.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_31b504a35716f19b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9627)

  **Форма вызова [`crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9627):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_onetimeauth.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-68)

  Источник: [crypto_onetimeauth.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L58) · [crypto_onetimeauth.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_70e827b411095391).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4819)

  **Форма вызова [`crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4819):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [onetimeauth_poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-18)

  Источник: [crypto_onetimeauth_poly1305.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L35) · [onetimeauth_poly1305.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6fba656353272e5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8001)

  **Форма вызова [`crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8001):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [onetimeauth_poly1305.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-56)

  Источник: [crypto_onetimeauth_poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ac714b5a1391fe1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3753)

  **Форма вызова [`crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3753):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [onetimeauth_poly1305.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-49)

  Источник: [crypto_onetimeauth_poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L60) · [onetimeauth_poly1305.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5a32bbdb92e5f34a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3724)

  **Форма вызова [`crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3724):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_init(input_state input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [onetimeauth_poly1305.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-34)

  Источник: [crypto_onetimeauth_poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L49) · [onetimeauth_poly1305.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_33704822936188a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8006)

  **Форма вызова [`crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8006):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [onetimeauth_poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-62)

  Источник: [crypto_onetimeauth_poly1305.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_46921b4e2afd74a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9647)

  **Форма вызова [`crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9647):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [onetimeauth_poly1305.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-74)

  Источник: [crypto_onetimeauth_poly1305.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L65) · [onetimeauth_poly1305.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_25cf44e617415305).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8011)

  **Форма вызова [`crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8011):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [onetimeauth_poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-68)

  Источник: [crypto_onetimeauth_poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a10a8278da76c41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3739)

  **Форма вызова [`crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3739):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [onetimeauth_poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-41)

  Источник: [crypto_onetimeauth_poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L54) · [onetimeauth_poly1305.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a68eb2f1f134d535).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3156)

  **Форма вызова [`crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3156):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_verify(input_h input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [onetimeauth_poly1305.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-25)

  Источник: [crypto_onetimeauth_poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L42) · [onetimeauth_poly1305.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55b5aa61e2facc05).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7034)

  **Форма вызова [`crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7034):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_onetimeauth.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-63)

  Источник: [crypto_onetimeauth.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96d99ddd863829df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8016)

  **Форма вызова [`crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8016):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_onetimeauth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-6)

  Источник: [crypto_onetimeauth.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7552414123145dd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3781)

  **Форма вызова [`crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3781):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_onetimeauth.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-46)

  Источник: [crypto_onetimeauth.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L48) · [crypto_onetimeauth.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_19ad26f4909f76bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3166)

  **Форма вызова [`crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3166):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_verify(input_h input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_onetimeauth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-31)

  Источник: [crypto_onetimeauth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L39) · [crypto_onetimeauth.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0d7a4634071b7538).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L27666)

  Поли 1305 ---------

  **Форма вызова [`crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L27666):**

  ```lm2
  crypto\monocypher\crypto_poly1305(input_mac input_message input_message_size input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-443)

  Источник: [monocypher.h:276](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L276) · [monocypher.h:284](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_e42d998e7a39d1a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)

- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L27368)

  **Форма вызова [`crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L27368):**

  ```lm2
  crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-414)

  Источник: [monocypher.h:302](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_3d051ae3f26dc6ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L27344)

  **Форма вызова [`crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L27344):**

  ```lm2
  crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-367)

  Источник: [monocypher.h:299](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b62de33bdd3f09f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L27357)

  **Форма вызова [`crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L27357):**

  ```lm2
  crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-378)

  Источник: [monocypher.h:300](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_1d5b01688ef6eb2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_poly1305_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20294)

  Эта function генерирует код аутентификации сообщения Poly1305 (MAC).

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20294):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_finish(input_ctx input_mac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [poly1305.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-326)

  Источник: [poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L116) · [poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_eef6f051b9d161c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L25107)

  Эта function освобождает и очищает указанный context Poly1305.

  **Форма вызова [`mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L25107):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [poly1305.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-233)

  Источник: [poly1305.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L68) · [poly1305.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c40006b117257cf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L25113)

  Эта function инициализирует указанный context Poly1305.

  **Форма вызова [`mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L25113):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [poly1305.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-228)

  Источник: [poly1305.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L51) · [poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16f372a2e768825b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12980)

  Эта function вычисляет Poly1305 MAC input buffer с предоставленным ключом.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12980):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_mac(input_key input_input input_ilen input_mac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [poly1305.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-349)

  Источник: [poly1305.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L131) · [poly1305.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d2b29457685d772b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11632)

  Процедура проверки Poly1305.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11632):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [poly1305.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-459)

  Источник: [poly1305.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L155) · [poly1305.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0595337b25e050f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L20261)

  Эта function устанавливает одноразовый ключ аутентификации.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L20261):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_starts(input_ctx input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-242)

  Источник: [poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L78) · [poly1305.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ebfd5a517c50cc22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L20278)

  Эта function передает input buffer в текущие вычисления Poly1305.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L20278):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [poly1305.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-270)

  Источник: [poly1305.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L94) · [poly1305.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90682d3302d605bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
