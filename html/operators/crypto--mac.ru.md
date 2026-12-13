# Проверка подлинности сообщений

Проверка подлинности сообщений — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

MAC — проверяемый код подлинности сообщения, вычисленный с секретным ключом. Одна сторона получает код, другая проверяет его для тех же данных. Для большого сообщения используют последовательность init, update и final; verify выполняет проверку готового кода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26165) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4437)

  **Форма вызова [`crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4437):**

  ```lm2
  crypto\libsodium\crypto_auth(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [crypto_auth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-24)

  Источник: [crypto_auth.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4426) · [crypto_auth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c0ba52ce84984f2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6951)

  **Форма вызова [`crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6951):**

  ```lm2
  crypto\libsodium\crypto_auth_bytes()
  ```

  **Реализация C:** [crypto_auth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-6)

  Источник: [crypto_auth.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_26e022e0ce201d66).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7001)

  **Форма вызова [`crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7001):**

  ```lm2
  crypto\libsodium\crypto_auth_keybytes()
  ```

  **Реализация C:** [crypto_auth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-12)

  Источник: [crypto_auth.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=ru#line-22) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f957b926af37c02a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8801)

  **Форма вызова [`crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8801):**

  ```lm2
  crypto\libsodium\crypto_auth_keygen(input_k)
  ```

  **Реализация C:** [crypto_auth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-38)

  Источник: [crypto_auth.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:8796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8796) · [crypto_auth.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e85cab647dfbc680).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6663)

  **Форма вызова [`crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6663):**

  ```lm2
  crypto\libsodium\crypto_auth_primitive()
  ```

  **Реализация C:** [crypto_auth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-18)

  Источник: [crypto_auth.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4bb59685766adba9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2833)

  **Форма вызова [`crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2833):**

  ```lm2
  crypto\libsodium\crypto_auth_verify(input_h input_in input_inlen input_k)
  ```

  **Реализация C:** [crypto_auth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-31)

  Источник: [crypto_auth.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2792) · [crypto_auth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f6a07b9818f271c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L12042)

  Эта function реализует pseudorandom function AES-CMAC-PRF-128, определённую в RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L12042):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_cmac_prf_128(input_key input_key_len input_input input_in_len input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализация AES-CMAC-PRF-128 , определенного в RFC 4615.

  </details>

  **Реализация C:** [cmac.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-387)

  Источник: [cmac.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-384) · [cmac.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-203) · [Адаптер LMX: crypto.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ac0e16b86dc86be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16117)

  Аутентифицированное шифрование (AEAD/NIST_KW) function.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_AUTH_FAILED, если данные не являются подлинными.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16117):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_decrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `ilen` равен `0.`

  Пакетно-ориентированное дешифрование для публичной function AEAD/NIST_KW: .

  Примечание. Если данные не являются аутентичными, output buffer обнуляется, чтобы предотвратить использование неаутентичного открытого текста, что делает этот интерфейс более безопасным.

  примечание: для режимов AEAD тег должен быть добавлен к зашифрованному тексту, поскольку RFC 5116.
  (NIST_KW  не имеет отдельного тега.)

  </details>

  **Реализация C:** [cipher.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1665)

  Источник: [cipher.c:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1662) · [cipher.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1190) · [Адаптер LMX: crypto.lm2:16079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b2f92cea7a075354).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16145)

  Аутентифицированное шифрование (AEAD/NIST_KW) function.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16145):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_encrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `ilen` равен `0.`, ilen + 15 всегда является безопасным значением.

  Пакетно-ориентированное шифрование для публичной function AEAD/NIST_KW: .

  примечание: для режимов AEAD тег будет добавлен к зашифрованному тексту, как рекомендовано RFC 5116.
  (NIST_KW , не имеет отдельного тега.)

  </details>

  **Реализация C:** [cipher.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1614)

  Источник: [cipher.c:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1611) · [cipher.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1139) · [Адаптер LMX: crypto.lm2:16079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2568bde1fa3abe31).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L13668)

  Эта function вычисляет полный общий CMAC во input buffer с предоставленным ключом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L13668):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac(input_cipher_info input_key input_keylen input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат CMAC рассчитывается как вывод = общий CMAC (ключ cmac, input buffer).

  Примечание. Если реализация CMAC предоставляется альтернативной реализацией (через #MBEDTLS_CMAC_ALT), некоторые шифры могут не поддерживаться этой реализацией и, таким образом, возвращать ошибку. Альтернативные реализации должны поддерживать AES-128  и AES-256,  и могут поддерживать AES-192  и 3DES.

  </details>

  **Реализация C:** [cmac.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-347)

  Источник: [cmac.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-170) · [Адаптер LMX: crypto.lm2:13651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13651) · [cmac.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-197) · [Адаптер LMX: crypto.lm2:13651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d2e7a726cbf5b01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16270)

  Эта function завершает текущую операцию CMAC и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16270):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  За ним должна следовать либо mbedtls_cipher_cmac_reset(), которая запускает другую операцию CMAC с тем же ключом, либо mbedtls_cipher_free(), которая очищает context шифрования.

  </details>

  **Реализация C:** [cmac.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-268)

  Источник: [cmac.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-133) · [Адаптер LMX: crypto.lm2:16261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16261) · [cmac.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:16261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c189ed6174dc8454).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23658)

  Эта function запускает новую операцию CMAC с тем же ключом, что и предыдущая.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23658):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_reset(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать после завершения предыдущей операции CMAC с помощью mbedtls_cipher_cmac_finish().
  После вызова этой function вызовите mbedtls_cipher_cmac_update(), чтобы предоставить новую операцию CMAC с данными.

  </details>

  **Реализация C:** [cmac.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-327)

  Источник: [cmac.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-152) · [Адаптер LMX: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23651) · [cmac.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-168) · [Адаптер LMX: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f06f5bab4ac9b320).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16057)

  Эта function запускает новое вычисление CMAC, устанавливая ключ CMAC и готовясь к аутентификации входных данных. Его необходимо вызывать с инициализированным context шифрования.

  **Результат:** `0` об успехе.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16057):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_starts(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После завершения этой function данные можно передать в вычисление CMAC, вызвав mbedtls_cipher_cmac_update().

  Чтобы начать вычисление CMAC с использованием того же ключа, что и предыдущее вычисление CMAC, используйте mbedtls_cipher_cmac_finish().

  Примечание. Если реализация CMAC предоставляется альтернативной реализацией (через #MBEDTLS_CMAC_ALT), некоторые шифры могут не поддерживаться этой реализацией и, таким образом, возвращать ошибку. Альтернативные реализации должны поддерживать AES-128  и AES-256,  и могут поддерживать AES-192  и 3DES.

  </details>

  **Реализация C:** [cmac.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-156)

  Источник: [cmac.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-75) · [Адаптер LMX: crypto.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16043) · [cmac.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-105) · [Адаптер LMX: crypto.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16043)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9eb517507d8b4c2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16021)

  Эта function передает input buffer в текущие вычисления CMAC.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если проверка parameter не удалась.

  **Форма вызова [`mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16021):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисление CMAC должно быть предварительно запущено вызовом mbedtls_cipher_cmac_starts() или mbedtls_cipher_cmac_reset().

  Вызовите эту function столько раз, сколько необходимо для ввода данных для аутентификации.
  После ввода всех необходимых данных вызовите mbedtls_cipher_cmac_finish(), чтобы получить результат операции CMAC.

  </details>

  **Реализация C:** [cmac.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-198)

  Источник: [cmac.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-108) · [Адаптер LMX: crypto.lm2:16010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16010) · [cmac.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:16010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16010)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_527e85bc2a9c7fe6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312)

  Процедура проверки CMAC.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312):**

  ```lm2
  crypto\mbedtls\mbedtls_cmac_self_test(input_verbose)
  ```

  <a id="worked-capi_cf99d7e45cabf378"></a>
  **Пример на LMX · `mbedtls_cmac_self_test`**

  Проверим `CMAC` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_cmac_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если подпрограммы CMAC предоставляются альтернативной реализацией (т. е. определен #MBEDTLS_CMAC_ALT), процедура проверки завершится успешно, даже если реализация не поддерживает менее широко используемые примитивы AES-192  или 3DES.
  Для самотестирования требуется поддержка как минимум AES-128  и AES-256  базовой реализацией.

  </details>

  **Реализация C:** [cmac.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=ru#line-915)

  Источник: [cmac.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-226) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263) · [cmac.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=ru#line-239) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf99d7e45cabf378).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24444)

  Прервите операцию MAC.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24444):**

  ```lm2
  crypto\mbedtls\psa_mac_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_mac_sign_setup() или psa_mac_verify_setup().

  Вы можете вызвать эту function в любое время после инициализации object операции одним из method, описанных в #psa_mac_operation_t.

  В частности, вызов psa_mac_abort() после завершения операции вызовом psa_mac_abort(), psa_mac_sign_finish()  или psa_mac_verify_finish() безопасен и не имеет никакого эффекта.

  </details>

  **Реализация C:** [psa_crypto.c:2626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2626)

  Источник: [crypto.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1561) · [Адаптер LMX: crypto.lm2:24434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24434) · [crypto.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1586) · [Адаптер LMX: crypto.lm2:24434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24434)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f82cf22b2ca924a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12810)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12810):**

  ```lm2
  crypto\mbedtls\psa_mac_compute(input_key input_alg input_input input_input_length input_mac input_mac_size input_mac_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом MAC.
  mac_size слишком мал.

  Примечание. Чтобы проверить MAC сообщения на соответствие ожидаемому значению, вместо этого используйте psa_mac_verify().
  Помните, что сравнение данных целостности или подлинности, таких как значения MAC, с такой function, как `memcmp`, рискованно, поскольку время, затраченное на сравнение, может привести к утечке информации о значении MAC, что может позволить злоумышленнику угадать действительный MAC и тем самым обойти меры безопасности.

  </details>

  **Реализация C:** [psa_crypto.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2958)

  Источник: [crypto.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1184) · [Адаптер LMX: crypto.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12783) · [crypto.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1226) · [Адаптер LMX: crypto.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12783)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d47e92e105ed2d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22252)

  Возвращает начальное значение для object операции MAC.

  **Форма вызова [`psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22252):**

  ```lm2
  crypto\mbedtls\psa_mac_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-153) · [Адаптер LMX: crypto.lm2:22246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22246)

  Источник: [crypto.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1311) · [Адаптер LMX: crypto.lm2:22246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22246) · [crypto.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1313) · [Адаптер LMX: crypto.lm2:22246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_36314240f19bb551).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L20947)

  Добавьте фрагмент сообщения в составную операцию MAC.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L20947):**

  ```lm2
  crypto\mbedtls\psa_mac_update(input_operation input_input input_input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_mac_sign_setup() или psa_mac_verify_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_mac_abort().

  </details>

  **Реализация C:** [psa_crypto.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2771)

  Источник: [crypto.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1439) · [Адаптер LMX: crypto.lm2:20932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20932) · [crypto.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1465) · [Адаптер LMX: crypto.lm2:20932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1593997f40b2bd65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L12713)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L12713):**

  ```lm2
  crypto\mbedtls\psa_mac_verify(input_key input_alg input_input input_input_length input_mac input_mac_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом MAC.

  </details>

  **Реализация C:** [psa_crypto.c:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2985)

  Источник: [crypto.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1234) · [Адаптер LMX: crypto.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12687) · [crypto.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1267) · [Адаптер LMX: crypto.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12687)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c03a37f58005a0d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20968)

  Завершите расчет MAC сообщения и сравните его с ожидаемым значением.

  **Результат:** #PSA_SUCCESS Ожидаемый MAC идентичен фактическому MAC сообщения.
  #PSA_ERROR_INVALID_SIGNATURE MAC сообщения был рассчитан успешно, но он отличается от ожидаемого MAC.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция проверки Mac), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20968):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_finish(input_operation input_mac input_mac_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_mac_verify_setup() перед вызовом этой function.
  Эта function вычисляет MAC сообщения, сформированного путем объединения входных данных, переданных предыдущим вызовам psa_mac_update(). Затем он сравнивает вычисленное значение MAC с ожидаемым значением MAC, переданным в качестве parameter этой function.

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_mac_abort().

  Примечание. Реализации должны приложить все усилия, чтобы гарантировать, что сравнение между фактическим MAC и ожидаемым MAC выполняется за постоянное время.

  </details>

  **Реализация C:** [psa_crypto.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2864)

  Источник: [crypto.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1519) · [Адаптер LMX: crypto.lm2:20951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20951) · [crypto.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1557) · [Адаптер LMX: crypto.lm2:20951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_20e39c52d33234c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21011)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21011):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает проверку MAC (кода аутентификации сообщения) байтовой string на соответствие ожидаемому значению.

  Последовательность операций по проверке MAC следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализируйте object операции одним из method, описанных в документации для #psa_mac_operation_t, например. #PSA_MAC_OPERATION_INIT.
  -# Вызовите psa_mac_verify_setup(), чтобы указать алгоритм и ключ.
  -# Вызовите psa_mac_update() ноль, один или несколько раз, каждый раз передавая фрагмент сообщения. Вычисленный MAC представляет собой MAC объединения этих сообщений по порядку.
  -# В конце сообщения вызовите psa_mac_verify_finish(), чтобы завершить вычисление фактического MAC сообщения и сверить его с ожидаемым значением.

  Если ошибка возникает на любом этапе после вызова psa_mac_verify_setup(), операцию необходимо будет сбросить вызовом psa_mac_abort(). Приложение может вызвать psa_mac_abort() в любое время после инициализации операции.

  После успешного вызова psa_mac_verify_setup() приложение должно в конечном итоге завершить операцию одним из следующих method:
  - Успешный вызов psa_mac_verify_finish().
  - Вызов psa_mac_abort().

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом MAC.

  </details>

  **Реализация C:** [psa_crypto.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2764)

  Источник: [crypto.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1377) · [Адаптер LMX: crypto.lm2:20973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20973) · [crypto.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1435) · [Адаптер LMX: crypto.lm2:20973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20973)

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

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4447)

  **Форма вызова [`crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4447):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [auth_hmacsha256.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-101)

  Источник: [crypto_auth_hmacsha256.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4426) · [auth_hmacsha256.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_15608a5ff450979b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6956)

  **Форма вызова [`crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6956):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_bytes()
  ```

  **Реализация C:** [auth_hmacsha256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-14)

  Источник: [crypto_auth_hmacsha256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bb479689fe7f751f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2999)

  **Форма вызова [`crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2999):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_final(input_state input_out)
  ```

  **Реализация C:** [auth_hmacsha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-86)

  Источник: [crypto_auth_hmacsha256.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:2991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2991) · [auth_hmacsha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8eefc3d4e6e8e138).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L2971)

  **Форма вызова [`crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L2971):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_init(input_state input_key input_keylen)
  ```

  **Реализация C:** [auth_hmacsha256.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-38)

  Источник: [crypto_auth_hmacsha256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:2961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2961) · [auth_hmacsha256.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c57e05a076ff78e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6961)

  **Форма вызова [`crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6961):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keybytes()
  ```

  **Реализация C:** [auth_hmacsha256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-20)

  Источник: [crypto_auth_hmacsha256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e083b2c7e1c12b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8811)

  **Форма вызова [`crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8811):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keygen(input_k)
  ```

  **Реализация C:** [auth_hmacsha256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-32)

  Источник: [crypto_auth_hmacsha256.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:8806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8806) · [auth_hmacsha256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_af1b42114e9ab769).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6966)

  **Форма вызова [`crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6966):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_statebytes()
  ```

  **Реализация C:** [auth_hmacsha256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-26)

  Источник: [crypto_auth_hmacsha256.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96b912fbd8710d7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2986)

  **Форма вызова [`crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2986):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [auth_hmacsha256.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-77)

  Источник: [crypto_auth_hmacsha256.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2976) · [auth_hmacsha256.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_af8d29ede30e8ba5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2804)

  **Форма вызова [`crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2804):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_verify(input_h input_in input_inlen input_k)
  ```

  **Реализация C:** [auth_hmacsha256.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-114)

  Источник: [crypto_auth_hmacsha256.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2792) · [auth_hmacsha256.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d46596dc5f5c23c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4457)

  **Форма вызова [`crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4457):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [auth_hmacsha512.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-101)

  Источник: [crypto_auth_hmacsha512.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4426) · [auth_hmacsha512.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_194eab06bed6c0fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4467)

  **Форма вызова [`crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4467):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [auth_hmacsha512256.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-69)

  Источник: [crypto_auth_hmacsha512256.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4426) · [auth_hmacsha512256.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_154adb4b3bae77f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6971)

  **Форма вызова [`crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6971):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_bytes()
  ```

  **Реализация C:** [auth_hmacsha512256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-14)

  Источник: [crypto_auth_hmacsha512256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_91dbbb81c5de9ef4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3043)

  **Форма вызова [`crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3043):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_final(input_state input_out)
  ```

  **Реализация C:** [auth_hmacsha512256.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-56)

  Источник: [crypto_auth_hmacsha512256.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:3034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3034) · [auth_hmacsha512256.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d4274a469239859c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3014)

  **Форма вызова [`crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3014):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_init(input_state input_key input_keylen)
  ```

  **Реализация C:** [auth_hmacsha512256.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-39)

  Источник: [crypto_auth_hmacsha512256.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3004) · [auth_hmacsha512256.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8eaaff07c0867f23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6976)

  **Форма вызова [`crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6976):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keybytes()
  ```

  **Реализация C:** [auth_hmacsha512256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-20)

  Источник: [crypto_auth_hmacsha512256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_035a9201a5bde98b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8821)

  **Форма вызова [`crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8821):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keygen(input_k)
  ```

  **Реализация C:** [auth_hmacsha512256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-32)

  Источник: [crypto_auth_hmacsha512256.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8816) · [auth_hmacsha512256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b8db7c5fdf895ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6981)

  **Форма вызова [`crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6981):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_statebytes()
  ```

  **Реализация C:** [auth_hmacsha512256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-26)

  Источник: [crypto_auth_hmacsha512256.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_24b60472dcd94627).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3029)

  **Форма вызова [`crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3029):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [auth_hmacsha512256.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-47)

  Источник: [crypto_auth_hmacsha512256.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:3019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3019) · [auth_hmacsha512256.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6d401919d355cdf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2814)

  **Форма вызова [`crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2814):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_verify(input_h input_in input_inlen input_k)
  ```

  **Реализация C:** [auth_hmacsha512256.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-83)

  Источник: [crypto_auth_hmacsha512256.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2792) · [auth_hmacsha512256.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec45865cab411620).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6986)

  **Форма вызова [`crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6986):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_bytes()
  ```

  **Реализация C:** [auth_hmacsha512.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-14)

  Источник: [crypto_auth_hmacsha512.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a8f4657e08dbc7f9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3086)

  **Форма вызова [`crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3086):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_final(input_state input_out)
  ```

  **Реализация C:** [auth_hmacsha512.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-86)

  Источник: [crypto_auth_hmacsha512.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-57) · [Адаптер LMX: crypto.lm2:3078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3078) · [auth_hmacsha512.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a896eb390c4b60af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3058)

  **Форма вызова [`crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3058):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_init(input_state input_key input_keylen)
  ```

  **Реализация C:** [auth_hmacsha512.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-38)

  Источник: [crypto_auth_hmacsha512.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:3048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3048) · [auth_hmacsha512.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f4e15ae7dbe53b0c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6991)

  **Форма вызова [`crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6991):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keybytes()
  ```

  **Реализация C:** [auth_hmacsha512.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-20)

  Источник: [crypto_auth_hmacsha512.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_710cae41e80c3892).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8831)

  **Форма вызова [`crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8831):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keygen(input_k)
  ```

  **Реализация C:** [auth_hmacsha512.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-32)

  Источник: [crypto_auth_hmacsha512.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:8826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8826) · [auth_hmacsha512.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0cf75ed2c27946a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6996)

  **Форма вызова [`crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6996):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_statebytes()
  ```

  **Реализация C:** [auth_hmacsha512.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-26)

  Источник: [crypto_auth_hmacsha512.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f57a9f719c7bf6bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3073)

  **Форма вызова [`crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3073):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [auth_hmacsha512.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-77)

  Источник: [crypto_auth_hmacsha512.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:3063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3063) · [auth_hmacsha512.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ccfb3e0fc234ed0f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2824)

  **Форма вызова [`crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2824):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_verify(input_h input_in input_inlen input_k)
  ```

  **Реализация C:** [auth_hmacsha512.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-114)

  Источник: [crypto_auth_hmacsha512.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2792) · [auth_hmacsha512.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5854a33ab64cf428).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L23947)

  Эта function сбрасывает context HMAC_DRBG в состояние сразу после первоначального вызова mbedtls_hmac_drbg_init().

  **Форма вызова [`mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L23947):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_free(input_ctx)
  ```

  **Реализация C:** [hmac_drbg.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-408)

  Источник: [hmac_drbg.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-380) · [Адаптер LMX: crypto.lm2:23942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23942) · [hmac_drbg.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-386) · [Адаптер LMX: crypto.lm2:23942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_642521a4a248e004).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L23953)

  HMAC_DRBG Инициализация context.

  **Форма вызова [`mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L23953):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function подготавливает context для инициализации context mbedtls_hmac_drbg_seed(),
  mbedtls_hmac_drbg_seed_buf()  или mbedtls_hmac_drbg_free().

  HMAC_DRBG .

  Примечание. По умолчанию интервал повторного заполнения — #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL. Переопределите это значение, вызвав mbedtls_hmac_drbg_set_reseed_interval().

  </details>

  **Реализация C:** [hmac_drbg.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-33)

  Источник: [hmac_drbg.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-30) · [hmac_drbg.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-104) · [Адаптер LMX: crypto.lm2:23942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9acee963d3abc690).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L13259)

  out_len > #MBEDTLS_HMAC_DRBG_MAX_REQUEST.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов источника энтропии не удался.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG, если

  **Форма вызова [`mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L13259):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random(input_p_rng input_output input_out_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  HMAC_DRBG случайная function

  </details>

  **Реализация C:** [hmac_drbg.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-382)

  Источник: [hmac_drbg.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-379) · [hmac_drbg.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-365) · [Адаптер LMX: crypto.lm2:13247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13247)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_11ee9e8f76f7bb68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13330)

  Эта function обновляет instance HMAC_DRBG дополнительными данными и использует их для генерации случайных данных.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов источника энтропии не удался.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG, если
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG, если

  **Форма вызова [`mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13330):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random_with_add(input_p_rng input_output input_output_len input_additional input_add_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function автоматически перезаполняется, если превышено значение счетчика повторного заполнения или включено сопротивление прогнозированию.

  output_len > #MBEDTLS_HMAC_DRBG_MAX_REQUEST.
  add_len > #MBEDTLS_HMAC_DRBG_MAX_INPUT.

  HMAC_DRBG случайная function с дополнительными данными:
  10.1.2.5 (arabic) + 9.3 (римский)

  Примечание. Эта function не является thread-safe. Небезопасно вызывать эту function, если другой thread может одновременно получать случайные числа из того же context или обновлять или повторно заполнять тот же context.

  </details>

  **Реализация C:** [hmac_drbg.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-306)

  Источник: [hmac_drbg.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-302) · [hmac_drbg.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-315) · [Адаптер LMX: crypto.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7b10f9e2222587a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L17968)

  Эта function повторно заполняет context HMAC_DRBG, то есть извлекает данные из источника энтропии.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов function энтропии завершился неудачно.

  **Форма вызова [`mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L17968):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_reseed(input_ctx input_additional input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  HMAC_DRBG пересев: 10.1.2.4 + 9.2

  Примечание. Эта function не является thread-safe. Небезопасно вызывать эту function, если другой thread может одновременно получать случайные числа из того же context или обновлять или повторно заполнять тот же context.

  </details>

  **Реализация C:** [hmac_drbg.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-210)

  Источник: [hmac_drbg.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-207) · [hmac_drbg.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-288) · [Адаптер LMX: crypto.lm2:17953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6672c5538fe5ed9a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L18038)

  context p_entropy, buffer для заполнения и длина buffer. f_entropy всегда вызывается с длиной, меньшей или равной энтропийной длине.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если `md_info` недействителен.
  #MBEDTLS_ERR_MD_ALLOC_FAILED, если не хватило memory для выделения контекстных данных.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED, если вызов `f_entropy` не удался.

  **Форма вызова [`mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L18038):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed(input_ctx input_md_info input_f_entropy input_p_entropy input_custom input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализация HMAC_DRBG (10.1.2.3 + 9.1)

  . Nonce не передается как отдельный parameter, а извлекается из источника энтропии, как предложено в 8.6.7..

  </details>

  **Реализация C:** [hmac_drbg.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-222)

  Источник: [hmac_drbg.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-216) · [hmac_drbg.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-159) · [Адаптер LMX: crypto.lm2:18015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52d7173a2eee6814).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18010)

  Упрощенная инициализация HMAC_DRBG (для использования с детерминированным ECDSA)

  **Результат:** `0` в случае успеха. или
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если `md_info` недействителен.
  #MBEDTLS_ERR_MD_ALLOC_FAILED, если не хватило memory для выделения контекстных данных.

  **Форма вызова [`mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18010):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed_buf(input_ctx input_md_info input_data input_data_len)
  ```

  **Реализация C:** [hmac_drbg.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-97)

  Источник: [hmac_drbg.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-94) · [hmac_drbg.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-208) · [Адаптер LMX: crypto.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_622c34d0b93c5147).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10354)

  Процедура проверки HMAC_DRBG.

  **Результат:** `0` в случае успеха.
  `1`, если тест не пройден.

  **Форма вызова [`mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10354):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_self_test(input_verbose)
  ```

  <a id="worked-capi_3d7c399fec9194fc"></a>
  **Пример на LMX · `mbedtls_hmac_drbg_self_test`**

  Проверим `HMAC_DRBG` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_hmac_drbg_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C — варианты исходников:** [hmac_drbg.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-503) · [hmac_drbg.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-568)

  Источник: [hmac_drbg.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-421) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263) · [hmac_drbg.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-427) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d7c399fec9194fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L18050)

  Эта function устанавливает количество энтропии, захватываемой каждым начальным или повторным начальным числом.

  **Форма вызова [`mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L18050):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_entropy_len(input_ctx input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение по умолчанию см. в документации mbedtls_hmac_drbg_seed().

  Установить длину энтропии, полученную для заполнения

  </details>

  **Реализация C:** [hmac_drbg.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-289)

  Источник: [hmac_drbg.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-286) · [hmac_drbg.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-241) · [Адаптер LMX: crypto.lm2:18043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18043)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02abfda5a54db2d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L17991)

  Эта function включает или выключает сопротивление прогнозированию. Значение по умолчанию выключено.

  **Форма вызова [`mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L17991):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_prediction_resistance(input_ctx input_resistance)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить сопротивление прогнозирования

  Примечание. Если этот параметр включен, энтропия собирается в начале каждого вызова mbedtls_hmac_drbg_random_with_add() или mbedtls_hmac_drbg_random().
  Используйте это только в том случае, если ваш источник энтропии имеет достаточную пропускную способность.

  </details>

  **Реализация C:** [hmac_drbg.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-280)

  Источник: [hmac_drbg.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-277) · [hmac_drbg.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-225) · [Адаптер LMX: crypto.lm2:17984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17984)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf65ad5013bf240c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L17980)

  Установите интервал повторного заполнения.

  **Форма вызова [`mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L17980):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_reseed_interval(input_ctx input_interval)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Интервал повторного заполнения — это количество вызовов mbedtls_hmac_drbg_random() или mbedtls_hmac_drbg_random_with_add(), после которых function энтропии вызывается снова.

  Значение по умолчанию — #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL.

  Установить интервал повторного заполнения

  </details>

  **Реализация C:** [hmac_drbg.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-297)

  Источник: [hmac_drbg.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-294) · [hmac_drbg.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-253) · [Адаптер LMX: crypto.lm2:17973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17973)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c89cea180accd91d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L17949)

  Эта function обновляет состояние context HMAC_DRBG.

  **Результат:** `0` в случае успеха или ошибки базового вычисления хэша.

  **Форма вызова [`mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L17949):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update(input_ctx input_additional input_add_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обновление HMAC_DRBG с использованием дополнительных дополнительных данных (10.1.2.2)

  Примечание. Эта function не является thread-safe. Небезопасно вызывать эту function, если другой thread может одновременно получать случайные числа из того же context или обновлять или повторно заполнять тот же context.

  </details>

  **Реализация C:** [hmac_drbg.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-43)

  Источник: [hmac_drbg.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-40) · [hmac_drbg.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-268) · [Адаптер LMX: crypto.lm2:17937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a3bc0eac37987444).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17923)

  Эта function читает и обновляет исходный файл. К этому instance добавляется начальное число.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR при ошибке файла.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED при ошибке повторного заполнения.
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG, если существующий исходный файл слишком велик.

  **Форма вызова [`mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17923):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [hmac_drbg.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-457)

  Источник: [hmac_drbg.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-402) · [Адаптер LMX: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17912) · [hmac_drbg.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-416) · [Адаптер LMX: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17912)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_85b8bc38cef8c5fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17932)

  Эта function записывает исходный файл.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR при ошибке файла.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED при ошибке повторного заполнения.

  **Форма вызова [`mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17932):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_write_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [hmac_drbg.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=ru#line-426)

  Источник: [hmac_drbg.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-389) · [Адаптер LMX: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17912) · [hmac_drbg.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=ru#line-400) · [Адаптер LMX: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17912)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8f65459252632033).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14066)

  Эта function вычисляет полный общий HMAC во input buffer с предоставленным ключом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14066):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac(input_md_info input_key input_keylen input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат HMAC рассчитывается как вывод = общий HMAC (ключ hmac, input buffer).

  </details>

  **Реализация C:** [md.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1072)

  Источник: [md.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-495) · [Адаптер LMX: crypto.lm2:14049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14049) · [md.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-518) · [Адаптер LMX: crypto.lm2:14049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14049)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e22a7d0ca1d07b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18311)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18311):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function после mbedtls_md_hmac_starts() и mbedtls_md_hmac_update(), чтобы получить значение HMAC. После этого вы можете либо вызвать mbedtls_md_free(), чтобы очистить context, либо вызвать mbedtls_md_hmac_reset(), чтобы повторно использовать context с тем же ключом HMAC.

  </details>

  **Реализация C:** [md.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1026)

  Источник: [md.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-456) · [Адаптер LMX: crypto.lm2:18294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18294) · [md.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-475) · [Адаптер LMX: crypto.lm2:18294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9ee75deb1aa92996).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24024)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24024):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_reset(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете вызвать эту function после mbedtls_md_hmac_finish().
  Затем вызовите mbedtls_md_hmac_update(), чтобы передать новый ввод.

  </details>

  **Реализация C:** [md.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1055)

  Источник: [md.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-477) · [Адаптер LMX: crypto.lm2:24017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24017) · [md.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-493) · [Адаптер LMX: crypto.lm2:24017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24017)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dd67acf25fc10d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18229)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18229):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_starts(input_ctx input_key input_keylen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function после mbedtls_md_setup(), чтобы использовать context MD для расчета HMAC, затем вызовите mbedtls_md_hmac_update(), чтобы предоставить входные данные, и mbedtls_md_hmac_finish(), чтобы получить значение HMAC.

  </details>

  **Реализация C:** [md.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-969)

  Источник: [md.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-411) · [Адаптер LMX: crypto.lm2:18218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18218) · [md.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-430) · [Адаптер LMX: crypto.lm2:18218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f11d89508e881d6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L18205)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L18205):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед вызовом этой function вызовите mbedtls_md_hmac_starts() или mbedtls_md_hmac_reset().
  Вы можете вызывать эту function несколько раз, чтобы передать входные данные по частям.
  После этого вызовите mbedtls_md_hmac_finish().

  </details>

  **Реализация C:** [md.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-1017)

  Источник: [md.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-433) · [Адаптер LMX: crypto.lm2:18194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18194) · [md.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-453) · [Адаптер LMX: crypto.lm2:18194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18194)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_38720656d901e7d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L13584)

  Перевести алгоритм hmac OID в md_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L13584):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_hmac(input_oid input_md_hmac)
  ```

  **Реализация через макрос:** [oid.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-879) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-643) · [Адаптер LMX: crypto.lm2:13575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13575) · [oid.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-651) · [Адаптер LMX: crypto.lm2:13575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13575)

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

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4477)

  **Форма вызова [`crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4477):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [crypto_onetimeauth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-24)

  Источник: [crypto_onetimeauth.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4426) · [crypto_onetimeauth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e0a08d902c238b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7655)

  **Форма вызова [`crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7655):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_bytes()
  ```

  **Реализация C:** [crypto_onetimeauth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-12)

  Источник: [crypto_onetimeauth.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0a742400fb68cc48).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3474)

  **Форма вызова [`crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3474):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_final(input_state input_out)
  ```

  **Реализация C:** [crypto_onetimeauth.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-55)

  Источник: [crypto_onetimeauth.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:3466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3466) · [crypto_onetimeauth.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_32d7ceed00ce6a7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3447)

  **Форма вызова [`crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3447):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_init(input_state input_key)
  ```

  **Реализация C:** [crypto_onetimeauth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-38)

  Источник: [crypto_onetimeauth.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:3438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3438) · [crypto_onetimeauth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d6461aa8bc98b8aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7660)

  **Форма вызова [`crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7660):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keybytes()
  ```

  **Реализация C:** [crypto_onetimeauth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-18)

  Источник: [crypto_onetimeauth.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_31b504a35716f19b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8924)

  **Форма вызова [`crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8924):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keygen(input_k)
  ```

  **Реализация C:** [crypto_onetimeauth.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-68)

  Источник: [crypto_onetimeauth.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8919) · [crypto_onetimeauth.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_70e827b411095391).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4487)

  **Форма вызова [`crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4487):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [onetimeauth_poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-18)

  Источник: [crypto_onetimeauth_poly1305.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4426) · [onetimeauth_poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6fba656353272e5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7665)

  **Форма вызова [`crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7665):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_bytes()
  ```

  **Реализация C:** [onetimeauth_poly1305.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-56)

  Источник: [crypto_onetimeauth_poly1305.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ac714b5a1391fe1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3433)

  **Форма вызова [`crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3433):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_final(input_state input_out)
  ```

  **Реализация C:** [onetimeauth_poly1305.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-49)

  Источник: [crypto_onetimeauth_poly1305.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-60) · [Адаптер LMX: crypto.lm2:3424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3424) · [onetimeauth_poly1305.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5a32bbdb92e5f34a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3404)

  **Форма вызова [`crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3404):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_init(input_state input_key)
  ```

  **Реализация C:** [onetimeauth_poly1305.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-34)

  Источник: [crypto_onetimeauth_poly1305.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:3395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3395) · [onetimeauth_poly1305.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_33704822936188a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7670)

  **Форма вызова [`crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7670):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keybytes()
  ```

  **Реализация C:** [onetimeauth_poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-62)

  Источник: [crypto_onetimeauth_poly1305.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_46921b4e2afd74a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8934)

  **Форма вызова [`crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8934):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keygen(input_k)
  ```

  **Реализация C:** [onetimeauth_poly1305.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-74)

  Источник: [crypto_onetimeauth_poly1305.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-65) · [Адаптер LMX: crypto.lm2:8929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8929) · [onetimeauth_poly1305.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_25cf44e617415305).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7675)

  **Форма вызова [`crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7675):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_statebytes()
  ```

  **Реализация C:** [onetimeauth_poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-68)

  Источник: [crypto_onetimeauth_poly1305.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a10a8278da76c41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3419)

  **Форма вызова [`crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3419):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [onetimeauth_poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-41)

  Источник: [crypto_onetimeauth_poly1305.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:3409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3409) · [onetimeauth_poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a68eb2f1f134d535).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2843)

  **Форма вызова [`crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2843):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_verify(input_h input_in input_inlen input_k)
  ```

  **Реализация C:** [onetimeauth_poly1305.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-25)

  Источник: [crypto_onetimeauth_poly1305.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2792) · [onetimeauth_poly1305.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55b5aa61e2facc05).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6698)

  **Форма вызова [`crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6698):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_primitive()
  ```

  **Реализация C:** [crypto_onetimeauth.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-63)

  Источник: [crypto_onetimeauth.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96d99ddd863829df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7680)

  **Форма вызова [`crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7680):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_statebytes()
  ```

  **Реализация C:** [crypto_onetimeauth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-6)

  Источник: [crypto_onetimeauth.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7552414123145dd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3461)

  **Форма вызова [`crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3461):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [crypto_onetimeauth.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-46)

  Источник: [crypto_onetimeauth.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-48) · [Адаптер LMX: crypto.lm2:3452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3452) · [crypto_onetimeauth.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_19ad26f4909f76bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2853)

  **Форма вызова [`crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2853):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_verify(input_h input_in input_inlen input_k)
  ```

  **Реализация C:** [crypto_onetimeauth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-31)

  Источник: [crypto_onetimeauth.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2792) · [crypto_onetimeauth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0d7a4634071b7538).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L26828)

  Поли 1305 ---------

  **Форма вызова [`crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L26828):**

  ```lm2
  crypto\monocypher\crypto_poly1305(input_mac input_message input_message_size input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это *одноразовый* аутентификатор.
  Раскрытие Mac открывает ключ.
  См. crypto_lock() о том, как правильно его использовать.

  Прямой интерфейс

  </details>

  **Реализация C:** [monocypher.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-443)

  Источник: [monocypher.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-276) · [Адаптер LMX: crypto.lm2:26816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26816) · [monocypher.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-284) · [Адаптер LMX: crypto.lm2:26816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26816)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_e42d998e7a39d1a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:284 (monocypher: crypto_poly1305)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-284) · [Адаптер LMX: crypto.lm2:26816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26816)

- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L26527)

  **Форма вызова [`crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L26527):**

  ```lm2
  crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
  ```

  **Реализация C:** [monocypher.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-414)

  Источник: [monocypher.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-302) · [Адаптер LMX: crypto.lm2:26520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26520)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_3d051ae3f26dc6ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:302 (monocypher: crypto_poly1305_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-302) · [Адаптер LMX: crypto.lm2:26520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26520)

- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L26500)

  **Форма вызова [`crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L26500):**

  ```lm2
  crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
  ```

  **Реализация C:** [monocypher.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-367)

  Источник: [monocypher.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-299) · [Адаптер LMX: crypto.lm2:26493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26493)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b62de33bdd3f09f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:299 (monocypher: crypto_poly1305_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-299) · [Адаптер LMX: crypto.lm2:26493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26493)

- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L26515)

  **Форма вызова [`crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L26515):**

  ```lm2
  crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-378)

  Источник: [monocypher.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-300) · [Адаптер LMX: crypto.lm2:26505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26505)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_1d5b01688ef6eb2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:300 (monocypher: crypto_poly1305_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-300) · [Адаптер LMX: crypto.lm2:26505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26505)

- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19295)

  Эта function генерирует код аутентификации сообщения Poly1305 (MAC).

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19295):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_finish(input_ctx input_mac)
  ```

  **Реализация C:** [poly1305.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-326)

  Источник: [poly1305.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:19284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19284) · [poly1305.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-128) · [Адаптер LMX: crypto.lm2:19284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_eef6f051b9d161c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L24192)

  Эта function освобождает и очищает указанный context Poly1305.

  **Форма вызова [`mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L24192):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_free(input_ctx)
  ```

  **Реализация C:** [poly1305.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-233)

  Источник: [poly1305.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-68) · [Адаптер LMX: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24186) · [poly1305.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-76) · [Адаптер LMX: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c40006b117257cf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L24198)

  Эта function инициализирует указанный context Poly1305.

  **Форма вызова [`mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L24198):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  Обычно за ним следует вызов mbedtls_poly1305_starts(), затем один или несколько вызовов mbedtls_poly1305_update(), затем один вызов mbedtls_poly1305_finish() и, наконец, mbedtls_poly1305_free().

  </details>

  **Реализация C:** [poly1305.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-228)

  Источник: [poly1305.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24186) · [poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16f372a2e768825b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12020)

  Эта function вычисляет Poly1305 MAC input buffer с предоставленным ключом.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12020):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_mac(input_key input_input input_ilen input_mac)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: ключ должен быть уникальным и непредсказуемым для каждого вызова Poly1305.

  </details>

  **Реализация C:** [poly1305.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-349)

  Источник: [poly1305.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-131) · [Адаптер LMX: crypto.lm2:12006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12006) · [poly1305.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:12006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12006)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d2b29457685d772b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10396)

  Процедура проверки Poly1305.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10396):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_self_test(input_verbose)
  ```

  <a id="worked-capi_0595337b25e050f6"></a>
  **Пример на LMX · `mbedtls_poly1305_self_test`**

  Проверим `POLY1305` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_poly1305_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [poly1305.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-459)

  Источник: [poly1305.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-155) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263) · [poly1305.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-161) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0595337b25e050f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19262)

  Эта function устанавливает одноразовый ключ аутентификации.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19262):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_starts(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: ключ должен быть уникальным и непредсказуемым для каждого вызова Poly1305.

  </details>

  **Реализация C:** [poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-242)

  Источник: [poly1305.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-78) · [Адаптер LMX: crypto.lm2:19252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19252) · [poly1305.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-91) · [Адаптер LMX: crypto.lm2:19252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ebfd5a517c50cc22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L19279)

  Эта function передает input buffer в текущие вычисления Poly1305.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L19279):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он вызывается между `mbedtls_cipher_poly1305_starts`() и mbedtls_cipher_poly1305_finish().
  Его можно вызывать неоднократно для обработки stream данных.

  </details>

  **Реализация C:** [poly1305.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=ru#line-270)

  Источник: [poly1305.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-94) · [Адаптер LMX: crypto.lm2:19267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19267) · [poly1305.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=ru#line-112) · [Адаптер LMX: crypto.lm2:19267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90682d3302d605bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: POLY1305-AES](https://ru.wikipedia.org/wiki/POLY1305-AES) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
