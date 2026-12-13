# Криптографические хеши

Криптографические хеши — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Хеш преобразует сообщение произвольной длины в результат заданного размера. Однократная форма принимает весь вход; потоковая — состояние и последовательные части. Размер результата и наличие ключа зависят от выбранного семейства.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2136) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L9986) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L25774) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-hashing"></a>
## Криптографические хеши

### BLAKE2 и настраиваемый хеш

Параметры семейства задают размер результата; keyed-формы дополнительно принимают ключ.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state` | Состояние BLAKE2b; init фиксирует длину хеша и ключ, update добавляет части, final записывает результат. |
| `message`, `message_size`, `in`, `inlen` | Входные байты и длина сообщения в байтах. |
| `hash`, `hash_size`, `out`, `outlen` | Буфер результата выбранной длины. Monocypher допускает 1…64 байта; границы libsodium generichash возвращают bytes_min/bytes_max. |
| `key`, `key_size`, `keylen`, `k`, `salt`, `personal` | Optional `key` включает keyed hashing; `salt`/`personal` — отдельные фиксированные поля BLAKE2b. Размеры задаются аргументами или size-функциями семейства. |

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L26317)

  **Форма вызова [`crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L26317):**

  ```lm2
  crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-650)

  Источник: [monocypher.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-126) · [Адаптер LMX: crypto.lm2:26306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26306)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_5e60129d361b6c2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:126 (monocypher: crypto_blake2b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-126) · [Адаптер LMX: crypto.lm2:26306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26306)

  <a id="scenario-monocypher-blake2b-stream"></a>
  **Сверить BLAKE2b по известному вектору и по частям**

  Вычислим 32-байтный BLAKE2b сообщения «abc» одним вызовом и двумя обновлениями: сначала «a», затем «bc».

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherBlake2bStream:
      return: int
      run:
          []uint8_t: message := [97 98 99]
          []uint8_t: expected := [0xbd 0xdd 0x81 0x3c 0x63 0x42 0x39 0x72 0x31 0x71 0xef 0x3f 0xee 0x98 0x57 0x9b 0x94 0x96 0x4e 0x3b 0xb1 0xcb 0x3e 0x42 0x72 0x62 0xc8 0xc0 0x68 0xd5 0x23 0x19]
          [32]uint8_t: direct
          [32]uint8_t: streamed
          crypto\monocypher\crypto_blake2b_ctx: state
          crypto\crypto_blake2b(@direct[0] 32 @message[0] 3)
          crypto\crypto_blake2b_init(@state 32)
          crypto\crypto_blake2b_update(@state @message[0] 1)
          crypto\crypto_blake2b_update(@state @message[1] 2)
          crypto\crypto_blake2b_final(@state @streamed[0])
          if: crypto\crypto_verify32(@direct[0] @expected[0]) != 0
              return: 1
          if: crypto\crypto_verify32(@streamed[0] @expected[0]) != 0
              return: 1
          Standard\puts("monocypher-blake2b-stream: ok")
          return: 0
  ```

  Оба способа дают один известный хеш, начинающийся с BDDD813C. Размер результата задаётся при инициализации, а final завершает состояние потока.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.lm3&lang=ru&ref=main#line-1)

- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L26064)

  **Форма вызова [`crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L26064):**

  ```lm2
  crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
  ```

  **Реализация C:** [monocypher.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-628)

  Источник: [monocypher.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:26057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26057)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_c2e3c77fe7175bf2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:149 (monocypher: crypto_blake2b_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:26057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26057)

- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L26076)

  **Форма вызова [`crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L26076):**

  ```lm2
  crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
  ```

  **Реализация C:** [monocypher.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-555)

  Источник: [monocypher.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:26069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26069)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_de7d476f373255e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:144 (monocypher: crypto_blake2b_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:26069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26069)

- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L26360)

  **Форма вызова [`crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L26360):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-640)

  Источник: [monocypher.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26345)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8951e2d212bfaa25).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:129 (monocypher: crypto_blake2b_keyed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26345)

- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L26092)

  **Форма вызова [`crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L26092):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
  ```

  **Реализация C:** [monocypher.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-531)

  Источник: [monocypher.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-145) · [Адаптер LMX: crypto.lm2:26081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26081)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_e88c50881d8249e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:145 (monocypher: crypto_blake2b_keyed_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-145) · [Адаптер LMX: crypto.lm2:26081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26081)

- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L26052)

  **Форма вызова [`crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L26052):**

  ```lm2
  crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-560)

  Источник: [monocypher.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-147) · [Адаптер LMX: crypto.lm2:26042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26042)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4e926c77875958ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:147 (monocypher: crypto_blake2b_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-147) · [Адаптер LMX: crypto.lm2:26042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26042)

- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L5876)

  **Форма вызова [`crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L5876):**

  ```lm2
  crypto\libsodium\crypto_generichash(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  **Реализация C:** [crypto_generichash.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-54)

  Источник: [crypto_generichash.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:5861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5861)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c8a6c632c84db84a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L5886)

  **Форма вызова [`crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L5886):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  **Реализация C:** [generichash_blake2b.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-12)

  Источник: [crypto_generichash_blake2b.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-73) · [Адаптер LMX: crypto.lm2:5861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5861)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d806aa9ec556a34b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260)

  **Форма вызова [`crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes()
  ```

  **Реализация C:** [generichash_blake2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-15)

  Источник: [crypto_generichash_blake2b.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_72b3843556087515).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7265)

  **Форма вызова [`crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7265):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_max()
  ```

  **Реализация C:** [generichash_blake2.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-10)

  Источник: [crypto_generichash_blake2b.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f9e82d6aa8a7d7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7270)

  **Форма вызова [`crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7270):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_min()
  ```

  **Реализация C:** [generichash_blake2.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-5)

  Источник: [crypto_generichash_blake2b.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e6b416c7ee16636b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L3049)

  **Форма вызова [`crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L3049):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_final(input_state input_out input_outlen)
  ```

  **Реализация C:** [generichash_blake2b.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-104)

  Источник: [crypto_generichash_blake2b.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-110) · [Адаптер LMX: crypto.lm2:3040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3040)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3f4abf1f7e8a0eb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L3021)

  **Форма вызова [`crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L3021):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init(input_state input_key input_keylen input_outlen)
  ```

  **Реализация C:** [generichash_blake2b.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-46)

  Источник: [crypto_generichash_blake2b.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:3010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3010)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48d556df15562733).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L3005)

  **Форма вызова [`crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L3005):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init_salt_personal(input_state input_key input_keylen input_outlen input_salt input_personal)
  ```

  **Реализация C:** [generichash_blake2b.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-69)

  Источник: [crypto_generichash_blake2b.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-96) · [Адаптер LMX: crypto.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_09290d29072afe9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275)

  **Форма вызова [`crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes()
  ```

  **Реализация C:** [generichash_blake2.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-30)

  Источник: [crypto_generichash_blake2b.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_37e756dafb32657b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7280)

  **Форма вызова [`crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7280):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_max()
  ```

  **Реализация C:** [generichash_blake2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-25)

  Источник: [crypto_generichash_blake2b.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9615c21f0ae27bdd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7285)

  **Форма вызова [`crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7285):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_min()
  ```

  **Реализация C:** [generichash_blake2.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-20)

  Источник: [crypto_generichash_blake2b.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5cf782cf8c7c8182).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8814)

  **Форма вызова [`crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8814):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keygen(input_k)
  ```

  **Реализация C:** [generichash_blake2.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-52)

  Источник: [crypto_generichash_blake2b.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-115) · [Адаптер LMX: crypto.lm2:8810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8810)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2df59edb54659bf3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290)

  **Форма вызова [`crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_personalbytes()
  ```

  **Реализация C:** [generichash_blake2.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-40)

  Источник: [crypto_generichash_blake2b.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bde5f69321a76126).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5856)

  **Форма вызова [`crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5856):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_salt_personal(input_out input_outlen input_in input_inlen input_key input_keylen input_salt input_personal)
  ```

  **Реализация C:** [generichash_blake2b.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-28)

  Источник: [crypto_generichash_blake2b.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:5837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5837)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4063df9357bae65c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7295)

  **Форма вызова [`crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7295):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_saltbytes()
  ```

  **Реализация C:** [generichash_blake2.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-35)

  Источник: [crypto_generichash_blake2b.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cdcf74da9d8e831e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7300)

  **Форма вызова [`crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7300):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_statebytes()
  ```

  **Реализация C:** [generichash_blake2.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-45)

  Источник: [crypto_generichash_blake2b.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e71cf5c8a43e194).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L3035)

  **Форма вызова [`crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L3035):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [generichash_blake2b.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-95)

  Источник: [crypto_generichash_blake2b.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-104) · [Адаптер LMX: crypto.lm2:3026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_54f52e316d308e19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7305)

  **Форма вызова [`crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7305):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes()
  ```

  <a id="worked-capi_28e5aa1bee01d7ed"></a>
  **Пример на LMX · `crypto_generichash_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_generichash_bytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_generichash_bytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_generichash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-18)

  Источник: [crypto_generichash.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_28e5aa1bee01d7ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7310)

  **Форма вызова [`crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7310):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_max()
  ```

  **Реализация C:** [crypto_generichash.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-12)

  Источник: [crypto_generichash.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-22) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a17499bfce61233).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7315)

  **Форма вызова [`crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7315):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_min()
  ```

  **Реализация C:** [crypto_generichash.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-6)

  Источник: [crypto_generichash.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63f80d14249275be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L3093)

  **Форма вызова [`crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L3093):**

  ```lm2
  crypto\libsodium\crypto_generichash_final(input_state input_out input_outlen)
  ```

  **Реализация C:** [crypto_generichash.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-80)

  Источник: [crypto_generichash.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:3084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3084)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55211ebc650d742e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L3065)

  **Форма вызова [`crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L3065):**

  ```lm2
  crypto\libsodium\crypto_generichash_init(input_state input_key input_keylen input_outlen)
  ```

  **Реализация C:** [crypto_generichash.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-62)

  Источник: [crypto_generichash.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-60) · [Адаптер LMX: crypto.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ae3b449211c373f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7320)

  **Форма вызова [`crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7320):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes()
  ```

  **Реализация C:** [crypto_generichash.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-36)

  Источник: [crypto_generichash.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a6440a958585e948).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7325)

  **Форма вызова [`crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7325):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_max()
  ```

  **Реализация C:** [crypto_generichash.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-30)

  Источник: [crypto_generichash.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_98b5e18c9b1476f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7330)

  **Форма вызова [`crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7330):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_min()
  ```

  **Реализация C:** [crypto_generichash.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-24)

  Источник: [crypto_generichash.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5aa1648340c067c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8805)

  **Форма вызова [`crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8805):**

  ```lm2
  crypto\libsodium\crypto_generichash_keygen(input_k)
  ```

  **Реализация C:** [crypto_generichash.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-88)

  Источник: [crypto_generichash.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-77) · [Адаптер LMX: crypto.lm2:8801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8801)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de3b10edf5ccb5fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6638)

  **Форма вызова [`crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6638):**

  ```lm2
  crypto\libsodium\crypto_generichash_primitive()
  ```

  **Реализация C:** [crypto_generichash.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-42)

  Источник: [crypto_generichash.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3b43a6c244ba6260).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7335)

  **Форма вызова [`crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7335):**

  ```lm2
  crypto\libsodium\crypto_generichash_statebytes()
  ```

  **Реализация C:** [crypto_generichash.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-48)

  Источник: [crypto_generichash.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f36cc9305a2e29d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L3079)

  **Форма вызова [`crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L3079):**

  ```lm2
  crypto\libsodium\crypto_generichash_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [crypto_generichash.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-71)

  Источник: [crypto_generichash.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:3070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a56ccc7ef5044c09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Контексты хеширования и проверки хеша

Общие операции выбирают алгоритм, накапливают входные данные и получают или сравнивают итог.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Состояние `hash` сохраняет вычисление между update и finish; clone получает отдельные источник и назначение. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | Идентификатор или descriptor выбирает `hash`; Mbed TLS setup использует `hmac` для подготовки `hmac`-возможности контекста. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Вход — байты с длиной либо файл `path`. `internal_process` RIPEMD-160 получает один полный блок. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish записывает `hash` в буфер заданной ёмкости; compare/verify читает ожидаемый `hash`. `hash_length` сообщает длину или задаёт её в форме verify. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4277)

  **Форма вызова [`crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4277):**

  ```lm2
  crypto\libsodium\crypto_hash(input_out input_in input_inlen)
  ```

  **Реализация C:** [crypto_hash.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-11)

  Источник: [crypto_hash.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4268) · [crypto_hash.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5d8e52e8566b5e2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7340)

  **Форма вызова [`crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7340):**

  ```lm2
  crypto\libsodium\crypto_hash_bytes()
  ```

  **Реализация C:** [crypto_hash.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-5)

  Источник: [crypto_hash.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00579edfd8132c1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6643)

  **Форма вызова [`crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6643):**

  ```lm2
  crypto\libsodium\crypto_hash_primitive()
  ```

  **Реализация C:** [crypto_hash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-18)

  Источник: [crypto_hash.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d349983683efb6ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L19060)

  RIPEMD-160  Блок данных процесса (только для внутреннего использования)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L19060):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_ripemd160_process(input_ctx input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обработать один блок

  </details>

  **Реализация C:** [ripemd160.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-69)

  Источник: [ripemd160.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-66) · [ripemd160.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:19051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_505a6f56bf5019c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L13827)

  Эта function вычисляет дайджест сообщения buffer в соответствии с настраиваемым алгоритмом дайджеста сообщения за один вызов.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L13827):**

  ```lm2
  crypto\mbedtls\mbedtls_md(input_md_info input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат рассчитывается как Выход = message_digest (input buffer).

  </details>

  **Реализация C:** [md.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-685)

  Источник: [md.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-318) · [Адаптер LMX: crypto.lm2:13813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13813) · [md.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-337) · [Адаптер LMX: crypto.lm2:13813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13813)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c3918559f4ddfa8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17983)

  Эта function клонирует состояние context дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_MD_FEATURE_UNAVAILABLE, если оба context не используют один и тот же механизм. Этого можно избежать, переместив вызов psa_crypto_init() перед первым вызовом mbedtls_md_setup().

  **Форма вызова [`mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17983):**

  ```lm2
  crypto\mbedtls\mbedtls_md_clone(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Перед вызовом этой function необходимо вызвать mbedtls_md_setup() для `dst`.

  Примечание. Два context должны иметь один и тот же type, например, оба — SHA-256.

  . Предупреждение: эта function клонирует состояние дайджеста сообщения, а не состояние HMAC.

  </details>

  **Реализация C:** [md.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-334)

  Источник: [md.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:17972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17972) · [md.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-223) · [Адаптер LMX: crypto.lm2:17972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e900febdba2aac9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L13700)

  Эта function вычисляет результат контрольной суммы дайджеста сообщения для содержимого предоставленного файла.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_FILE_IO_ERROR при ошибке ввода-вывода при доступе к файлу, указанному `path.`.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если `md_info` был NULL.

  **Форма вызова [`mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L13700):**

  ```lm2
  crypto\mbedtls\mbedtls_md_file(input_md_info input_path input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат рассчитывается как Выход = message_digest(содержимое файла).

  </details>

  **Реализация C:** [md.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-919)

  Источник: [md.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-389) · [Адаптер LMX: crypto.lm2:13688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13688) · [md.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-407) · [Адаптер LMX: crypto.lm2:13688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_019bd87bfba84611).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18015)

  Эта function завершает операцию дайджеста и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18015):**

  ```lm2
  crypto\mbedtls\mbedtls_md_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function после вызова mbedtls_md_starts(), за которым последует любое количество вызовов mbedtls_md_update().
  После этого вы можете либо очистить context с помощью mbedtls_md_free(), либо вызвать mbedtls_md_starts(), чтобы повторно использовать context для другой операции дайджеста с тем же алгоритмом.

  </details>

  **Реализация C:** [md.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-627)

  Источник: [md.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-297) · [Адаптер LMX: crypto.lm2:18006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18006) · [md.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-316) · [Адаптер LMX: crypto.lm2:18006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18006)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2421f501f242ae0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L23724)

  Эта function очищает внутреннюю structure `ctx` и любую встроенную внутреннюю structure, но не освобождает сам ctx.

  **Фрагмент исходного примера:**

  ```c
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg2", out, mbedtls_md_get_size(info));

  exit:
      mbedtls_md_free(&ctx);
      mbedtls_platform_zeroize(out, sizeof(out));

      return ret;
  }

  int main(void)
  {
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L23724):**

  ```lm2
  crypto\mbedtls\mbedtls_md_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы вызвали mbedtls_md_setup() для `ctx`, вы должны вызвать mbedtls_md_free(), когда вы больше не используете context.
  Вызов этой function, если вы ранее вызывали mbedtls_md_init() и ничего больше, не является обязательным.
  Вы не должны вызывать эту function, если вы не вызывали mbedtls_md_init().

  </details>

  **Реализация C:** [md.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-261)

  Источник: [md.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-161) · [Адаптер LMX: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23717) · [md.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-174) · [Адаптер LMX: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_934cceda0091a734).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22806)

  Эта function возвращает имя дайджеста сообщения для заданной информационной structure дайджеста сообщения.

  **Результат:** Имя дайджеста сообщения.

  **Форма вызова [`mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22806):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_name(input_md_info)
  ```

  **Реализация C:** [md.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-893)

  Источник: [md.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-364) · [Адаптер LMX: crypto.lm2:22799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22799) · [md.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-373) · [Адаптер LMX: crypto.lm2:22799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b0e70bda7841c6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L22828)

  Эта function извлекает размер дайджеста сообщения из информационной structure дайджеста сообщения.

  **Результат:** Размер вывода дайджеста сообщения в byte.

  **Фрагмент исходного примера:**

  ```c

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
  print_buf("msg2", out, mbedtls_md_get_size(info));
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L22828):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size(input_md_info)
  ```

  **Реализация C:** [md.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-746)

  Источник: [md.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-226) · [Адаптер LMX: crypto.lm2:22821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22821) · [md.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-235) · [Адаптер LMX: crypto.lm2:22821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4febc6afb8366bc4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10961)

  Эта function дает размер дайджеста сообщения, связанный с type дайджеста сообщения.

  **Результат:** Размер вывода дайджеста сообщения в byte или 0, если type дайджеста сообщения неизвестен.

  **Форма вызова [`mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10961):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size_from_type(input_md_type)
  ```

  <a id="worked-capi_3526697e9aa236d2"></a>
  **Пример на LMX · `mbedtls_md_get_size_from_type`**

  Сверим ответ `mbedtls_md_get_size_from_type` с контрольным значением `expected` того же типа.

  ```lm2
  uchar: observed := crypto\mbedtls\mbedtls_md_get_size_from_type(md_type)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [md.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-246) · [Адаптер LMX: crypto.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10954)

  Источник: [md.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-237) · [Адаптер LMX: crypto.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10954) · [md.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-246) · [Адаптер LMX: crypto.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3526697e9aa236d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22817)

  Эта function извлекает type дайджеста сообщения из информационной structure дайджеста сообщения.

  **Результат:** type дайджеста сообщения.

  **Форма вызова [`mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22817):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_type(input_md_info)
  ```

  **Реализация C:** [md.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-755)

  Источник: [md.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-251) · [Адаптер LMX: crypto.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22810) · [md.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-260) · [Адаптер LMX: crypto.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22810)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f53116bade0c7f97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L22794)

  Эта function возвращает информацию о дайджесте сообщения из заданного context.

  **Результат:** Информация дайджеста сообщения, связанная с `ctx.`
  `NULL` , если `ctx`: `NULL.`.

  **Форма вызова [`mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L22794):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_ctx(input_ctx)
  ```

  **Реализация C:** [md.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-908)

  Источник: [md.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-375) · [Адаптер LMX: crypto.lm2:22786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22786) · [md.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-385) · [Адаптер LMX: crypto.lm2:22786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22786)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d8d94da08f2801f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10042)

  Эта function возвращает информацию о дайджесте сообщения, связанную с данным именем дайджеста.

  **Результат:** Информация о дайджесте сообщения, связанная с `md_name.`
  NULL , если соответствующая информация о дайджесте сообщения не найдена.

  **Форма вызова [`mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10042):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_string(input_md_name)
  ```

  **Реализация C:** [md.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-878)

  Источник: [md.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-353) · [Адаптер LMX: crypto.lm2:10034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10034) · [md.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-362) · [Адаптер LMX: crypto.lm2:10034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10034)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7c435961b900b46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10950)

  Эта function возвращает информацию о дайджесте сообщения, связанную с данным type дайджеста.

  **Результат:** Информация о дайджесте сообщения, связанная с `md_type.`
  NULL , если соответствующая информация о дайджесте сообщения не найдена.

  **Фрагмент исходного примера:**

  ```c

  mbedtls_md_init(&ctx);

  /* prepare context and load key */
  // the last argument to setup is 1 to enable HMAC (not just hashing)
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10950):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_type(input_md_type)
  ```

  **Реализация C:** [md.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-139)

  Источник: [md.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-140) · [Адаптер LMX: crypto.lm2:10942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10942) · [md.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:10942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0075fb115fb5cc43).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731)

  Эта function инициализирует context дайджеста сообщения, не привязывая его к определенному алгоритму дайджеста сообщения.

  **Фрагмент исходного примера:**

  ```c
  const mbedtls_md_type_t alg = MBEDTLS_MD_SHA256;
  unsigned char out[MBEDTLS_MD_MAX_SIZE]; // safe but not optimal

  mbedtls_md_context_t ctx;

  mbedtls_md_init(&ctx);

  /* prepare context and load key */
  // the last argument to setup is 1 to enable HMAC (not just hashing)
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731):**

  ```lm2
  crypto\mbedtls\mbedtls_md_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function всегда следует вызывать первой. Он подготавливает context для mbedtls_md_setup() для binding его к алгоритму дайджеста сообщений.

  </details>

  **Реализация C:** [md.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-255)

  Источник: [md.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-151) · [Адаптер LMX: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23717) · [md.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-159) · [Адаптер LMX: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_636b128c08ddfed9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L21911)

  Эта function возвращает список дайджестов, поддерживаемых общим модулем дайджеста.

  **Результат:** Статически выделенный array дайджестов. Каждый элемент в возвращаемом списке представляет собой integer, принадлежащее перечислению дайджеста сообщения #mbedtls_md_type_t.
  Последняя запись — 0.

  **Форма вызова [`mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L21911):**

  ```lm2
  crypto\mbedtls\mbedtls_md_list()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Список начинается с самых сильных доступных хэшей.

  </details>

  **Реализация C:** [md.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-830)

  Источник: [md.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-340) · [Адаптер LMX: crypto.lm2:21896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21896) · [md.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-351) · [Адаптер LMX: crypto.lm2:21896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d052f623c320b3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10938)

  Эта function возвращает идентификатор алгоритма PSA, связанный с данным type дайджеста.

  **Результат:** Идентификатор алгоритма PSA, связанный с `md_type`, независимо от того, поддерживается он или нет.

  **Форма вызова [`mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10938):**

  ```lm2
  crypto\mbedtls\mbedtls_md_psa_alg_from_type(input_md_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: если `md_type` равен `MBEDTLS_MD_NONE`, эта function вернет не `PSA_ALG_NONE`, а неверный алгоритм.

  предупреждение: эта function не проверяет, поддерживается ли алгоритм, она всегда возвращает соответствующий идентификатор.

  </details>

  **Реализация в заголовке:** [psa_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10931)

  Источник: [psa_util.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-106) · [Адаптер LMX: crypto.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10931) · [psa_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5439f7bf1522f2cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18001)

  Эта function выбирает используемый алгоритм дайджеста сообщения и выделяет внутренние structure.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_MD_ALLOC_FAILED при сбое выделения memory.

  **Фрагмент исходного примера:**

  ```c
  mbedtls_md_init(&ctx);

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

  **Форма вызова [`mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18001):**

  ```lm2
  crypto\mbedtls\mbedtls_md_setup(input_ctx input_md_info input_hmac)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать после mbedtls_md_init() или mbedtls_md_free(). Делает необходимым вызвать mbedtls_md_free() позже.

  </details>

  **Реализация C:** [md.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-418)

  Источник: [md.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-177) · [Адаптер LMX: crypto.lm2:17988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17988) · [md.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-197) · [Адаптер LMX: crypto.lm2:17988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6a5ed46942b97c49).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23713)

  Эта function запускает вычисление дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23713):**

  ```lm2
  crypto\mbedtls\mbedtls_md_starts(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы должны вызвать эту function после настройки context с помощью mbedtls_md_setup() и перед передачей данных с помощью mbedtls_md_update().

  </details>

  **Реализация C:** [md.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-510)

  Источник: [md.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-262) · [Адаптер LMX: crypto.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23699) · [md.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-276) · [Адаптер LMX: crypto.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00245f351c88900d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22178)

  Эта function возвращает заданный type дайджеста, связанный с идентификатором алгоритма PSA.

  **Результат:** type MD, связанный с `psa_alg`, независимо от того, поддерживается он или нет.

  **Форма вызова [`mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22178):**

  ```lm2
  crypto\mbedtls\mbedtls_md_type_from_psa_alg(input_psa_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function не проверяет, поддерживается ли алгоритм, она всегда возвращает соответствующий идентификатор.

  </details>

  **Реализация в заголовке:** [psa_util.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-138) · [Адаптер LMX: crypto.lm2:22171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22171)

  Источник: [psa_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-126) · [Адаптер LMX: crypto.lm2:22171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22171) · [psa_util.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-138) · [Адаптер LMX: crypto.lm2:22171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f76792e9abcce007).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17926)

  Эта function передает input buffer в текущие вычисления дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17926):**

  ```lm2
  crypto\mbedtls\mbedtls_md_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы должны вызвать mbedtls_md_starts() перед вызовом этой function. Вы можете вызывать эту function несколько раз.
  После этого вызовите mbedtls_md_finish().

  </details>

  **Реализация C:** [md.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-571)

  Источник: [md.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-278) · [Адаптер LMX: crypto.lm2:17906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17906) · [md.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-295) · [Адаптер LMX: crypto.lm2:17906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17906)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f1433d950cf3449).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L11798)

  Выход = RIPEMD-160( input buffer)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L11798):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160(input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вывод = RIPEMD-160( input buffer)

  </details>

  **Реализация C:** [ripemd160.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-373)

  Источник: [ripemd160.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-370) · [ripemd160.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-108) · [Адаптер LMX: crypto.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d092b325eaa8d1b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19088)

  Клонировать (состояние) context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19088):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_clone(input_dst input_src)
  ```

  **Реализация C:** [ripemd160.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-42)

  Источник: [ripemd160.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:19081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19081) · [ripemd160.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:19081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19081)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9a20283a3565c8d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19102)

  RIPEMD-160 финальный дайджест

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19102):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_finish(input_ctx input_output)
  ```

  **Реализация C:** [ripemd160.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-327)

  Источник: [ripemd160.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-86) · [Адаптер LMX: crypto.lm2:19093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19093) · [ripemd160.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-94) · [Адаптер LMX: crypto.lm2:19093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19093)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee0abe73fa8af672).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L23913)

  Очистить context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L23913):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_free(input_ctx)
  ```

  **Реализация C:** [ripemd160.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-33)

  Источник: [ripemd160.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-48) · [Адаптер LMX: crypto.lm2:23908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23908) · [ripemd160.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-53) · [Адаптер LMX: crypto.lm2:23908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23908)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_87b47935e48c4321).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L23919)

  Инициализировать context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L23919):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RIPEMD-160 algorithm был разработан RIPE в 1996
  http://homes.esat.kuleuven.be/~bosselae/mbedtls_ripemd160.html
  http://ehash.iaik.tugraz.at/wiki/RIPEMD-160.

  </details>

  **Реализация C:** [ripemd160.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-28)

  Источник: [ripemd160.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-8) · [ripemd160.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:23908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23908)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d2f953e9a54d93e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_self_test(input_verbose)
  ```

  **Реализация C:** [ripemd160.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-446)

  Источник: [ripemd160.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-443) · [ripemd160.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-123) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_58d28472cbd6864e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23904)

  RIPEMD-160  Настройка context

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23904):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_starts(input_ctx)
  ```

  **Реализация C:** [ripemd160.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-51)

  Источник: [ripemd160.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-64) · [Адаптер LMX: crypto.lm2:23897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23897) · [ripemd160.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:23897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23897)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1c1ba001f42cc30f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L19076)

  RIPEMD-160 buffer процесса

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L19076):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_update(input_ctx input_input input_ilen)
  ```

  **Реализация C:** [ripemd160.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-266)

  Источник: [ripemd160.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-73) · [Адаптер LMX: crypto.lm2:19065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19065) · [ripemd160.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-82) · [Адаптер LMX: crypto.lm2:19065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19065)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0149aca2a0c79e4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L22167)

  Проверьте, способен ли PSA обрабатывать указанный алгоритм хеширования.

  **Результат:** 1, если PSA может обрабатывать `hash_alg`, 0 , в противном случае.

  **Форма вызова [`psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L22167):**

  ```lm2
  crypto\mbedtls\psa_can_do_hash(input_hash_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это означает, что ядро PSA было построено с использованием соответствующего набора PSA_WANT_ALG_xxx и что psa_crypto_init уже был вызван.

  примечание: При использовании встроенной версии ядра PSA (т.е.
  #MBEDTLS_PSA_CRYPTO_C установлен), на данный момент эта function проверяет только состояние подсистемы драйвера, а не алгоритма.
  Это может быть улучшено в будущем.

  </details>

  **Реализация C:** [psa_crypto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-287)

  Источник: [crypto_extra.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-766) · [Адаптер LMX: crypto.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22160) · [crypto_extra.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-780) · [Адаптер LMX: crypto.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22160)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc6d82ccbdc14de7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24071)

  Прервать хеш-операцию.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24071):**

  ```lm2
  crypto\mbedtls\psa_hash_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_hash_setup().

  Вы можете вызвать эту function в любое время после инициализации object операции одним из method, описанных в #psa_hash_operation_t.

  В частности, вызов psa_hash_abort() после завершения операции вызовом psa_hash_abort(), psa_hash_finish()  или psa_hash_verify() безопасен и не имеет никакого эффекта.

  </details>

  **Реализация C:** [psa_crypto.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2377)

  Источник: [crypto.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1121) · [Адаптер LMX: crypto.lm2:24061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24061) · [crypto.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1146) · [Адаптер LMX: crypto.lm2:24061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9702a6908145c2a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L14338)

  Клонировать хеш-операцию.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE Состояние `source_operation` недопустимо (оно должно быть активно), либо состояние `target_operation` недопустимо (оно должно быть неактивно), либо библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L14338):**

  ```lm2
  crypto\mbedtls\psa_hash_clone(input_source_operation input_target_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function копирует состояние текущей операции хеширования в новый object операции. Другими словами, эта function эквивалентна вызову psa_hash_setup() для `target_operation` с тем же алгоритмом, для которого был настроен `source_operation`, а затем psa_hash_update() для `target_operation` с теми же входными данными, которые были переданы в `source_operation.`. После возврата этой function два object становятся независимыми, т.е. последующие вызовы участие одного из object не влияет на другой object.

  </details>

  **Реализация C:** [psa_crypto.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2597)

  Источник: [crypto.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1148) · [Адаптер LMX: crypto.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14323) · [crypto.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1175) · [Адаптер LMX: crypto.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14323)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8e3aed226ba5b25).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L12814)

  Вычислите хэш (дайджест) сообщения и сравните его с эталонным значением.

  **Результат:** #PSA_SUCCESS Ожидаемый хэш идентичен фактическому хешу входных данных.
  #PSA_ERROR_INVALID_SIGNATURE Хэш сообщения был успешно вычислен, но он отличается от ожидаемого.
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L12814):**

  ```lm2
  crypto\mbedtls\psa_hash_compare(input_alg input_input input_input_length input_hash input_hash_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg не поддерживается или не является алгоритмом хеширования.
  input_length или `hash_length` не соответствуют размеру хеша для `alg`.

  </details>

  **Реализация C:** [psa_crypto.c:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2554)

  Источник: [crypto.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-882) · [Адаптер LMX: crypto.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12792) · [crypto.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-910) · [Адаптер LMX: crypto.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12792)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee3e5344a7eb90cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12842)

  Вычислить хэш (дайджест) сообщения.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12842):**

  ```lm2
  crypto\mbedtls\psa_hash_compute(input_alg input_input input_input_length input_hash input_hash_size input_hash_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg не поддерживается или не является алгоритмом хеширования.
  hash_size слишком мал.

  Примечание. Чтобы проверить хэш сообщения на соответствие ожидаемому значению, вместо этого используйте psa_hash_compare().

  </details>

  **Реализация C:** [psa_crypto.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2527)

  Источник: [crypto.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-844) · [Адаптер LMX: crypto.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12819) · [crypto.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-875) · [Адаптер LMX: crypto.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c525885a58630df9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20313)

  Завершить вычисление хеша сообщения.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `hash` слишком мал. Вы можете определить достаточный размер buffer, вызвав #PSA_HASH_LENGTH(`alg`)
  , где `alg` — это вычисляемый алгоритм хэширования.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20313):**

  ```lm2
  crypto\mbedtls\psa_hash_finish(input_operation input_hash input_hash_size input_hash_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_hash_setup() перед вызовом этой function.
  Эта function вычисляет хеш сообщения, сформированного путем объединения входных данных, переданных предыдущим вызовам psa_hash_update().

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_hash_abort().

  предупреждение: приложения не должны вызывать эту function, если они ожидают определенного значения хеша. Вместо этого вызовите psa_hash_verify().
  Помните, что сравнение данных целостности или подлинности, таких как хеш-значения, с такой function, как `memcmp`, рискованно, поскольку время, затраченное на сравнение, может привести к утечке информации о хешированных данных, что может позволить злоумышленнику угадать действительный хэш и тем самым обойти меры безопасности.

  </details>

  **Реализация C:** [psa_crypto.c:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2472)

  Источник: [crypto.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1034) · [Адаптер LMX: crypto.lm2:20293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20293) · [crypto.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1076) · [Адаптер LMX: crypto.lm2:20293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8f2d29dde693ab5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L21966)

  Возвращает начальное значение для object хэш-операции.

  **Форма вызова [`psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L21966):**

  ```lm2
  crypto\mbedtls\psa_hash_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21960)

  Источник: [crypto.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-952) · [Адаптер LMX: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21960) · [crypto.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-954) · [Адаптер LMX: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3256e59710e9a325).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20288)

  Настройте многочастную хэш-операцию.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20288):**

  ```lm2
  crypto\mbedtls\psa_hash_setup(input_operation input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последовательность операций по вычислению хеша (дайджеста сообщения) следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализировать object операции одним из method, описанных в документации для #psa_hash_operation_t, например. #PSA_HASH_OPERATION_INIT.
  -# Вызовите psa_hash_setup(), чтобы указать алгоритм.
  -# Вызовите psa_hash_update() ноль, один или несколько раз, каждый раз передавая фрагмент сообщения. Вычисляемый хэш представляет собой хеш объединения этих сообщений по порядку.
  -# Чтобы вычислить хеш, вызовите psa_hash_finish().
  Чтобы сравнить хэш с ожидаемым значением, вызовите psa_hash_verify().

  Если ошибка возникает на любом этапе после вызова psa_hash_setup(), операцию необходимо будет сбросить вызовом psa_hash_abort(). Приложение может вызвать psa_hash_abort() в любое время после инициализации операции.

  После успешного вызова psa_hash_setup() приложение должно в конечном итоге завершить операцию. Следующие события прекращают
  операция:
  - Успешный вызов psa_hash_finish() или psa_hash_verify().
  - Вызов psa_hash_abort().

  alg не является поддерживаемым алгоритмом хеширования.
  alg не является алгоритмом хеширования.

  </details>

  **Реализация C:** [psa_crypto.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2390)

  Источник: [crypto.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-956) · [Адаптер LMX: crypto.lm2:20272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20272) · [crypto.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1004) · [Адаптер LMX: crypto.lm2:20272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7b09c6411c0f6635).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L20267)

  Добавьте фрагмент сообщения в составную операцию хеширования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L20267):**

  ```lm2
  crypto\mbedtls\psa_hash_update(input_operation input_input input_input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_hash_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_hash_abort().

  </details>

  **Реализация C:** [psa_crypto.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2423)

  Источник: [crypto.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1007) · [Адаптер LMX: crypto.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20252) · [crypto.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1030) · [Адаптер LMX: crypto.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9cad265ab36544c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20248)

  Завершите вычисление хеша сообщения и сравните его с ожидаемым значением.

  **Результат:** #PSA_SUCCESS Ожидаемый хэш идентичен фактическому хешу сообщения.
  #PSA_ERROR_INVALID_SIGNATURE Хэш сообщения был успешно вычислен, но он отличается от ожидаемого.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20248):**

  ```lm2
  crypto\mbedtls\psa_hash_verify(input_operation input_hash input_hash_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_hash_setup() перед вызовом этой function.
  Эта function вычисляет хеш сообщения, сформированного путем объединения входных данных, переданных предыдущим вызовам psa_hash_update(). Затем он сравнивает вычисленный хэш с ожидаемым хешем, переданным в качестве parameter этой function.

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_hash_abort().

  Примечание. Реализации должны приложить все усилия, чтобы гарантировать, что сравнение фактического хэша и ожидаемого хэша выполняется за постоянное время.

  </details>

  **Реализация C:** [psa_crypto.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2490)

  Источник: [crypto.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1081) · [Адаптер LMX: crypto.lm2:20231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20231) · [crypto.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1117) · [Адаптер LMX: crypto.lm2:20231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9f77cb9a0e6312e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### SHA-2

SHA-256 и SHA-512 имеют отдельные состояния и размеры результата; update принимает очередную часть входа.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | Состояние выбранного SHA-2; clone копирует промежуточное вычисление. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update читает очередные байты; `internal_process` получает полный блок: 64 байта для SHA-256, 128 для SHA-512. |
| `is224`, `is384`, `output`, `out` | `is224` выбирает SHA-224 вместо SHA-256, `is384` — SHA-384 вместо SHA-512. Используйте выходной буфер по контракту функции: SHA-256 API объявляет 32 байта, SHA-512 API — 64. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L4284)

  **Форма вызова [`crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L4284):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha256_cp.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-246)

  Источник: [crypto_hash_sha256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4268) · [hash_sha256_cp.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_95f857204b37b4fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7345)

  **Форма вызова [`crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7345):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_bytes()
  ```

  <a id="worked-capi_b69266aa468fc95e"></a>
  **Пример на LMX · `crypto_hash_sha256_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_hash_sha256_bytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_hash_sha256_bytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [hash_sha256.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fhash_sha256.c&lang=ru#line-4)

  Источник: [crypto_hash_sha256.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b69266aa468fc95e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3119)

  **Форма вызова [`crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3119):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha256_cp.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-233)

  Источник: [crypto_hash_sha256.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3112) · [hash_sha256_cp.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ea5d2941a3f7f43c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8478)

  **Форма вызова [`crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8478):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_init(input_state)
  ```

  **Реализация C:** [hash_sha256_cp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-177)

  Источник: [crypto_hash_sha256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:8473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8473) · [hash_sha256_cp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f366ff213529d8d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7350)

  **Форма вызова [`crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7350):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_statebytes()
  ```

  **Реализация C:** [hash_sha256.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fhash_sha256.c&lang=ru#line-10)

  Источник: [crypto_hash_sha256.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0f0c8c4409573354).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3107)

  **Форма вызова [`crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3107):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha256_cp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-191)

  Источник: [crypto_hash_sha256.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3098) · [hash_sha256_cp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_df6c8df17efedd20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L4305)

  **Форма вызова [`crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L4305):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha512_cp.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-274)

  Источник: [crypto_hash_sha512.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4268) · [hash_sha512_cp.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e9838d728a64b785).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7375)

  **Форма вызова [`crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7375):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_bytes()
  ```

  **Реализация C:** [hash_sha512.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fhash_sha512.c&lang=ru#line-4)

  Источник: [crypto_hash_sha512.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f051f5c2bcd74c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3199)

  **Форма вызова [`crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3199):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha512_cp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-261)

  Источник: [crypto_hash_sha512.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:3192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3192) · [hash_sha512_cp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e1756a23d8a7cec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8508)

  **Форма вызова [`crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8508):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_init(input_state)
  ```

  **Реализация C:** [hash_sha512_cp.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-196)

  Источник: [crypto_hash_sha512.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:8503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8503) · [hash_sha512_cp.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ef79d7b64756e47).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7380)

  **Форма вызова [`crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7380):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_statebytes()
  ```

  **Реализация C:** [hash_sha512.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fhash_sha512.c&lang=ru#line-10)

  Источник: [crypto_hash_sha512.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_470548968e84e85f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3187)

  **Форма вызова [`crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3187):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha512_cp.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-211)

  Источник: [crypto_hash_sha512.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3178) · [hash_sha512_cp.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_92a09b6955b1f336).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19655)

  Эта function обрабатывает один блок данных в рамках текущего вычисления SHA-256 . Эта function предназначена только для внутреннего использования.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19655):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha256_process(input_ctx input_data)
  ```

  **Реализация C:** [sha256.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-632)

  Источник: [sha256.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:19644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19644) · [sha256.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-142) · [Адаптер LMX: crypto.lm2:19644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b109b89716dca82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19790)

  Эта function обрабатывает один блок данных в рамках текущего вычисления SHA-512 . Эта function предназначена только для внутреннего использования.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19790):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha512_process(input_ctx input_data)
  ```

  **Реализация C:** [sha512.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-748)

  Источник: [sha512.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-131) · [Адаптер LMX: crypto.lm2:19779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19779) · [sha512.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-143) · [Адаптер LMX: crypto.lm2:19779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_63412c52608a7fb8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10305)

  Процедура проверки SHA-224 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10305):**

  ```lm2
  crypto\mbedtls\mbedtls_sha224_self_test(input_verbose)
  ```

  **Реализация C:** [sha256.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-975)

  Источник: [sha256.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-175) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144) · [sha256.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-181) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5dd34d33c707ffd6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L11747)

  Эта function вычисляет контрольную сумму SHA-224  или SHA-256  buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Фрагмент исходного примера:**

  ```c
   * Compute message hash
   */
  mbedtls_printf("  . Computing message hash...");
  fflush(stdout);

  if ((ret = mbedtls_sha256(message, sizeof(message), hash, 0)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_sha256 returned %d\n", ret);
      goto exit;
  }

  mbedtls_printf(" ok\n");

  dump_buf("  + Hash: ", hash, sizeof(hash));
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L11747):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256(input_input input_ilen input_output input_is224)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат SHA-256  рассчитывается как выход = input buffer SHA-256().

  вывод = SHA-256( input buffer)

  </details>

  **Реализация C:** [sha256.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-776)

  Источник: [sha256.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-773) · [sha256.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-145) · [Адаптер LMX: crypto.lm2:11732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11732)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0fcc607dc4263d4b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19699)

  Эта function клонирует состояние context SHA-256 .

  **Форма вызова [`mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19699):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_clone(input_dst input_src)
  ```

  **Реализация C:** [sha256.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-242)

  Источник: [sha256.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:19692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19692) · [sha256.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-77) · [Адаптер LMX: crypto.lm2:19692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2274a9642a496a8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19715)

  Эта function завершает операцию SHA-256  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19715):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-256 финальный дайджест

  </details>

  **Реализация C:** [sha256.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-703)

  Источник: [sha256.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-700) · [sha256.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-114) · [Адаптер LMX: crypto.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d4142611c0895ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L23986)

  Эта function очищает context SHA-256 .

  **Форма вызова [`mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L23986):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_free(input_ctx)
  ```

  **Реализация C:** [sha256.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-233)

  Источник: [sha256.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23980) · [sha256.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-69) · [Адаптер LMX: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2fcfc72f538e5198).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L23992)

  Эта function инициализирует context SHA-256 .

  **Форма вызова [`mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L23992):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_init(input_ctx)
  ```

  **Реализация C:** [sha256.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-228)

  Источник: [sha256.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23980) · [sha256.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-60) · [Адаптер LMX: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b9b17265614d21da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312)

  Процедура проверки SHA-256 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_self_test(input_verbose)
  ```

  **Реализация C:** [sha256.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-968)

  Источник: [sha256.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-185) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144) · [sha256.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-191) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_671e6b335ea324ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19687)

  Эта function запускает вычисление контрольной суммы SHA-224  или SHA-256 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19687):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_starts(input_ctx input_is224)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-256  Настройка context

  примечание: is224 должен быть определен в соответствии с включенными символами MBEDTLS_SHA224_C/MBEDTLS_SHA256_C , иначе function вернет #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **Реализация C:** [sha256.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-251)

  Источник: [sha256.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-248) · [sha256.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:19678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9528e6a9b53078c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19673)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-256 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19673):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-256 buffer процесса

  </details>

  **Реализация C:** [sha256.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-648)

  Источник: [sha256.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-645) · [sha256.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:19660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_252c9b4fe3fc997a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10319)

  Процедура проверки SHA-384 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10319):**

  ```lm2
  crypto\mbedtls\mbedtls_sha384_self_test(input_verbose)
  ```

  **Реализация C:** [sha512.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-1105)

  Источник: [sha512.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-183) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144) · [sha512.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-189) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_19264019035f4ed4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L11766)

  Эта function вычисляет контрольную сумму SHA-512  или SHA-384  buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L11766):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512(input_input input_ilen input_output input_is384)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат SHA-512  рассчитывается как выход = input buffer SHA-512().

  0 для SHA-512,  или `1` для SHA-384.

  output = SHA-512( input buffer)

  примечание: is384 должен быть определен соответствующим образом с помощью поддерживаемых символов в файле конфигурации. Если:
  - is384 — это 0, но `MBEDTLS_SHA384_C` не определен, или
  - is384 — это 1, но `MBEDTLS_SHA512_C` не определен, тогда function вернет значение
  #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **Реализация C:** [sha512.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-890)

  Источник: [sha512.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-887) · [sha512.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-146) · [Адаптер LMX: crypto.lm2:11751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e82c281c56f24056).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19834)

  Эта function клонирует состояние context SHA-512 .

  **Форма вызова [`mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19834):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_clone(input_dst input_src)
  ```

  **Реализация C:** [sha512.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-238)

  Источник: [sha512.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:19827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19827) · [sha512.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-78) · [Адаптер LMX: crypto.lm2:19827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19827)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29a57fccb8d68573).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19850)

  Эта function завершает операцию SHA-512  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19850):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-512 финальный дайджест

  </details>

  **Реализация C:** [sha512.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-817)

  Источник: [sha512.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-814) · [sha512.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-115) · [Адаптер LMX: crypto.lm2:19839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e879c12e86f44bf9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L24020)

  Эта function очищает context SHA-512 .

  **Форма вызова [`mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L24020):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_free(input_ctx)
  ```

  **Реализация C:** [sha512.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-229)

  Источник: [sha512.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24014) · [sha512.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_942c99ffd8d82af5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L24026)

  Эта function инициализирует context SHA-512 .

  **Форма вызова [`mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L24026):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_init(input_ctx)
  ```

  **Реализация C:** [sha512.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-224)

  Источник: [sha512.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24014) · [sha512.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-60) · [Адаптер LMX: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ba318841d87ad5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10333)

  Процедура проверки SHA-512 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10333):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_self_test(input_verbose)
  ```

  **Реализация C:** [sha512.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-1098)

  Источник: [sha512.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-193) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144) · [sha512.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00a4474fdd7edfe7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19822)

  Эта function запускает вычисление контрольной суммы SHA-384  или SHA-512 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19822):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_starts(input_ctx input_is384)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-512  Настройка context

  примечание: is384 должен быть определен в соответствии с включенными символами MBEDTLS_SHA384_C/MBEDTLS_SHA512_C , иначе function вернет #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **Реализация C:** [sha512.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-247)

  Источник: [sha512.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-244) · [sha512.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-81) · [Адаптер LMX: crypto.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19813)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7df63bd0dea8397c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19808)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-512 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19808):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-512 buffer процесса

  </details>

  **Реализация C:** [sha512.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-763)

  Источник: [sha512.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-760) · [sha512.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-98) · [Адаптер LMX: crypto.lm2:19795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19795)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_08fcf015cbce99be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### SHA-3 и Keccak

Семейство включает операции над состоянием Keccak и функции получения результата на его основе.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | `state` хранит SHA-3; Mbed TLS `id` выбирает его размер, clone копирует состояние из `src` в `dst`. |
| `input`, `ilen`, `in`, `inlen` | Байты сообщения и их длина. |
| `output`, `olen`, `out` | Выходной буфер принимает hash выбранного размера. Libsodium SHA3-256/512 записывает 32/64 байта; Mbed TLS получает ёмкость `olen`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L4291)

  **Форма вызова [`crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L4291):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-153)

  Источник: [crypto_hash_sha3.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4268) · [hash_sha3.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d57bb3043ad5fbe9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7355)

  **Форма вызова [`crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7355):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_bytes()
  ```

  <a id="worked-capi_1170f6d3d2021fea"></a>
  **Пример на LMX · `crypto_hash_sha3256_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_hash_sha3256_bytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_hash_sha3256_bytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [hash_sha3.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-120)

  Источник: [crypto_hash_sha3.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1170f6d3d2021fea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3146)

  **Форма вызова [`crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3146):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha3.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-147)

  Источник: [crypto_hash_sha3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:3139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3139) · [hash_sha3.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_89104bc4c8b0a7df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8488)

  **Форма вызова [`crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8488):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_init(input_state)
  ```

  **Реализация C:** [hash_sha3.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-132)

  Источник: [crypto_hash_sha3.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:8483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8483) · [hash_sha3.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_086b121892e32ee7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7360)

  **Форма вызова [`crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7360):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_statebytes()
  ```

  **Реализация C:** [hash_sha3.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-126)

  Источник: [crypto_hash_sha3.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a69894b7b3632f56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3134)

  **Форма вызова [`crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3134):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-140)

  Источник: [crypto_hash_sha3.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:3124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3124) · [hash_sha3.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30b164620f72ae91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L4298)

  **Форма вызова [`crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L4298):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-199)

  Источник: [crypto_hash_sha3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4268) · [hash_sha3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0407636f120105f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7365)

  **Форма вызова [`crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7365):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_bytes()
  ```

  **Реализация C:** [hash_sha3.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-166)

  Источник: [crypto_hash_sha3.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_22023f12c73f53f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3173)

  **Форма вызова [`crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3173):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-193)

  Источник: [crypto_hash_sha3.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:3166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3166) · [hash_sha3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5a0870bf61a990a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8498)

  **Форма вызова [`crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8498):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_init(input_state)
  ```

  **Реализация C:** [hash_sha3.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-178)

  Источник: [crypto_hash_sha3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8493) · [hash_sha3.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3305ed985fa3d92e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7370)

  **Форма вызова [`crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7370):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_statebytes()
  ```

  **Реализация C:** [hash_sha3.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-172)

  Источник: [crypto_hash_sha3.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8061f4dab2a138a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3161)

  **Форма вызова [`crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3161):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-186)

  Источник: [crypto_hash_sha3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:3151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3151) · [hash_sha3.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_868943eed543030f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L12185)

  Эта function вычисляет контрольную сумму SHA-3  buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L12185):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3(input_id input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат SHA-3  рассчитывается как выход = SHA-3(id, input buffer, d).

  вывод = SHA-3( input buffer)

  </details>

  **Реализация C:** [sha3.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-379)

  Источник: [sha3.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-376) · [sha3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:12169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c8b59f7c02b51b1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19757)

  Эта function клонирует состояние context SHA-3 .

  **Форма вызова [`mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19757):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_clone(input_dst input_src)
  ```

  **Реализация C:** [sha3.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-261)

  Источник: [sha3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-74) · [Адаптер LMX: crypto.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19750) · [sha3.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_043a04733372503d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19774)

  Эта function завершает операцию SHA-3  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19774):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_finish(input_ctx input_output input_olen)
  ```

  **Реализация C:** [sha3.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-342)

  Источник: [sha3.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-112) · [Адаптер LMX: crypto.lm2:19762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19762) · [sha3.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-127) · [Адаптер LMX: crypto.lm2:19762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19762)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_319fda030e26ba0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L24003)

  Эта function очищает context SHA-3 .

  **Форма вызова [`mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L24003):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_free(input_ctx)
  ```

  **Реализация C:** [sha3.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-252)

  Источник: [sha3.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-65) · [Адаптер LMX: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23997) · [sha3.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23997)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8723cc5d636245dc).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L24009)

  Эта function инициализирует context SHA-3 .

  **Форма вызова [`mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L24009):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_init(input_ctx)
  ```

  **Реализация C:** [sha3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-247)

  Источник: [sha3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23997) · [sha3.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23997)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b1cac73fbd9b2ed5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10326)

  Процедура проверки алгоритмов, реализуемых этим модулем: SHA3-224, SHA3-256, SHA3-384, SHA3-512..

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10326):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_self_test(input_verbose)
  ```

  **Реализация C:** [sha3.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-665)

  Источник: [sha3.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-159) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144) · [sha3.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-165) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46a868fa94a5b351).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19745)

  Эта function запускает вычисление контрольной суммы SHA-3 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19745):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_starts(input_ctx input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-3  Настройка context

  </details>

  **Реализация C:** [sha3.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-270)

  Источник: [sha3.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-267) · [sha3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-83) · [Адаптер LMX: crypto.lm2:19736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0666b050cd298d42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19731)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-3 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19731):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-3 buffer процесса

  </details>

  **Реализация C:** [sha3.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-302)

  Источник: [sha3.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-299) · [sha3.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:19720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19720)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d6cdb7ecbb4cd655).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Короткие хеши с ключом

Эти функции вычисляют короткий результат с заданным ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `inlen` | Входные байты сообщения и их количество. |
| `k` | 16-байтовый ключ SipHash; keygen заполняет его новым значением. |
| `out` | SipHash-2-4 записывает 8 байтов, SipHash-x-2-4 — 16. Запросы байты/keybytes возвращают размеры выбранного семейства. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L4402)

  **Форма вызова [`crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L4402):**

  ```lm2
  crypto\libsodium\crypto_shorthash(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [crypto_shorthash.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-24)

  Источник: [crypto_shorthash.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1382e5ff597851f8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8107)

  **Форма вызова [`crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8107):**

  ```lm2
  crypto\libsodium\crypto_shorthash_bytes()
  ```

  **Реализация C:** [crypto_shorthash.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-6)

  Источник: [crypto_shorthash.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_adbf3548fef99c63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8112)

  **Форма вызова [`crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8112):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keybytes()
  ```

  **Реализация C:** [crypto_shorthash.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-12)

  Источник: [crypto_shorthash.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-22) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_401e4b237c1345b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8938)

  **Форма вызова [`crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8938):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keygen(input_k)
  ```

  **Реализация C:** [crypto_shorthash.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-31)

  Источник: [crypto_shorthash.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:8934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8934)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_94ae35f17f5baa62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6703)

  **Форма вызова [`crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6703):**

  ```lm2
  crypto\libsodium\crypto_shorthash_primitive()
  ```

  **Реализация C:** [crypto_shorthash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-18)

  Источник: [crypto_shorthash.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_183f7e2526bf8917).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L4410)

  **Форма вызова [`crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L4410):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [shorthash_siphash24_ref.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fref%2Fshorthash_siphash24_ref.c&lang=ru#line-6)

  Источник: [crypto_shorthash_siphash24.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4bb7ee347a69aeee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8118)

  -- 64-битовый вывод --

  **Форма вызова [`crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8118):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_bytes()
  ```

  <a id="worked-capi_22acf1124dc20a15"></a>
  **Пример на LMX · `crypto_shorthash_siphash24_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_shorthash_siphash24_bytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_shorthash_siphash24_bytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [shorthash_siphash24.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphash24.c&lang=ru#line-4)

  Источник: [crypto_shorthash_siphash24.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-14) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754) · [crypto_shorthash_siphash24.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_22acf1124dc20a15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8123)

  **Форма вызова [`crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8123):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_keybytes()
  ```

  **Реализация C:** [shorthash_siphash24.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphash24.c&lang=ru#line-9)

  Источник: [crypto_shorthash_siphash24.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-22) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ed5a34d677bc745e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L4418)

  **Форма вызова [`crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L4418):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [shorthash_siphashx24_ref.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fref%2Fshorthash_siphashx24_ref.c&lang=ru#line-6)

  Источник: [crypto_shorthash_siphash24.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b01501328ec63eb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8129)

  -- 128-битовый вывод --

  **Форма вызова [`crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8129):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_bytes()
  ```

  **Реализация C:** [shorthash_siphashx24.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphashx24.c&lang=ru#line-4)

  Источник: [crypto_shorthash_siphash24.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754) · [crypto_shorthash_siphash24.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_61db3ef0fcc848b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8134)

  **Форма вызова [`crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8134):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_keybytes()
  ```

  **Реализация C:** [shorthash_siphashx24.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphashx24.c&lang=ru#line-9)

  Источник: [crypto_shorthash_siphash24.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ab59f782e415a476).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### SHAKE и расширяемый выход

Длина получаемого выхода задаётся потребителем поддерживающей это функции.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `domain` | `state` хранит SHAKE/TurboSHAKE; init_with_domain выбирает байт разделения доменов для этого вычисления. |
| `in`, `inlen` | Update добавляет `inlen` входных байтов до перехода к squeeze. |
| `out`, `outlen` | Squeeze записывает `outlen` байтов; последующие squeeze продолжают тот же выходной поток. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L5805)

  **Форма вызова [`crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L5805):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_shake128.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-24)

  Источник: [crypto_xof_shake128.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_93a836c5988702f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336)

  **Форма вызова [`crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_blockbytes()
  ```

  <a id="worked-capi_e644f993f2530e0d"></a>
  **Пример на LMX · `crypto_xof_shake128_blockbytes`**

  Сравним результат `crypto_xof_shake128_blockbytes` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_xof_shake128_blockbytes()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xof_shake128.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-6)

  Источник: [crypto_xof_shake128.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e644f993f2530e0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8399)

  **Форма вызова [`crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8399):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_domain_standard()
  ```

  **Реализация C:** [xof_shake128.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-18)

  Источник: [crypto_xof_shake128.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_79ea91219824f03f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8547)

  **Форма вызова [`crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8547):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init(input_state)
  ```

  **Реализация C:** [xof_shake128.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-33)

  Источник: [crypto_xof_shake128.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:8542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8542)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fa465ecf37413e94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3572)

  **Форма вызова [`crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3572):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_shake128.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-43)

  Источник: [crypto_xof_shake128.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_57982193ec5716dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3560)

  **Форма вызова [`crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3560):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_shake128.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-63)

  Источник: [crypto_xof_shake128.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-48) · [Адаптер LMX: crypto.lm2:3551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5ff996e491230b8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341)

  **Форма вызова [`crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_statebytes()
  ```

  **Реализация C:** [xof_shake128.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-12)

  Источник: [crypto_xof_shake128.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56c9e7bf4e8f431d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3546)

  **Форма вызова [`crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3546):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_shake128.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-53)

  Источник: [crypto_xof_shake128.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:3537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b66edf1330c0f2f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L5814)

  Одноразовый API

  **Форма вызова [`crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L5814):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_shake256.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-24)

  Источник: [crypto_xof_shake256.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5794) · [crypto_xof_shake256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3783f8d2f82e4bd6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8346)

  **Форма вызова [`crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8346):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_blockbytes()
  ```

  **Реализация C:** [xof_shake256.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-6)

  Источник: [crypto_xof_shake256.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2e97c50700611d79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8404)

  **Форма вызова [`crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8404):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_domain_standard()
  ```

  **Реализация C:** [xof_shake256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-18)

  Источник: [crypto_xof_shake256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a259f870aec4a94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8558)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8558):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init(input_state)
  ```

  **Реализация C:** [xof_shake256.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-33)

  Источник: [crypto_xof_shake256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8552) · [crypto_xof_shake256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8264828249d86d9f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3613)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3613):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_shake256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-43)

  Источник: [crypto_xof_shake256.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:3605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3605) · [crypto_xof_shake256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:3605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5d959876c1caa51).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3600)

  **Форма вызова [`crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3600):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_shake256.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-63)

  Источник: [crypto_xof_shake256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30de41b83d1de438).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351)

  **Форма вызова [`crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_statebytes()
  ```

  **Реализация C:** [xof_shake256.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-12)

  Источник: [crypto_xof_shake256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6ecc471b820c0130).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3586)

  **Форма вызова [`crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3586):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_shake256.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-53)

  Источник: [crypto_xof_shake256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:3577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3577)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_21a66c96a811a4b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L5823)

  Одноразовый API

  **Форма вызова [`crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L5823):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake128.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-24)

  Источник: [crypto_xof_turboshake128.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5794) · [crypto_xof_turboshake128.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e908d5477c3661cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356)

  **Форма вызова [`crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_blockbytes()
  ```

  **Реализация C:** [xof_turboshake128.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-6)

  Источник: [crypto_xof_turboshake128.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f41998f4f8ab1c89).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8409)

  **Форма вызова [`crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8409):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_domain_standard()
  ```

  **Реализация C:** [xof_turboshake128.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-18)

  Источник: [crypto_xof_turboshake128.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4f3184d46e464c7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8569)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8569):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init(input_state)
  ```

  **Реализация C:** [xof_turboshake128.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-33)

  Источник: [crypto_xof_turboshake128.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8563) · [crypto_xof_turboshake128.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8563)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_326fdb0e88f76312).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3654)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3654):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_turboshake128.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-43)

  Источник: [crypto_xof_turboshake128.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3646) · [crypto_xof_turboshake128.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3646)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8d21f64eb02fb234).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3641)

  **Форма вызова [`crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3641):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_turboshake128.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-64)

  Источник: [crypto_xof_turboshake128.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3632)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d273fac014618487).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361)

  **Форма вызова [`crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_statebytes()
  ```

  **Реализация C:** [xof_turboshake128.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-12)

  Источник: [crypto_xof_turboshake128.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a60dc5e9a26c7a50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3627)

  **Форма вызова [`crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3627):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake128.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-54)

  Источник: [crypto_xof_turboshake128.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:3618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3618)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7507491dfbbd387e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L5832)

  Одноразовый API

  **Форма вызова [`crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L5832):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake256.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-24)

  Источник: [crypto_xof_turboshake256.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5794) · [crypto_xof_turboshake256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_38fe4972efe96d07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366)

  **Форма вызова [`crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_blockbytes()
  ```

  **Реализация C:** [xof_turboshake256.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-6)

  Источник: [crypto_xof_turboshake256.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b0ddad6d96311bc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8414)

  **Форма вызова [`crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8414):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_domain_standard()
  ```

  **Реализация C:** [xof_turboshake256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-18)

  Источник: [crypto_xof_turboshake256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bd0eb82f2ac1d396).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8580)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8580):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init(input_state)
  ```

  **Реализация C:** [xof_turboshake256.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-33)

  Источник: [crypto_xof_turboshake256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:8574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8574) · [crypto_xof_turboshake256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:8574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8574)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6fcaf065b23f19f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3695)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3695):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_turboshake256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-43)

  Источник: [crypto_xof_turboshake256.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:3687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3687) · [crypto_xof_turboshake256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:3687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3687)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_51dde345cd220eb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3682)

  **Форма вызова [`crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3682):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_turboshake256.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-64)

  Источник: [crypto_xof_turboshake256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:3673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3673)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_848f1f02a905bfeb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371)

  **Форма вызова [`crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_statebytes()
  ```

  **Реализация C:** [xof_turboshake256.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-12)

  Источник: [crypto_xof_turboshake256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_507d295a6f5a4429).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3668)

  **Форма вызова [`crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3668):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake256.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-54)

  Источник: [crypto_xof_turboshake256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3659)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_91153fc25fc102bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### MD2, MD4 и MD5

Для каждого алгоритма предусмотрены своё состояние, обработка частей и получение результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 16 байтов результата MD5; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17859)

  MD5 Блок данных процесса (только для внутреннего использования)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17859):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_md5_process(input_ctx input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-64)

  Источник: [md5.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-136) · [Адаптер LMX: crypto.lm2:17850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17850) · [md5.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:17850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6079a66a6ea08f46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L11782)

  Выход = MD5 (input buffer)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L11782):**

  ```lm2
  crypto\mbedtls\mbedtls_md5(input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вывод = MD5(input buffer)

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-317)

  Источник: [md5.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-314) · [md5.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-152) · [Адаптер LMX: crypto.lm2:11771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_efb58874df2e76df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17887)

  Клонировать (состояние) context MD5

  **Форма вызова [`mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17887):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_clone(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-41)

  Источник: [md5.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-74) · [Адаптер LMX: crypto.lm2:17880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17880) · [md5.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-85) · [Адаптер LMX: crypto.lm2:17880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_96ea8b7e6cea2255).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17901)

  MD5 окончательный дайджест

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17901):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-255)

  Источник: [md5.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-120) · [Адаптер LMX: crypto.lm2:17892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17892) · [md5.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-133) · [Адаптер LMX: crypto.lm2:17892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b0f459c60e80d0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L23688)

  Очистить context MD5

  **Форма вызова [`mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L23688):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-32)

  Источник: [md5.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:23683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23683) · [md5.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:23683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_872e82c1c56e0736).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L23694)

  Инициализировать context MD5

  **Форма вызова [`mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L23694):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм MD5 был разработан Роном Ривестом в 1991.

  http://www.ietf.org/rfc/rfc1321.txt.

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-27)

  Источник: [md5.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-7) · [md5.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-50) · [Адаптер LMX: crypto.lm2:23683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3f220489cb0b085a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10242)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10242):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_self_test(input_verbose)
  ```

  <a id="worked-capi_dc4c752f7b206c5b"></a>
  **Пример на LMX · `mbedtls_md5_self_test`**

  Проверим `MD5` без промежуточного вывода.

  ```lm2
  int: verbose := 0
  int: status := crypto\mbedtls\mbedtls_md5_self_test(verbose)
  int: passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-385)

  Источник: [md5.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-382) · [md5.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-172) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc4c752f7b206c5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23679)

  MD5 Настройка context

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23679):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_starts(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-50)

  Источник: [md5.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:23672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23672) · [md5.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:23672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23672)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4d735a695f10ed0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17875)

  MD5 buffer процесса

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17875):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-203)

  Источник: [md5.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-102) · [Адаптер LMX: crypto.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17864) · [md5.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f6189ff8a94e6782).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### SHA-1

Однократная и потоковая формы дают результат одного выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 20 байтов результата SHA-1; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L19595)

  SHA-1  Блок данных процесса (только для внутреннего использования).

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L19595):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha1_process(input_ctx input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-65)

  Источник: [sha1.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-153) · [Адаптер LMX: crypto.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19585) · [sha1.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-168) · [Адаптер LMX: crypto.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19585)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7a49e2983da107b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L11808)

  Эта function вычисляет контрольную сумму SHA-1  buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L11808):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1(input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат SHA-1  рассчитывается как выход = input buffer SHA-1().

  вывод = SHA-1( input buffer)

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-354)

  Источник: [sha1.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-351) · [sha1.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-171) · [Адаптер LMX: crypto.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6397ebecfa78b385).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19624)

  Эта function клонирует состояние context SHA-1 .

  **Форма вызова [`mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19624):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_clone(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-41)

  Источник: [sha1.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19617) · [sha1.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a989ca8767eb8772).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19639)

  Эта function завершает операцию SHA-1  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19639):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-1 финальный дайджест

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-291)

  Источник: [sha1.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-288) · [sha1.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-134) · [Адаптер LMX: crypto.lm2:19629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_522831cbcb0b2f6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L23969)

  Эта function очищает context SHA-1 .

  **Форма вызова [`mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L23969):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-32)

  Источник: [sha1.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-69) · [Адаптер LMX: crypto.lm2:23963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23963) · [sha1.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-82) · [Адаптер LMX: crypto.lm2:23963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23963)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8eb3406876532b8b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L23975)

  Эта function инициализирует context SHA-1 .

  **Форма вызова [`mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L23975):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Стандарт SHA-1  был опубликован NIST в 1993.

  http://www.itl.nist.gov/fipspubs/fip180-1.htm.

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-27)

  Источник: [sha1.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-7) · [sha1.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-56) · [Адаптер LMX: crypto.lm2:23963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23963)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_551bf28c8ae056f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298)

  Процедура проверки SHA-1 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_self_test(input_verbose)
  ```

  <a id="worked-capi_bbefdb203fce0d67"></a>
  **Пример на LMX · `mbedtls_sha1_self_test`**

  Проверим `SHA1` без промежуточного вывода.

  ```lm2
  int: verbose := 0
  int: status := crypto\mbedtls\mbedtls_sha1_self_test(verbose)
  int: passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-409)

  Источник: [sha1.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-406) · [sha1.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-200) · [Адаптер LMX: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bbefdb203fce0d67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23959)

  Эта function запускает вычисление контрольной суммы SHA-1 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23959):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_starts(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-1  Настройка context

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-50)

  Источник: [sha1.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-47) · [sha1.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-98) · [Адаптер LMX: crypto.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23952)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_319b4dd7342d3601).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L19612)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-1 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L19612):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-1 buffer процесса

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-238)

  Источник: [sha1.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-235) · [sha1.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-113) · [Адаптер LMX: crypto.lm2:19600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b7eb1f9c9f214f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-1](https://ru.wikipedia.org/wiki/SHA-1) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Перестановка Keccak

Операции инициализируют состояние, применяют перестановку и читают или изменяют его байты.

| Аргументы | Назначение и применение |
| --- | --- |
| `state` | Состояние Keccak-f[1600] содержит 25 слов по 64 бита; permutation обновляет его на месте. |
| `bytes`, `offset`, `length` | Inject XOR-добавляет входные байты в состояние, extract читает байты из него. `offset` и `length` выбирают байтовый участок состояния. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2827)

  **Форма вызова [`crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2827):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_extract_bytes(input_state input_bytes input_offset input_length)
  ```

  **Реализация C:** [keccak1600.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-40)

  Источник: [crypto_core_keccak1600.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:2817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2817)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fd746443603983d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L8458)

  **Форма вызова [`crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L8458):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_init(input_state)
  ```

  **Реализация C:** [keccak1600.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-26)

  Источник: [crypto_core_keccak1600.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_807fd9887812d7b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L8463)

  **Форма вызова [`crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L8463):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_12(input_state)
  ```

  **Реализация C:** [keccak1600.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-54)

  Источник: [crypto_core_keccak1600.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_77de5e3beb292894).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L8468)

  **Форма вызова [`crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L8468):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_24(input_state)
  ```

  **Реализация C:** [keccak1600.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-48)

  Источник: [crypto_core_keccak1600.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d2fba2af27313a62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175)

  **Форма вызова [`crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_statebytes()
  ```

  <a id="worked-capi_6146eb8bcf25c1c2"></a>
  **Пример на LMX · `crypto_core_keccak1600_statebytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_core_keccak1600_statebytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_core_keccak1600_statebytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [keccak1600.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-20)

  Источник: [crypto_core_keccak1600.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6146eb8bcf25c1c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2985)

  **Форма вызова [`crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2985):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_xor_bytes(input_state input_bytes input_offset input_length)
  ```

  **Реализация C:** [keccak1600.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-32)

  Источник: [crypto_core_keccak1600.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f97ea33bfc7bf0d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
