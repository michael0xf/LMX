# Память и очистка секретов

Память и очистка секретов — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Секретные данные требуют управляемого времени жизни: выделения памяти, ограничения доступа и очистки перед освобождением. Отдельные функции сравнивают байтовые последовательности и выполняют вспомогательные операции над ними.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26165) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-memory"></a>
## Память и очистка секретов

### Сравнение и операции над байтами

Функции получают длину входа или фиксируют её своим контрактом; сравнение относится к переданным байтам.

| Аргументы | Назначение и применение |
| --- | --- |
| `a`, `b`, `x`, `y`, `b1_`, `b2_`, `buf1`, `buf2` | Два входных диапазона для сравнения. В `sodium_add/sub` число `a` изменяется на месте, `b` читается; числа записаны байтами от младшего к старшему. |
| `n`, `nlen`, `size`, `len` | Длины в байтах; у `calloc` `n` — число элементов по `size` байт. У `increment/is_zero` `n` — буфер числа, `nlen` — его длина. Варианты verify16/32/64 читают ровно 16/32/64 байта. |
| `secret`, `buf` | Изменяемая память для стирания или padding; `memory_buffer_alloc_init` использует `buf` как рабочую область выделителя. `unpad` только читает буфер. |
| `blocksize`, `max_buflen`, `unpadded_buflen`, `padded_buflen`, `padded_buflen_p`, `unpadded_buflen_p` | Размер блока и ёмкость буфера в байтах; `pad` получает исходную длину и записывает дополненную, `unpad` получает дополненную и записывает исходную. |
| `alloc_count`, `free_count`, `cur_blocks`, `max_blocks`, `cur_used`, `max_used` | Выходная статистика: числа выделений/освобождений и блоков, текущий и максимальный объёмы занятой памяти в байтах. |
| `verify`, `verbose` | `verify` задаёт режим проверки выделителя; `verbose` включает вывод результатов самопроверки. |

- [`crypto\crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L165)

  Тайминг атакует безопасное сравнение buffer, где время выполнения зависит не от сравниваемых byte, а исключительно от количества byte.

  **Результат:** 1, если buffer равны, 0 в противном случае.

  **Форма вызова [`apr_crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L165):**

  ```lm2
  crypto\apr_util\crypto_equals(input_buf1 input_buf2 input_size)
  ```

  **Реализация C:** [apr_crypto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-219)

  Источник: [apr_crypto.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-154) · [apr_crypto.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-208) · [Адаптер LMX: crypto.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d550a1a2d4518eb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L26174)

  **Форма вызова [`crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L26174):**

  ```lm2
  crypto\monocypher\crypto_verify16(input_a input_b)
  ```

  **Реализация C:** [monocypher.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-160)

  Источник: [monocypher.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:26168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26168)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4413cc7f1b85b981).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:70 (monocypher: crypto_verify16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:26168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26168)

- [`crypto\crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L26185)

  **Форма вызова [`crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L26185):**

  ```lm2
  crypto\monocypher\crypto_verify32(input_a input_b)
  ```

  **Реализация C:** [monocypher.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-161)

  Источник: [monocypher.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:26179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b5bd910ce5815e10).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:71 (monocypher: crypto_verify32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:26179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26179)

- [`crypto\crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L26196)

  **Форма вызова [`crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L26196):**

  ```lm2
  crypto\monocypher\crypto_verify64(input_a input_b)
  ```

  **Реализация C:** [monocypher.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-162)

  Источник: [monocypher.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:26190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_ef1a6a609a38235d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:72 (monocypher: crypto_verify64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:26190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26190)

- [`crypto\crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L2273)

  **Форма вызова [`crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L2273):**

  ```lm2
  crypto\libsodium\crypto_verify_16(input_x input_y)
  ```

  **Реализация C:** [verify.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=ru#line-88)

  Источник: [crypto_verify_16.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_16.h&lang=ru#line-16) · [Адаптер LMX: crypto.lm2:2267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b6c75ca8553a4d67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356)

  **Форма вызова [`crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356):**

  ```lm2
  crypto\libsodium\crypto_verify_16_bytes()
  ```

  **Реализация C:** [verify.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=ru#line-10)

  Источник: [crypto_verify_16.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_16.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ea70b7ae1d6ad8db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L2279)

  **Форма вызова [`crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L2279):**

  ```lm2
  crypto\libsodium\crypto_verify_32(input_x input_y)
  ```

  **Реализация C:** [verify.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=ru#line-94)

  Источник: [crypto_verify_32.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_32.h&lang=ru#line-16) · [Адаптер LMX: crypto.lm2:2267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_38bdeb86fed346cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361)

  **Форма вызова [`crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361):**

  ```lm2
  crypto\libsodium\crypto_verify_32_bytes()
  ```

  **Реализация C:** [verify.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=ru#line-16)

  Источник: [crypto_verify_32.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_32.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b4888334451b8e5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L2285)

  **Форма вызова [`crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L2285):**

  ```lm2
  crypto\libsodium\crypto_verify_64(input_x input_y)
  ```

  **Реализация C:** [verify.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=ru#line-100)

  Источник: [crypto_verify_64.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_64.h&lang=ru#line-16) · [Адаптер LMX: crypto.lm2:2267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d563051360da473e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366)

  **Форма вызова [`crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366):**

  ```lm2
  crypto\libsodium\crypto_verify_64_bytes()
  ```

  **Реализация C:** [verify.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=ru#line-22)

  Источник: [crypto_verify_64.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_64.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_86e069041f382bba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L26352)

  **Форма вызова [`crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L26352):**

  ```lm2
  crypto\monocypher\crypto_wipe(input_secret input_size)
  ```

  **Реализация C:** [monocypher.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-164)

  Источник: [monocypher.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-77) · [Адаптер LMX: crypto.lm2:26346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26346)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_77bf5443b313f4b8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:77 (monocypher: crypto_wipe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-77) · [Адаптер LMX: crypto.lm2:26346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26346)

- [`crypto\mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L24564)

  Для size_t

  **Форма вызова [`mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L24564):**

  ```lm2
  crypto\mbedtls\mbedtls_calloc(input_n input_size)
  ```

  **Реализация C:** [platform.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-47)

  Источник: [platform.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-146) · [Адаптер LMX: crypto.lm2:24557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24557) · [platform.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-148) · [Адаптер LMX: crypto.lm2:24557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e9845d51658014e).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L12177)

  Сравнение buffer за постоянное время без ветвей.

  **Результат:** Ноль, если содержимое двух buffer одинаковое, в противном случае ненулевое значение.

  **Форма вызова [`mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L12177):**

  ```lm2
  crypto\mbedtls\mbedtls_ct_memcmp(input_a input_b input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это эквивалентно стандартной function memcmp, но, скорее всего, будет скомпилировано в код с использованием побитовых операций, а не ветвления, так что затраченное время будет постоянным относительно времени. данные, на которые указывают `a` и `b`, и относительно. равны ли `a` и `b` или нет. Это не постоянное время относительно. `n` .

  Эту function можно использовать для записи кода с постоянным временем путем замены ветвей битовыми операциями с использованием масок.

  </details>

  **Реализация C:** [constant_time.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fconstant_time.c&lang=ru#line-67)

  Источник: [constant_time.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fconstant_time.h&lang=ru#line-14) · [Адаптер LMX: crypto.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12167) · [constant_time.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fconstant_time.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e258986d53fd99d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L24530)

  Получите количество выделенных/свободных на данный момент.

  **Форма вызова [`mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L24530):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_count_get(input_alloc_count input_free_count)
  ```

  **Реализация C:** [memory_buffer_alloc.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-515)

  Источник: [memory_buffer_alloc.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-82) · [Адаптер LMX: crypto.lm2:24524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24524) · [memory_buffer_alloc.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:24524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24524)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e6dacaf3d584e9ae).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L24541)

  Получить текущее использование heap

  **Форма вызова [`mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L24541):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_cur_get(input_cur_used input_cur_blocks)
  ```

  **Реализация C:** [memory_buffer_alloc.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-533)

  Источник: [memory_buffer_alloc.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-105) · [Адаптер LMX: crypto.lm2:24534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24534) · [memory_buffer_alloc.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-113) · [Адаптер LMX: crypto.lm2:24534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1b47fc2545001bf3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L21988)

  Инициализировать использование memory allocator на основе stack. allocator на основе stack осуществляет управление memory внутри представленного buffer и не вызывает calloc() и free(). Он устанавливает глобальные pointer mbedtls_calloc() и mbedtls_free() на свои собственные function. (При условии, что mbedtls_calloc() и mbedtls_free() являются thread-safe, если MBEDTLS_THREADING_C определен)

  **Форма вызова [`mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L21988):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_init(input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Этот код не оптимизирован и представляет собой простую реализацию memory allocator на основе stack.

  </details>

  **Реализация C:** [memory_buffer_alloc.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-566)

  Источник: [memory_buffer_alloc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21978) · [memory_buffer_alloc.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-56) · [Адаптер LMX: crypto.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee1c8bf06e33265f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L24552)

  Получить пиковое использование heap на данный момент

  **Форма вызова [`mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L24552):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_max_get(input_max_used input_max_blocks)
  ```

  **Реализация C:** [memory_buffer_alloc.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-521)

  Источник: [memory_buffer_alloc.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:24545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24545) · [memory_buffer_alloc.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-98) · [Адаптер LMX: crypto.lm2:24545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ea32c51993d6f71).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L22374)

  Сбросить пиковую статистику

  **Форма вызова [`mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L22374):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_max_reset()
  ```

  **Реализация C:** [memory_buffer_alloc.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-527)

  Источник: [memory_buffer_alloc.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363) · [memory_buffer_alloc.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-103) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a0a6828289aab311).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10368)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10368):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_self_test(input_verbose)
  ```

  <a id="worked-capi_d2a1a37b5c874c7e"></a>
  **Пример на LMX · `mbedtls_memory_buffer_alloc_self_test`**

  Проверим `MEMORY_BUFFER_ALLOC` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_memory_buffer_alloc_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [memory_buffer_alloc.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-648)

  Источник: [memory_buffer_alloc.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263) · [memory_buffer_alloc.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-135) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d2a1a37b5c874c7e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L22382)

  Распечатка состояния выделенной memory (в первую очередь для использования после того, как программа должна была освободить всю memory). Распечатывает список «все еще выделенных» блоков и трассировку их stack, если определен MBEDTLS_MEMORY_BACKTRACE.

  **Форма вызова [`mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L22382):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_status()
  ```

  **Реализация C:** [memory_buffer_alloc.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-496)

  Источник: [memory_buffer_alloc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-74) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363) · [memory_buffer_alloc.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9084b3e60b9d35f2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L22188)

  Проверяет, что все заголовки в buffer memory корректны и содержат разумные значения. Помогает отлаживать ошибки переполнения buffer.

  **Результат:** 0, если проверено, 1 в противном случае.

  **Форма вызова [`mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L22188):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_verify()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Распечатывает первую ошибку, если определен MBEDTLS_MEMORY_DEBUG.
  Распечатывает полную информацию заголовка, если определен MBEDTLS_MEMORY_DEBUG. (Включает информацию трассировки stack для каждого блока, если также определен MBEDTLS_MEMORY_BACKTRACE).

  </details>

  **Реализация C:** [memory_buffer_alloc.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-490)

  Источник: [memory_buffer_alloc.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22173) · [memory_buffer_alloc.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-127) · [Адаптер LMX: crypto.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c9a2f27a3239667d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10481)

  Определите, когда allocator должен автоматически проверять состояние всей цепочки заголовков/метаданных. (По умолчанию: MBEDTLS_MEMORY_VERIFY_NONE)

  **Форма вызова [`mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10481):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_set_verify(input_verify)
  ```

  **Реализация C:** [memory_buffer_alloc.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-485)

  Источник: [memory_buffer_alloc.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:10474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10474) · [memory_buffer_alloc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:10474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_550053a55b6c1634).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L13360)

  Безопасное обнуление buffer

  **Фрагмент исходного примера:**

  ```c
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg2", out, mbedtls_md_get_size(info));

  exit:
      mbedtls_md_free(&ctx);
      mbedtls_platform_zeroize(out, sizeof(out));

      return ret;
  }

  int main(void)
  {
      int ret;
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L13360):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_zeroize(input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предназначена для стирания данных, содержащихся в buffer, чтобы их невозможно было восстановить, даже если впоследствии memory программы будет скомпрометирована. Вызовите эту function для конфиденциальных данных, хранящихся в stack, перед возвратом из function, а также для конфиденциальных данных, хранящихся в heap, перед освобождением object heap.

  Чрезвычайно сложно гарантировать, что вызовы mbedtls_platform_zeroize() не будут удалены агрессивными оптимизациями compiler переносимым способом. По этой причине Mbed TLS предоставляет опцию конфигурации MBEDTLS_PLATFORM_ZEROIZE_ALT, которая позволяет пользователям настраивать mbedtls_platform_zeroize() для использования подходящей реализации для их платформы и потребностей.

  </details>

  **Реализация C:** [platform_util.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=ru#line-94)

  Источник: [platform_util.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=ru#line-137) · [Адаптер LMX: crypto.lm2:13353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13353) · [platform_util.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=ru#line-159) · [Адаптер LMX: crypto.lm2:13353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_079021f9df6cbfc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\add`](../../docs/core_catalog/bindings/crypto.lm2#L4036)

  **Форма вызова [`sodium_add`](../../docs/core_catalog/bindings/crypto.lm2#L4036):**

  ```lm2
  crypto\libsodium\add(input_a input_b input_len)
  ```

  **Реализация C:** [utils.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-324)

  Источник: [utils.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-56) · [Адаптер LMX: crypto.lm2:4028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4028)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b343b2679054f5b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\compare`](../../docs/core_catalog/bindings/crypto.lm2#L2787)

  sodium_compare() возвращает -1, если b1_ < b2_, 1 , если b1_ > b2_  и 0, если b1_ == b2_ . Он подходит для лексикографических сравнений или для сравнения одноразовых номеров и счетчиков, хранящихся в format с прямым порядком байтов. Однако он медленнее, чем sodium_memcmp().

  **Форма вызова [`sodium_compare`](../../docs/core_catalog/bindings/crypto.lm2#L2787):**

  ```lm2
  crypto\libsodium\compare(input_b1_ input_b2_ input_len)
  ```

  **Реализация C:** [utils.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-229)

  Источник: [utils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2776) · [utils.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2776)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e3048d654678ee29).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\increment`](../../docs/core_catalog/bindings/crypto.lm2#L3845)

  **Форма вызова [`sodium_increment`](../../docs/core_catalog/bindings/crypto.lm2#L3845):**

  ```lm2
  crypto\libsodium\increment(input_n input_nlen)
  ```

  **Реализация C:** [utils.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-277)

  Источник: [utils.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-53) · [Адаптер LMX: crypto.lm2:3839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e95343e13602e7d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L2771)

  **Форма вызова [`sodium_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L2771):**

  ```lm2
  crypto\libsodium\is_zero(input_n input_nlen)
  ```

  **Реализация C:** [utils.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-260)

  Источник: [utils.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-50) · [Адаптер LMX: crypto.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2764)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3b7fa8c38651c23e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L2915)

  предупреждение: sodium_memcmp() необходимо использовать для проверки равенства двух secret key за постоянное время. Он возвращает 0, если ключи равны, и -1, если они различаются. Эта function не предназначена для лексикографических сравнений.

  **Форма вызова [`sodium_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L2915):**

  ```lm2
  crypto\libsodium\memcmp(input_b1_ input_b2_ input_len)
  ```

  **Реализация C:** [utils.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-184)

  Источник: [utils.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2905) · [utils.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e4ae2c1100fa775e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\pad`](../../docs/core_catalog/bindings/crypto.lm2#L3834)

  **Форма вызова [`sodium_pad`](../../docs/core_catalog/bindings/crypto.lm2#L3834):**

  ```lm2
  crypto\libsodium\pad(input_padded_buflen_p input_buf input_unpadded_buflen input_blocksize input_max_buflen)
  ```

  **Реализация C:** [utils.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-752)

  Источник: [utils.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-169) · [Адаптер LMX: crypto.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a453fb7e01628caa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\sub`](../../docs/core_catalog/bindings/crypto.lm2#L4043)

  **Форма вызова [`sodium_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4043):**

  ```lm2
  crypto\libsodium\sub(input_a input_b input_len)
  ```

  **Реализация C:** [utils.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-373)

  Источник: [utils.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:4028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4028)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8b308f12298b51f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\unpad`](../../docs/core_catalog/bindings/crypto.lm2#L3818)

  **Форма вызова [`sodium_unpad`](../../docs/core_catalog/bindings/crypto.lm2#L3818):**

  ```lm2
  crypto\libsodium\unpad(input_unpadded_buflen_p input_buf input_padded_buflen input_blocksize)
  ```

  **Реализация C:** [utils.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-795)

  Источник: [utils.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-173) · [Адаптер LMX: crypto.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3808)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a251d085ed9225b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

<a id="example-capi_4413cc7f1b85b981"></a>
#### Пример на LMX · `crypto_verify16`

Сравним два блока по 16 байтов. Первый заполнен нулями, во втором первый байт равен 1, а остальные нулевые.

```lm2
SameBlock:
    const: @[]uint8_t: first
    const: @[]uint8_t: second
    return: int
    run:
        int: status := crypto\monocypher\crypto_verify16(first second)
        return: status = 0
```

Библиотека возвращает −1 при различии. Метод проверяет равенство кода нулю и здесь даёт ложь.

[`crypto_verify16`](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4413cc7f1b85b981) · [Исходные данные](../../docs/core_catalog/bindings/systems_monocypher.help.lm2#L58) · [Проверка вызова](../../docs/core_catalog/bindings/systems_monocypher.help.lm2#L72)

**Практические примеры**

- [Проверить шифртекст и открытый заголовок сообщения](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#scenario-monocypher-authenticated-message)
- [Сверить BLAKE2b по известному вектору и по частям](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#scenario-monocypher-blake2b-stream)
- [Получить общий секрет у двух участников](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#scenario-monocypher-shared-secret)
- [Проверить подпись и обнаружить подмену сообщения](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#scenario-monocypher-signed-message)

### Очистка секретов

Очистка удаляет значение из указанного буфера перед его повторным использованием или освобождением.

`buffer`/`pnt` — адрес очищаемого участка, `size`/`len` — его длина в байтах. `sodium_stackzero` получает только число очищаемых байтов стека.

- [`crypto\crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L178)

  Обнулить переданный buffer так, чтобы compiler не мог удалить это обнуление при оптимизации.

  **Форма вызова [`apr_crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L178):**

  ```lm2
  crypto\apr_util\crypto_memzero(input_buffer input_size)
  ```

  **Реализация C:** [apr_crypto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-155)

  Источник: [apr_crypto.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-190) · [Адаптер LMX: crypto.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-170) · [apr_crypto.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-197) · [Адаптер LMX: crypto.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_23fe10a3d3c364cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\memzero`](../../docs/core_catalog/bindings/crypto.lm2#L6591)

  LCOV_EXCL_STOP

  **Форма вызова [`sodium_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L6591):**

  ```lm2
  crypto\libsodium\memzero(input_pnt input_len)
  ```

  <a id="worked-capi_389c19e5a11ae6ca"></a>
  **Пример на LMX · `sodium_memzero`**

  Посчитаем вызовы `memzero` при обработке очередного элемента.

  ```lm2
  if: hasItem
      crypto\libsodium\memzero(pnt len)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [utils.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-123)

  Источник: [utils.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-120) · [utils.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6584)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_389c19e5a11ae6ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L2238)

  **Форма вызова [`sodium_stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L2238):**

  ```lm2
  crypto\libsodium\stackzero(input_len)
  ```

  **Реализация C:** [utils.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-157)

  Источник: [utils.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9d01efda56ef8ca4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Память с контролем доступа

Операции выделяют, блокируют и защищают память; освобождение выполняют после завершения работы с данными.

| Аргументы | Назначение и применение |
| --- | --- |
| `ptr`, `addr`, `len` | Адрес выделенного блока или защищаемого диапазона; `len` — длина диапазона в байтах для lock/unlock. `mprotect_*` меняет права на блок, полученный выделителем sodium. |
| `size`, `count` | `malloc` получает число байт; `allocarray` — `count` элементов по `size` байт. |
| `calloc_func`, `free_func` | Пара функций выделения обнулённой памяти и освобождения для Mbed TLS. |

- [`crypto\mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L22848)

  **Форма вызова [`mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L22848):**

  ```lm2
  crypto\mbedtls\mbedtls_free(input_ptr)
  ```

  **Реализация C:** [platform.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-52)

  Источник: [platform.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:22844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22844)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e1c4e7f30e3f3d0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L22368)

  Освободите mutex для обеспечения потокобезопасности и очистите оставшуюся memory.

  **Форма вызова [`mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L22368):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_free()
  ```

  **Реализация C:** [memory_buffer_alloc.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=ru#line-602)

  Источник: [memory_buffer_alloc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363) · [memory_buffer_alloc.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac387f3c0e2ec5eb).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L12461)

  Эта function динамически устанавливает function управления memory, используемые библиотекой, во время выполнения.

  **Результат:** `0.`

  **Форма вызова [`mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L12461):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_calloc_free(input_calloc_func input_free_func)
  ```

  <a id="worked-capi_249e120be9073bff"></a>
  **Пример на LMX · `mbedtls_platform_set_calloc_free`**

  Сверим ответ `mbedtls_platform_set_calloc_free` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_platform_set_calloc_free(calloc_func free_func)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [platform.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-57)

  Источник: [platform.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-151) · [Адаптер LMX: crypto.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12452) · [platform.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-160) · [Адаптер LMX: crypto.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_249e120be9073bff).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L22388)

  Деинициализация библиотеки.

  **Фрагмент исходного примера:**

  ```c

      /* Run the demo */
      PSA_CHECK(hmac_demo());

      /* Deinitialize the PSA crypto library. */
      mbedtls_psa_crypto_free();

  exit:
      return status == PSA_SUCCESS ? EXIT_SUCCESS : EXIT_FAILURE;
  }

  #endif
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L22388):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_crypto_free()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function очищает все данные, связанные со слоем PSA, включая все хранилище ключей.
  Эта function не является thread-safe, она очищает каждый слот ключа независимо от состояния и количества считывателей. Его следует вызывать только тогда, когда ни один слот не используется.

  Это расширение Mbed TLS.

  </details>

  **Реализация C:** [psa_crypto.c:8403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8403)

  Источник: [crypto_extra.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-232) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363) · [crypto_extra.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-242) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fd9ac983416ebc3d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L22394)

  Бесплатные глобальные mutex.

  **Форма вызова [`mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L22394):**

  ```lm2
  crypto\mbedtls\mbedtls_threading_free_alt()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Бесплатные глобальные mutex

  </details>

  **Реализация C:** [threading.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=ru#line-159)

  Источник: [threading.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=ru#line-156) · [threading.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fthreading.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_093e2d69c5980e26).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L8707)

  **Форма вызова [`sodium_allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L8707):**

  ```lm2
  crypto\libsodium\allocarray(input_count input_size)
  ```

  **Реализация C:** [utils.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-660)

  Источник: [utils.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-154) · [Адаптер LMX: crypto.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8701)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0bdc4cae31a5f6ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\free`](../../docs/core_catalog/bindings/crypto.lm2#L8484)

  **Форма вызова [`sodium_free`](../../docs/core_catalog/bindings/crypto.lm2#L8484):**

  ```lm2
  crypto\libsodium\free(input_ptr)
  ```

  **Реализация C — варианты исходников:** [utils.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-671) · [utils.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-677)

  Источник: [utils.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-157) · [Адаптер LMX: crypto.lm2:8480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9324cacd5eb5c486).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\malloc`](../../docs/core_catalog/bindings/crypto.lm2#L2248)

  предупреждение: sodium_malloc() и sodium_allocarray() не являются function распределения общего назначения.

  **Форма вызова [`sodium_malloc`](../../docs/core_catalog/bindings/crypto.lm2#L2248):**

  ```lm2
  crypto\libsodium\malloc(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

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

  </details>

  **Реализация C:** [utils.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-647)

  Источник: [utils.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2242) · [utils.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-151) · [Адаптер LMX: crypto.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b457e144ef0bce0e).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mlock`](../../docs/core_catalog/bindings/crypto.lm2#L6574)

  **Форма вызова [`sodium_mlock`](../../docs/core_catalog/bindings/crypto.lm2#L6574):**

  ```lm2
  crypto\libsodium\mlock(input_addr input_len)
  ```

  **Реализация C:** [utils.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-440)

  Источник: [utils.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-111) · [Адаптер LMX: crypto.lm2:6567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_03697c8e597209c5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L8466)

  **Форма вызова [`sodium_mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L8466):**

  ```lm2
  crypto\libsodium\mprotect_noaccess(input_ptr)
  ```

  **Реализация C:** [utils.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-734)

  Источник: [utils.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-160) · [Адаптер LMX: crypto.lm2:8461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_69ee2d858cbb870a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L8471)

  **Форма вызова [`sodium_mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L8471):**

  ```lm2
  crypto\libsodium\mprotect_readonly(input_ptr)
  ```

  **Реализация C:** [utils.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-740)

  Источник: [utils.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-163) · [Адаптер LMX: crypto.lm2:8461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_73035ab3af21ae9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L8476)

  **Форма вызова [`sodium_mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L8476):**

  ```lm2
  crypto\libsodium\mprotect_readwrite(input_ptr)
  ```

  **Реализация C:** [utils.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-746)

  Источник: [utils.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-166) · [Адаптер LMX: crypto.lm2:8461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d0bbf7e9dc7fcec4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\munlock`](../../docs/core_catalog/bindings/crypto.lm2#L6580)

  **Форма вызова [`sodium_munlock`](../../docs/core_catalog/bindings/crypto.lm2#L6580):**

  ```lm2
  crypto\libsodium\munlock(input_addr input_len)
  ```

  **Реализация C:** [utils.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=ru#line-456)

  Источник: [utils.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-114) · [Адаптер LMX: crypto.lm2:6567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_014c5d752a960059).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
