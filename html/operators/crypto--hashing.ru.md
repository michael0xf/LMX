# Криптографические хеши

Криптографические хеши — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `crypto`.

Хеш преобразует сообщение произвольной длины в результат заданного размера. Однократная форма принимает весь вход; потоковая — состояние и последовательные части. Размер результата и наличие ключа зависят от выбранного семейства.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2128) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9883) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25604) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto.crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L26052)

  **Форма вызова [`crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L26052):**

  ```lm2
  crypto.monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-650)

  Источник: [monocypher.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-126) · [LMX adapter: crypto.lm2:26041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26041)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_5e60129d361b6c2e).

  <a id="reading-method-capi_5e60129d361b6c2e"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

  <a id="scenario-monocypher-blake2b-stream"></a>
  **Сверить BLAKE2b по известному вектору и по частям**

  Вычислим 32-байтный BLAKE2b сообщения «abc» одним вызовом и двумя обновлениями: сначала «a», затем «bc».

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherBlake2bStream:
      return: int
      run:
          []uint8_t:
              message := [97 98 99]
              expected := [0xbd 0xdd 0x81 0x3c 0x63 0x42 0x39 0x72 0x31 0x71 0xef 0x3f 0xee 0x98 0x57 0x9b 0x94 0x96 0x4e 0x3b 0xb1 0xcb 0x3e 0x42 0x72 0x62 0xc8 0xc0 0x68 0xd5 0x23 0x19]
          [32]uint8_t: direct streamed
          state :crypto.monocypher\crypto_blake2b_ctx
          crypto.crypto_blake2b(@direct[0] 32 @message[0] 3)
          crypto.crypto_blake2b_init(@state 32)
          crypto.crypto_blake2b_update(@state @message[0] 1)
          crypto.crypto_blake2b_update(@state @message[1] 2)
          crypto.crypto_blake2b_final(@state @streamed[0])
          if: crypto.crypto_verify32(@direct[0] @expected[0]) != 0
              return: 1
          if: crypto.crypto_verify32(@streamed[0] @expected[0]) != 0
              return: 1
          standard.puts("monocypher-blake2b-stream: ok")
          return: 0
  ```

  Оба способа дают один известный хеш, начинающийся с BDDD813C. Размер результата задаётся при инициализации, а final завершает состояние потока.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.lm3&lang=ru&ref=main#line-1)

- [`crypto.crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L25804)

  **Форма вызова [`crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L25804):**

  ```lm2
  crypto.monocypher\crypto_blake2b_final(input_ctx input_hash)
  ```

  **Реализация C:** [monocypher.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-628)

  Источник: [monocypher.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-149) · [LMX adapter: crypto.lm2:25797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25797)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_c2e3c77fe7175bf2).

  <a id="reading-method-capi_c2e3c77fe7175bf2"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L25816)

  **Форма вызова [`crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L25816):**

  ```lm2
  crypto.monocypher\crypto_blake2b_init(input_ctx input_hash_size)
  ```

  **Реализация C:** [monocypher.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-555)

  Источник: [monocypher.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-144) · [LMX adapter: crypto.lm2:25809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25809)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_de7d476f373255e6).

  <a id="reading-method-capi_de7d476f373255e6"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L26095)

  **Форма вызова [`crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L26095):**

  ```lm2
  crypto.monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-640)

  Источник: [monocypher.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-129) · [LMX adapter: crypto.lm2:26080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26080)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8951e2d212bfaa25).

  <a id="reading-method-capi_8951e2d212bfaa25"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L25832)

  **Форма вызова [`crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L25832):**

  ```lm2
  crypto.monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
  ```

  **Реализация C:** [monocypher.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-531)

  Источник: [monocypher.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-145) · [LMX adapter: crypto.lm2:25821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25821)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_e88c50881d8249e9).

  <a id="reading-method-capi_e88c50881d8249e9"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L25792)

  **Форма вызова [`crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L25792):**

  ```lm2
  crypto.monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-560)

  Источник: [monocypher.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-147) · [LMX adapter: crypto.lm2:25782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25782)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4e926c77875958ce).

  <a id="reading-method-capi_4e926c77875958ce"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L5584)

  **Форма вызова [`crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L5584):**

  ```lm2
  crypto.libsodium\crypto_generichash(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  <a id="worked-capi_c8a6c632c84db84a"></a>
  **Пример на LMX · `crypto_generichash`**

  hashKey — отдельные 32 bytes, не authKey. digest вмещает 32 bytes.

  ```lm2
  hashKey :[32]uchar
  i :size_t 0
  while: i < 32
      hashKey[i] := 32 + i
      i += 1
  message :[]uchar [77 111 111 110]
  digest :[32]uchar
  crypto.libsodium\crypto_generichash(@digest[0] 32 @message[0] 4 @hashKey[0] 32)
  ```

  Вызов использует keyed BLAKE2b через generic-hash API. Output length и наличие key входят в договор: это не взаимозаменяемая запись любого SHA или HMAC.

  **Реализация C:** [crypto_generichash.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-54)

  Источник: [crypto_generichash.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-54) · [LMX adapter: crypto.lm2:5569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c8a6c632c84db84a).

  <a id="reading-method-capi_c8a6c632c84db84a"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L5594)

  **Форма вызова [`crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L5594):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  **Реализация C:** [generichash_blake2b.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-12)

  Источник: [crypto_generichash_blake2b.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-73) · [LMX adapter: crypto.lm2:5569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d806aa9ec556a34b).

  <a id="reading-method-capi_d806aa9ec556a34b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6939)

  **Форма вызова [`crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6939):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_bytes()
  ```

  **Реализация C:** [generichash_blake2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-15)

  Источник: [crypto_generichash_blake2b.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_72b3843556087515).

  <a id="reading-method-capi_72b3843556087515"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6944)

  **Форма вызова [`crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6944):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_bytes_max()
  ```

  **Реализация C:** [generichash_blake2.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-10)

  Источник: [crypto_generichash_blake2b.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f9e82d6aa8a7d7f).

  <a id="reading-method-capi_7f9e82d6aa8a7d7f"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6949)

  **Форма вызова [`crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6949):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_bytes_min()
  ```

  **Реализация C:** [generichash_blake2.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-5)

  Источник: [crypto_generichash_blake2b.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-39) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e6b416c7ee16636b).

  <a id="reading-method-capi_e6b416c7ee16636b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L2805)

  **Форма вызова [`crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L2805):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_final(input_state input_out input_outlen)
  ```

  **Реализация C:** [generichash_blake2b.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-104)

  Источник: [crypto_generichash_blake2b.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-110) · [LMX adapter: crypto.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2796)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3f4abf1f7e8a0eb3).

  <a id="reading-method-capi_3f4abf1f7e8a0eb3"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L2777)

  **Форма вызова [`crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L2777):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_init(input_state input_key input_keylen input_outlen)
  ```

  **Реализация C:** [generichash_blake2b.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-46)

  Источник: [crypto_generichash_blake2b.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-90) · [LMX adapter: crypto.lm2:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2767)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48d556df15562733).

  <a id="reading-method-capi_48d556df15562733"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L2762)

  **Форма вызова [`crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L2762):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_init_salt_personal(input_state input_key input_keylen input_outlen input_salt input_personal)
  ```

  **Реализация C:** [generichash_blake2b.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-69)

  Источник: [crypto_generichash_blake2b.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-96) · [LMX adapter: crypto.lm2:2749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_09290d29072afe9d).

  <a id="reading-method-capi_09290d29072afe9d"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6954)

  **Форма вызова [`crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6954):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_keybytes()
  ```

  **Реализация C:** [generichash_blake2.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-30)

  Источник: [crypto_generichash_blake2b.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-59) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_37e756dafb32657b).

  <a id="reading-method-capi_37e756dafb32657b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6959)

  **Форма вызова [`crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6959):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_keybytes_max()
  ```

  **Реализация C:** [generichash_blake2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-25)

  Источник: [crypto_generichash_blake2b.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-55) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9615c21f0ae27bdd).

  <a id="reading-method-capi_9615c21f0ae27bdd"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6964)

  **Форма вызова [`crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6964):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_keybytes_min()
  ```

  **Реализация C:** [generichash_blake2.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-20)

  Источник: [crypto_generichash_blake2b.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-51) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5cf782cf8c7c8182).

  <a id="reading-method-capi_5cf782cf8c7c8182"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8481)

  **Форма вызова [`crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8481):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_keygen(input_k)
  ```

  **Реализация C:** [generichash_blake2.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-52)

  Источник: [crypto_generichash_blake2b.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-115) · [LMX adapter: crypto.lm2:8477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2df59edb54659bf3).

  <a id="reading-method-capi_2df59edb54659bf3"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6969)

  **Форма вызова [`crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6969):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_personalbytes()
  ```

  **Реализация C:** [generichash_blake2.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-40)

  Источник: [crypto_generichash_blake2b.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-67) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bde5f69321a76126).

  <a id="reading-method-capi_bde5f69321a76126"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5564)

  **Форма вызова [`crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5564):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_salt_personal(input_out input_outlen input_in input_inlen input_key input_keylen input_salt input_personal)
  ```

  **Реализация C:** [generichash_blake2b.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-28)

  Источник: [crypto_generichash_blake2b.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-80) · [LMX adapter: crypto.lm2:5546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4063df9357bae65c).

  <a id="reading-method-capi_4063df9357bae65c"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6974)

  **Форма вызова [`crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6974):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_saltbytes()
  ```

  **Реализация C:** [generichash_blake2.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-35)

  Источник: [crypto_generichash_blake2b.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-63) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cdcf74da9d8e831e).

  <a id="reading-method-capi_cdcf74da9d8e831e"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6979)

  **Форма вызова [`crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6979):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_statebytes()
  ```

  **Реализация C:** [generichash_blake2.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=ru#line-45)

  Источник: [crypto_generichash_blake2b.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-70) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e71cf5c8a43e194).

  <a id="reading-method-capi_6e71cf5c8a43e194"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L2791)

  **Форма вызова [`crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L2791):**

  ```lm2
  crypto.libsodium\crypto_generichash_blake2b_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [generichash_blake2b.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=ru#line-95)

  Источник: [crypto_generichash_blake2b.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=ru#line-104) · [LMX adapter: crypto.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2782)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_54f52e316d308e19).

  <a id="reading-method-capi_54f52e316d308e19"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6984)

  **Форма вызова [`crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6984):**

  ```lm2
  crypto.libsodium\crypto_generichash_bytes()
  ```

  <a id="worked-capi_28e5aa1bee01d7ed"></a>
  **Пример на LMX · `crypto_generichash_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_generichash_bytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_generichash_bytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_generichash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-18)

  Источник: [crypto_generichash.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-26) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_28e5aa1bee01d7ed).

  <a id="reading-method-capi_28e5aa1bee01d7ed"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6989)

  **Форма вызова [`crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6989):**

  ```lm2
  crypto.libsodium\crypto_generichash_bytes_max()
  ```

  **Реализация C:** [crypto_generichash.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-12)

  Источник: [crypto_generichash.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a17499bfce61233).

  <a id="reading-method-capi_2a17499bfce61233"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6994)

  **Форма вызова [`crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6994):**

  ```lm2
  crypto.libsodium\crypto_generichash_bytes_min()
  ```

  **Реализация C:** [crypto_generichash.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-6)

  Источник: [crypto_generichash.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63f80d14249275be).

  <a id="reading-method-capi_63f80d14249275be"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L2848)

  **Форма вызова [`crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L2848):**

  ```lm2
  crypto.libsodium\crypto_generichash_final(input_state input_out input_outlen)
  ```

  **Реализация C:** [crypto_generichash.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-80)

  Источник: [crypto_generichash.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55211ebc650d742e).

  <a id="reading-method-capi_55211ebc650d742e"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L2820)

  **Форма вызова [`crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L2820):**

  ```lm2
  crypto.libsodium\crypto_generichash_init(input_state input_key input_keylen input_outlen)
  ```

  **Реализация C:** [crypto_generichash.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-62)

  Источник: [crypto_generichash.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-60) · [LMX adapter: crypto.lm2:2810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2810)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ae3b449211c373f6).

  <a id="reading-method-capi_ae3b449211c373f6"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6999)

  **Форма вызова [`crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6999):**

  ```lm2
  crypto.libsodium\crypto_generichash_keybytes()
  ```

  **Реализация C:** [crypto_generichash.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-36)

  Источник: [crypto_generichash.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a6440a958585e948).

  <a id="reading-method-capi_a6440a958585e948"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7004)

  **Форма вызова [`crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7004):**

  ```lm2
  crypto.libsodium\crypto_generichash_keybytes_max()
  ```

  **Реализация C:** [crypto_generichash.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-30)

  Источник: [crypto_generichash.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_98b5e18c9b1476f2).

  <a id="reading-method-capi_98b5e18c9b1476f2"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7009)

  **Форма вызова [`crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7009):**

  ```lm2
  crypto.libsodium\crypto_generichash_keybytes_min()
  ```

  **Реализация C:** [crypto_generichash.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-24)

  Источник: [crypto_generichash.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5aa1648340c067c).

  <a id="reading-method-capi_a5aa1648340c067c"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8472)

  **Форма вызова [`crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8472):**

  ```lm2
  crypto.libsodium\crypto_generichash_keygen(input_k)
  ```

  **Реализация C:** [crypto_generichash.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-88)

  Источник: [crypto_generichash.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-77) · [LMX adapter: crypto.lm2:8468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de3b10edf5ccb5fc).

  <a id="reading-method-capi_de3b10edf5ccb5fc"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6317)

  **Форма вызова [`crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6317):**

  ```lm2
  crypto.libsodium\crypto_generichash_primitive()
  ```

  **Реализация C:** [crypto_generichash.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-42)

  Источник: [crypto_generichash.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3b43a6c244ba6260).

  <a id="reading-method-capi_3b43a6c244ba6260"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7014)

  **Форма вызова [`crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7014):**

  ```lm2
  crypto.libsodium\crypto_generichash_statebytes()
  ```

  **Реализация C:** [crypto_generichash.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-48)

  Источник: [crypto_generichash.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-51) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f36cc9305a2e29d3).

  <a id="reading-method-capi_f36cc9305a2e29d3"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L2834)

  **Форма вызова [`crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L2834):**

  ```lm2
  crypto.libsodium\crypto_generichash_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [crypto_generichash.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=ru#line-71)

  Источник: [crypto_generichash.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=ru#line-66) · [LMX adapter: crypto.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a56ccc7ef5044c09).

  <a id="reading-method-capi_a56ccc7ef5044c09"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

### Контексты хеширования и проверки хеша

Общие операции выбирают алгоритм, накапливают входные данные и получают или сравнивают итог.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Состояние `hash` сохраняет вычисление между update и finish; clone получает отдельные источник и назначение. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | Идентификатор или descriptor выбирает `hash`; Mbed TLS setup использует `hmac` для подготовки `hmac`-возможности контекста. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Вход — байты с длиной либо файл `path`. `internal_process` RIPEMD-160 получает один полный блок. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish записывает `hash` в буфер заданной ёмкости; compare/verify читает ожидаемый `hash`. `hash_length` сообщает длину или задаёт её в форме verify. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto.crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4014)

  **Форма вызова [`crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4014):**

  ```lm2
  crypto.libsodium\crypto_hash(input_out input_in input_inlen)
  ```

  **Реализация C:** [crypto_hash.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-11)

  Источник: [crypto_hash.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:4005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4005) · [crypto_hash.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5d8e52e8566b5e2b).

  <a id="reading-method-capi_5d8e52e8566b5e2b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7019)

  **Форма вызова [`crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7019):**

  ```lm2
  crypto.libsodium\crypto_hash_bytes()
  ```

  **Реализация C:** [crypto_hash.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-5)

  Источник: [crypto_hash.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00579edfd8132c1d).

  <a id="reading-method-capi_00579edfd8132c1d"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6322)

  **Форма вызова [`crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6322):**

  ```lm2
  crypto.libsodium\crypto_hash_primitive()
  ```

  **Реализация C:** [crypto_hash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=ru#line-18)

  Источник: [crypto_hash.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d349983683efb6ca).

  <a id="reading-method-capi_d349983683efb6ca"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L17914)

  RIPEMD-160  Блок данных процесса (только для внутреннего использования)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L17914):**

  ```lm2
  crypto.mbedtls\mbedtls_internal_ripemd160_process(input_ctx input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обработать один блок

  </details>

  **Реализация C:** [ripemd160.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-69)

  Источник: [ripemd160.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-66) · [ripemd160.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-97) · [LMX adapter: crypto.lm2:17905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_505a6f56bf5019c7).

  <a id="reading-method-capi_505a6f56bf5019c7"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L12717)

  Эта function вычисляет дайджест сообщения buffer в соответствии с настраиваемым алгоритмом дайджеста сообщения за один вызов.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L12717):**

  ```lm2
  crypto.mbedtls\mbedtls_md(input_md_info input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат рассчитывается как Выход = message_digest (input buffer).

  </details>

  **Реализация C:** [md.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-685)

  Источник: [md.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-318) · [LMX adapter: crypto.lm2:12703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12703) · [md.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-337) · [LMX adapter: crypto.lm2:12703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c3918559f4ddfa8f).

  <a id="reading-method-capi_c3918559f4ddfa8f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L16850)

  Эта function клонирует состояние context дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_MD_FEATURE_UNAVAILABLE, если оба context не используют один и тот же механизм. Этого можно избежать, переместив вызов psa_crypto_init() перед первым вызовом mbedtls_md_setup().

  **Форма вызова [`mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L16850):**

  ```lm2
  crypto.mbedtls\mbedtls_md_clone(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Перед вызовом этой function необходимо вызвать mbedtls_md_setup() для `dst`.

  Примечание. Два context должны иметь один и тот же type, например, оба — SHA-256.

  . Предупреждение: эта function клонирует состояние дайджеста сообщения, а не состояние HMAC.

  </details>

  **Реализация C:** [md.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-334)

  Источник: [md.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-199) · [LMX adapter: crypto.lm2:16839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16839) · [md.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-223) · [LMX adapter: crypto.lm2:16839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e900febdba2aac9).

  <a id="reading-method-capi_7e900febdba2aac9"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L12590)

  Эта function вычисляет результат контрольной суммы дайджеста сообщения для содержимого предоставленного файла.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_FILE_IO_ERROR при ошибке ввода-вывода при доступе к файлу, указанному `path.`.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если `md_info` был NULL.

  **Форма вызова [`mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L12590):**

  ```lm2
  crypto.mbedtls\mbedtls_md_file(input_md_info input_path input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат рассчитывается как Выход = message_digest(содержимое файла).

  </details>

  **Реализация C:** [md.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-919)

  Источник: [md.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-389) · [LMX adapter: crypto.lm2:12578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12578) · [md.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-407) · [LMX adapter: crypto.lm2:12578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_019bd87bfba84611).

  <a id="reading-method-capi_019bd87bfba84611"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16882)

  Эта function завершает операцию дайджеста и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16882):**

  ```lm2
  crypto.mbedtls\mbedtls_md_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function после вызова mbedtls_md_starts(), за которым последует любое количество вызовов mbedtls_md_update().
  После этого вы можете либо очистить context с помощью mbedtls_md_free(), либо вызвать mbedtls_md_starts(), чтобы повторно использовать context для другой операции дайджеста с тем же алгоритмом.

  </details>

  **Реализация C:** [md.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-627)

  Источник: [md.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-297) · [LMX adapter: crypto.lm2:16873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16873) · [md.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-316) · [LMX adapter: crypto.lm2:16873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2421f501f242ae0e).

  <a id="reading-method-capi_2421f501f242ae0e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L22249)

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

  **Форма вызова [`mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L22249):**

  ```lm2
  crypto.mbedtls\mbedtls_md_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы вызвали mbedtls_md_setup() для `ctx`, вы должны вызвать mbedtls_md_free(), когда вы больше не используете context.
  Вызов этой function, если вы ранее вызывали mbedtls_md_init() и ничего больше, не является обязательным.
  Вы не должны вызывать эту function, если вы не вызывали mbedtls_md_init().

  </details>

  **Реализация C:** [md.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-261)

  Источник: [md.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-161) · [LMX adapter: crypto.lm2:22242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22242) · [md.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-174) · [LMX adapter: crypto.lm2:22242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_934cceda0091a734).

  <a id="reading-method-capi_934cceda0091a734"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L21333)

  Эта function возвращает имя дайджеста сообщения для заданной информационной structure дайджеста сообщения.

  **Результат:** Имя дайджеста сообщения.

  **Форма вызова [`mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L21333):**

  ```lm2
  crypto.mbedtls\mbedtls_md_get_name(input_md_info)
  ```

  **Реализация C:** [md.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-893)

  Источник: [md.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-364) · [LMX adapter: crypto.lm2:21326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21326) · [md.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-373) · [LMX adapter: crypto.lm2:21326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21326)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b0e70bda7841c6c).

  <a id="reading-method-capi_3b0e70bda7841c6c"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L21355)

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

  **Форма вызова [`mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L21355):**

  ```lm2
  crypto.mbedtls\mbedtls_md_get_size(input_md_info)
  ```

  **Реализация C:** [md.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-746)

  Источник: [md.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-226) · [LMX adapter: crypto.lm2:21348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21348) · [md.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-235) · [LMX adapter: crypto.lm2:21348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4febc6afb8366bc4).

  <a id="reading-method-capi_4febc6afb8366bc4"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10338)

  Эта function дает размер дайджеста сообщения, связанный с type дайджеста сообщения.

  **Результат:** Размер вывода дайджеста сообщения в byte или 0, если type дайджеста сообщения неизвестен.

  **Форма вызова [`mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10338):**

  ```lm2
  crypto.mbedtls\mbedtls_md_get_size_from_type(input_md_type)
  ```

  <a id="worked-capi_3526697e9aa236d2"></a>
  **Пример на LMX · `mbedtls_md_get_size_from_type`**

  Сверим ответ `mbedtls_md_get_size_from_type` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uchar crypto.mbedtls\mbedtls_md_get_size_from_type(md_type)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [md.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-246) · [LMX adapter: crypto.lm2:10331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10331)

  Источник: [md.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-237) · [LMX adapter: crypto.lm2:10331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10331) · [md.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-246) · [LMX adapter: crypto.lm2:10331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3526697e9aa236d2).

  <a id="reading-method-capi_3526697e9aa236d2"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L21344)

  Эта function извлекает type дайджеста сообщения из информационной structure дайджеста сообщения.

  **Результат:** type дайджеста сообщения.

  **Форма вызова [`mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L21344):**

  ```lm2
  crypto.mbedtls\mbedtls_md_get_type(input_md_info)
  ```

  **Реализация C:** [md.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-755)

  Источник: [md.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-251) · [LMX adapter: crypto.lm2:21337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21337) · [md.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-260) · [LMX adapter: crypto.lm2:21337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f53116bade0c7f97).

  <a id="reading-method-capi_f53116bade0c7f97"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L21321)

  Эта function возвращает информацию о дайджесте сообщения из заданного context.

  **Результат:** Информация дайджеста сообщения, связанная с `ctx.`
  `NULL` , если `ctx`: `NULL.`.

  **Форма вызова [`mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L21321):**

  ```lm2
  crypto.mbedtls\mbedtls_md_info_from_ctx(input_ctx)
  ```

  **Реализация C:** [md.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-908)

  Источник: [md.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-375) · [LMX adapter: crypto.lm2:21313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21313) · [md.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-385) · [LMX adapter: crypto.lm2:21313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d8d94da08f2801f0).

  <a id="reading-method-capi_d8d94da08f2801f0"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9940)

  Эта function возвращает информацию о дайджесте сообщения, связанную с данным именем дайджеста.

  **Результат:** Информация о дайджесте сообщения, связанная с `md_name.`
  NULL , если соответствующая информация о дайджесте сообщения не найдена.

  **Форма вызова [`mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9940):**

  ```lm2
  crypto.mbedtls\mbedtls_md_info_from_string(input_md_name)
  ```

  **Реализация C:** [md.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-878)

  Источник: [md.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-353) · [LMX adapter: crypto.lm2:9932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9932) · [md.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-362) · [LMX adapter: crypto.lm2:9932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7c435961b900b46).

  <a id="reading-method-capi_c7c435961b900b46"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10327)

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

  **Форма вызова [`mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10327):**

  ```lm2
  crypto.mbedtls\mbedtls_md_info_from_type(input_md_type)
  ```

  **Реализация C:** [md.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-139)

  Источник: [md.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-140) · [LMX adapter: crypto.lm2:10319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10319) · [md.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-149) · [LMX adapter: crypto.lm2:10319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0075fb115fb5cc43).

  <a id="reading-method-capi_0075fb115fb5cc43"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L22256)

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

  **Форма вызова [`mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L22256):**

  ```lm2
  crypto.mbedtls\mbedtls_md_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function всегда следует вызывать первой. Он подготавливает context для mbedtls_md_setup() для binding его к алгоритму дайджеста сообщений.

  </details>

  **Реализация C:** [md.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-255)

  Источник: [md.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-151) · [LMX adapter: crypto.lm2:22242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22242) · [md.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-159) · [LMX adapter: crypto.lm2:22242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_636b128c08ddfed9).

  <a id="reading-method-capi_636b128c08ddfed9"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L20749)

  Эта function возвращает список дайджестов, поддерживаемых общим модулем дайджеста.

  **Результат:** Статически выделенный array дайджестов. Каждый элемент в возвращаемом списке представляет собой integer, принадлежащее перечислению дайджеста сообщения #mbedtls_md_type_t.
  Последняя запись — 0.

  **Форма вызова [`mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L20749):**

  ```lm2
  crypto.mbedtls\mbedtls_md_list()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Список начинается с самых сильных доступных хэшей.

  </details>

  **Реализация C:** [md.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-830)

  Источник: [md.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-340) · [LMX adapter: crypto.lm2:20734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20734) · [md.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-351) · [LMX adapter: crypto.lm2:20734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d052f623c320b3f).

  <a id="reading-method-capi_7d052f623c320b3f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10315)

  Эта function возвращает идентификатор алгоритма PSA, связанный с данным type дайджеста.

  **Результат:** Идентификатор алгоритма PSA, связанный с `md_type`, независимо от того, поддерживается он или нет.

  **Форма вызова [`mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10315):**

  ```lm2
  crypto.mbedtls\mbedtls_md_psa_alg_from_type(input_md_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: если `md_type` равен `MBEDTLS_MD_NONE`, эта function вернет не `PSA_ALG_NONE`, а неверный алгоритм.

  предупреждение: эта function не проверяет, поддерживается ли алгоритм, она всегда возвращает соответствующий идентификатор.

  </details>

  **Реализация в заголовке:** [psa_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-121) · [LMX adapter: crypto.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10308)

  Источник: [psa_util.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-106) · [LMX adapter: crypto.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10308) · [psa_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-121) · [LMX adapter: crypto.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5439f7bf1522f2cd).

  <a id="reading-method-capi_5439f7bf1522f2cd"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16868)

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

  **Форма вызова [`mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16868):**

  ```lm2
  crypto.mbedtls\mbedtls_md_setup(input_ctx input_md_info input_hmac)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать после mbedtls_md_init() или mbedtls_md_free(). Делает необходимым вызвать mbedtls_md_free() позже.

  </details>

  **Реализация C:** [md.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-418)

  Источник: [md.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-177) · [LMX adapter: crypto.lm2:16855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16855) · [md.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-197) · [LMX adapter: crypto.lm2:16855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16855)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6a5ed46942b97c49).

  <a id="reading-method-capi_6a5ed46942b97c49"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22238)

  Эта function запускает вычисление дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22238):**

  ```lm2
  crypto.mbedtls\mbedtls_md_starts(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы должны вызвать эту function после настройки context с помощью mbedtls_md_setup() и перед передачей данных с помощью mbedtls_md_update().

  </details>

  **Реализация C:** [md.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-510)

  Источник: [md.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-262) · [LMX adapter: crypto.lm2:22224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22224) · [md.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-276) · [LMX adapter: crypto.lm2:22224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00245f351c88900d).

  <a id="reading-method-capi_00245f351c88900d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L20996)

  Эта function возвращает заданный type дайджеста, связанный с идентификатором алгоритма PSA.

  **Результат:** type MD, связанный с `psa_alg`, независимо от того, поддерживается он или нет.

  **Форма вызова [`mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L20996):**

  ```lm2
  crypto.mbedtls\mbedtls_md_type_from_psa_alg(input_psa_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function не проверяет, поддерживается ли алгоритм, она всегда возвращает соответствующий идентификатор.

  </details>

  **Реализация в заголовке:** [psa_util.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-138) · [LMX adapter: crypto.lm2:20989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20989)

  Источник: [psa_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-126) · [LMX adapter: crypto.lm2:20989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20989) · [psa_util.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-138) · [LMX adapter: crypto.lm2:20989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f76792e9abcce007).

  <a id="reading-method-capi_f76792e9abcce007"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L16793)

  Эта function передает input buffer в текущие вычисления дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L16793):**

  ```lm2
  crypto.mbedtls\mbedtls_md_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы должны вызвать mbedtls_md_starts() перед вызовом этой function. Вы можете вызывать эту function несколько раз.
  После этого вызовите mbedtls_md_finish().

  </details>

  **Реализация C:** [md.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=ru#line-571)

  Источник: [md.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-278) · [LMX adapter: crypto.lm2:16773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16773) · [md.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=ru#line-295) · [LMX adapter: crypto.lm2:16773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f1433d950cf3449).

  <a id="reading-method-capi_9f1433d950cf3449"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L10692)

  Выход = RIPEMD-160( input buffer)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L10692):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160(input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вывод = RIPEMD-160( input buffer)

  </details>

  **Реализация C:** [ripemd160.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-373)

  Источник: [ripemd160.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-370) · [ripemd160.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-108) · [LMX adapter: crypto.lm2:10681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10681)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d092b325eaa8d1b).

  <a id="reading-method-capi_7d092b325eaa8d1b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17942)

  Клонировать (состояние) context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17942):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160_clone(input_dst input_src)
  ```

  **Реализация C:** [ripemd160.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-42)

  Источник: [ripemd160.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-55) · [LMX adapter: crypto.lm2:17935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17935) · [ripemd160.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-61) · [LMX adapter: crypto.lm2:17935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17935)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9a20283a3565c8d).

  <a id="reading-method-capi_f9a20283a3565c8d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17956)

  RIPEMD-160 финальный дайджест

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17956):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160_finish(input_ctx input_output)
  ```

  **Реализация C:** [ripemd160.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-327)

  Источник: [ripemd160.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-86) · [LMX adapter: crypto.lm2:17947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17947) · [ripemd160.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-94) · [LMX adapter: crypto.lm2:17947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17947)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee0abe73fa8af672).

  <a id="reading-method-capi_ee0abe73fa8af672"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L22437)

  Очистить context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L22437):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160_free(input_ctx)
  ```

  **Реализация C:** [ripemd160.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-33)

  Источник: [ripemd160.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:22432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22432) · [ripemd160.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-53) · [LMX adapter: crypto.lm2:22432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22432)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_87b47935e48c4321).

  <a id="reading-method-capi_87b47935e48c4321"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L22443)

  Инициализировать context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L22443):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RIPEMD-160 algorithm был разработан RIPE в 1996
  http://homes.esat.kuleuven.be/~bosselae/mbedtls_ripemd160.html
  http://ehash.iaik.tugraz.at/wiki/RIPEMD-160.

  </details>

  **Реализация C:** [ripemd160.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-28)

  Источник: [ripemd160.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-8) · [ripemd160.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:22432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22432)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d2f953e9a54d93e1).

  <a id="reading-method-capi_d2f953e9a54d93e1"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10182)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10182):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160_self_test(input_verbose)
  ```

  **Реализация C:** [ripemd160.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-446)

  Источник: [ripemd160.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-443) · [ripemd160.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-123) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_58d28472cbd6864e).

  <a id="reading-method-capi_58d28472cbd6864e"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22428)

  RIPEMD-160  Настройка context

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22428):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160_starts(input_ctx)
  ```

  **Реализация C:** [ripemd160.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-51)

  Источник: [ripemd160.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-64) · [LMX adapter: crypto.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22421) · [ripemd160.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-71) · [LMX adapter: crypto.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1c1ba001f42cc30f).

  <a id="reading-method-capi_1c1ba001f42cc30f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L17930)

  RIPEMD-160 buffer процесса

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L17930):**

  ```lm2
  crypto.mbedtls\mbedtls_ripemd160_update(input_ctx input_input input_ilen)
  ```

  **Реализация C:** [ripemd160.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=ru#line-266)

  Источник: [ripemd160.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-73) · [LMX adapter: crypto.lm2:17919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17919) · [ripemd160.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=ru#line-82) · [LMX adapter: crypto.lm2:17919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0149aca2a0c79e4d).

  <a id="reading-method-capi_0149aca2a0c79e4d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L20985)

  Проверьте, способен ли PSA обрабатывать указанный алгоритм хеширования.

  **Результат:** 1, если PSA может обрабатывать `hash_alg`, 0 , в противном случае.

  **Форма вызова [`psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L20985):**

  ```lm2
  crypto.mbedtls\psa_can_do_hash(input_hash_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это означает, что ядро PSA было построено с использованием соответствующего набора PSA_WANT_ALG_xxx и что psa_crypto_init уже был вызван.

  примечание: При использовании встроенной версии ядра PSA (т.е.
  #MBEDTLS_PSA_CRYPTO_C установлен), на данный момент эта function проверяет только состояние подсистемы драйвера, а не алгоритма.
  Это может быть улучшено в будущем.

  </details>

  **Реализация C:** [psa_crypto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-287)

  Источник: [crypto_extra.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-766) · [LMX adapter: crypto.lm2:20978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20978) · [crypto_extra.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-780) · [LMX adapter: crypto.lm2:20978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc6d82ccbdc14de7).

  <a id="reading-method-capi_dc6d82ccbdc14de7"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22595)

  Прервать хеш-операцию.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22595):**

  ```lm2
  crypto.mbedtls\psa_hash_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_hash_setup().

  Вы можете вызвать эту function в любое время после инициализации object операции одним из method, описанных в #psa_hash_operation_t.

  В частности, вызов psa_hash_abort() после завершения операции вызовом psa_hash_abort(), psa_hash_finish()  или psa_hash_verify() безопасен и не имеет никакого эффекта.

  </details>

  **Реализация C:** [psa_crypto.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2377)

  Источник: [crypto.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1121) · [LMX adapter: crypto.lm2:22585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22585) · [crypto.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1146) · [LMX adapter: crypto.lm2:22585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22585)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9702a6908145c2a5).

  <a id="reading-method-capi_9702a6908145c2a5"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L13220)

  Клонировать хеш-операцию.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE Состояние `source_operation` недопустимо (оно должно быть активно), либо состояние `target_operation` недопустимо (оно должно быть неактивно), либо библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L13220):**

  ```lm2
  crypto.mbedtls\psa_hash_clone(input_source_operation input_target_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function копирует состояние текущей операции хеширования в новый object операции. Другими словами, эта function эквивалентна вызову psa_hash_setup() для `target_operation` с тем же алгоритмом, для которого был настроен `source_operation`, а затем psa_hash_update() для `target_operation` с теми же входными данными, которые были переданы в `source_operation.`. После возврата этой function два object становятся независимыми, т.е. последующие вызовы участие одного из object не влияет на другой object.

  </details>

  **Реализация C:** [psa_crypto.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2597)

  Источник: [crypto.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1148) · [LMX adapter: crypto.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13205) · [crypto.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1175) · [LMX adapter: crypto.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13205)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8e3aed226ba5b25).

  <a id="reading-method-capi_a8e3aed226ba5b25"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L11706)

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

  **Форма вызова [`psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L11706):**

  ```lm2
  crypto.mbedtls\psa_hash_compare(input_alg input_input input_input_length input_hash input_hash_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg не поддерживается или не является алгоритмом хеширования.
  input_length или `hash_length` не соответствуют размеру хеша для `alg`.

  </details>

  **Реализация C:** [psa_crypto.c:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2554)

  Источник: [crypto.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-882) · [LMX adapter: crypto.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11684) · [crypto.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-910) · [LMX adapter: crypto.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee3e5344a7eb90cc).

  <a id="reading-method-capi_ee3e5344a7eb90cc"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L11734)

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

  **Форма вызова [`psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L11734):**

  ```lm2
  crypto.mbedtls\psa_hash_compute(input_alg input_input input_input_length input_hash input_hash_size input_hash_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alg не поддерживается или не является алгоритмом хеширования.
  hash_size слишком мал.

  Примечание. Чтобы проверить хэш сообщения на соответствие ожидаемому значению, вместо этого используйте psa_hash_compare().

  </details>

  **Реализация C:** [psa_crypto.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2527)

  Источник: [crypto.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-844) · [LMX adapter: crypto.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11711) · [crypto.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-875) · [LMX adapter: crypto.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11711)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c525885a58630df9).

  <a id="reading-method-capi_c525885a58630df9"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19160)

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

  **Форма вызова [`psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19160):**

  ```lm2
  crypto.mbedtls\psa_hash_finish(input_operation input_hash input_hash_size input_hash_length)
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

  Источник: [crypto.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1034) · [LMX adapter: crypto.lm2:19140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19140) · [crypto.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1076) · [LMX adapter: crypto.lm2:19140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8f2d29dde693ab5).

  <a id="reading-method-capi_b8f2d29dde693ab5"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20804)

  Возвращает начальное значение для object хэш-операции.

  **Форма вызова [`psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20804):**

  ```lm2
  crypto.mbedtls\psa_hash_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-89) · [LMX adapter: crypto.lm2:20798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20798)

  Источник: [crypto.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-952) · [LMX adapter: crypto.lm2:20798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20798) · [crypto.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-954) · [LMX adapter: crypto.lm2:20798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20798)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3256e59710e9a325).

  <a id="reading-method-capi_3256e59710e9a325"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19135)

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

  **Форма вызова [`psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19135):**

  ```lm2
  crypto.mbedtls\psa_hash_setup(input_operation input_alg)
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

  Источник: [crypto.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-956) · [LMX adapter: crypto.lm2:19119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19119) · [crypto.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1004) · [LMX adapter: crypto.lm2:19119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7b09c6411c0f6635).

  <a id="reading-method-capi_7b09c6411c0f6635"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L19114)

  Добавьте фрагмент сообщения в составную операцию хеширования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L19114):**

  ```lm2
  crypto.mbedtls\psa_hash_update(input_operation input_input input_input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_hash_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_hash_abort().

  </details>

  **Реализация C:** [psa_crypto.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2423)

  Источник: [crypto.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1007) · [LMX adapter: crypto.lm2:19099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19099) · [crypto.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1030) · [LMX adapter: crypto.lm2:19099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19099)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9cad265ab36544c).

  <a id="reading-method-capi_e9cad265ab36544c"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19095)

  Завершите вычисление хеша сообщения и сравните его с ожидаемым значением.

  **Результат:** #PSA_SUCCESS Ожидаемый хэш идентичен фактическому хешу сообщения.
  #PSA_ERROR_INVALID_SIGNATURE Хэш сообщения был успешно вычислен, но он отличается от ожидаемого.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19095):**

  ```lm2
  crypto.mbedtls\psa_hash_verify(input_operation input_hash input_hash_length)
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

  Источник: [crypto.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1081) · [LMX adapter: crypto.lm2:19078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19078) · [crypto.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1117) · [LMX adapter: crypto.lm2:19078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9f77cb9a0e6312e).

  <a id="reading-method-capi_e9f77cb9a0e6312e"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

### SHA-2

SHA-256 и SHA-512 имеют отдельные состояния и размеры результата; update принимает очередную часть входа.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | Состояние выбранного SHA-2; clone копирует промежуточное вычисление. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update читает очередные байты; `internal_process` получает полный блок: 64 байта для SHA-256, 128 для SHA-512. |
| `is224`, `is384`, `output`, `out` | `is224` выбирает SHA-224 вместо SHA-256, `is384` — SHA-384 вместо SHA-512. Используйте выходной буфер по контракту функции: SHA-256 API объявляет 32 байта, SHA-512 API — 64. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto.crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L4021)

  **Форма вызова [`crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L4021):**

  ```lm2
  crypto.libsodium\crypto_hash_sha256(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha256_cp.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-246)

  Источник: [crypto_hash_sha256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:4005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4005) · [hash_sha256_cp.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_95f857204b37b4fc).

  <a id="reading-method-capi_95f857204b37b4fc"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7024)

  **Форма вызова [`crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7024):**

  ```lm2
  crypto.libsodium\crypto_hash_sha256_bytes()
  ```

  <a id="worked-capi_b69266aa468fc95e"></a>
  **Пример на LMX · `crypto_hash_sha256_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_hash_sha256_bytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_hash_sha256_bytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [hash_sha256.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fhash_sha256.c&lang=ru#line-4)

  Источник: [crypto_hash_sha256.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-35) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b69266aa468fc95e).

  <a id="reading-method-capi_b69266aa468fc95e"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2874)

  **Форма вызова [`crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2874):**

  ```lm2
  crypto.libsodium\crypto_hash_sha256_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha256_cp.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-233)

  Источник: [crypto_hash_sha256.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-52) · [LMX adapter: crypto.lm2:2867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2867) · [hash_sha256_cp.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ea5d2941a3f7f43c).

  <a id="reading-method-capi_ea5d2941a3f7f43c"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8157)

  **Форма вызова [`crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8157):**

  ```lm2
  crypto.libsodium\crypto_hash_sha256_init(input_state)
  ```

  **Реализация C:** [hash_sha256_cp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-177)

  Источник: [crypto_hash_sha256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:8152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8152) · [hash_sha256_cp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f366ff213529d8d2).

  <a id="reading-method-capi_f366ff213529d8d2"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7029)

  **Форма вызова [`crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7029):**

  ```lm2
  crypto.libsodium\crypto_hash_sha256_statebytes()
  ```

  **Реализация C:** [hash_sha256.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fhash_sha256.c&lang=ru#line-10)

  Источник: [crypto_hash_sha256.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-31) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0f0c8c4409573354).

  <a id="reading-method-capi_0f0c8c4409573354"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2862)

  **Форма вызова [`crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2862):**

  ```lm2
  crypto.libsodium\crypto_hash_sha256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha256_cp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-191)

  Источник: [crypto_hash_sha256.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=ru#line-46) · [LMX adapter: crypto.lm2:2853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2853) · [hash_sha256_cp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=ru#line-191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_df6c8df17efedd20).

  <a id="reading-method-capi_df6c8df17efedd20"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L4042)

  **Форма вызова [`crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L4042):**

  ```lm2
  crypto.libsodium\crypto_hash_sha512(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha512_cp.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-274)

  Источник: [crypto_hash_sha512.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:4005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4005) · [hash_sha512_cp.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e9838d728a64b785).

  <a id="reading-method-capi_e9838d728a64b785"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7054)

  **Форма вызова [`crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7054):**

  ```lm2
  crypto.libsodium\crypto_hash_sha512_bytes()
  ```

  **Реализация C:** [hash_sha512.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fhash_sha512.c&lang=ru#line-4)

  Источник: [crypto_hash_sha512.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-35) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f051f5c2bcd74c8).

  <a id="reading-method-capi_7f051f5c2bcd74c8"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L2954)

  **Форма вызова [`crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L2954):**

  ```lm2
  crypto.libsodium\crypto_hash_sha512_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha512_cp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-261)

  Источник: [crypto_hash_sha512.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-52) · [LMX adapter: crypto.lm2:2947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2947) · [hash_sha512_cp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e1756a23d8a7cec).

  <a id="reading-method-capi_4e1756a23d8a7cec"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8187)

  **Форма вызова [`crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8187):**

  ```lm2
  crypto.libsodium\crypto_hash_sha512_init(input_state)
  ```

  **Реализация C:** [hash_sha512_cp.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-196)

  Источник: [crypto_hash_sha512.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:8182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8182) · [hash_sha512_cp.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ef79d7b64756e47).

  <a id="reading-method-capi_3ef79d7b64756e47"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7059)

  **Форма вызова [`crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7059):**

  ```lm2
  crypto.libsodium\crypto_hash_sha512_statebytes()
  ```

  **Реализация C:** [hash_sha512.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fhash_sha512.c&lang=ru#line-10)

  Источник: [crypto_hash_sha512.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-31) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_470548968e84e85f).

  <a id="reading-method-capi_470548968e84e85f"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L2942)

  **Форма вызова [`crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L2942):**

  ```lm2
  crypto.libsodium\crypto_hash_sha512_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha512_cp.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-211)

  Источник: [crypto_hash_sha512.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=ru#line-46) · [LMX adapter: crypto.lm2:2933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2933) · [hash_sha512_cp.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_92a09b6955b1f336).

  <a id="reading-method-capi_92a09b6955b1f336"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L18503)

  Эта function обрабатывает один блок данных в рамках текущего вычисления SHA-256 . Эта function предназначена только для внутреннего использования.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L18503):**

  ```lm2
  crypto.mbedtls\mbedtls_internal_sha256_process(input_ctx input_data)
  ```

  **Реализация C:** [sha256.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-632)

  Источник: [sha256.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-130) · [LMX adapter: crypto.lm2:18492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18492) · [sha256.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-142) · [LMX adapter: crypto.lm2:18492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b109b89716dca82).

  <a id="reading-method-capi_9b109b89716dca82"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L18638)

  Эта function обрабатывает один блок данных в рамках текущего вычисления SHA-512 . Эта function предназначена только для внутреннего использования.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L18638):**

  ```lm2
  crypto.mbedtls\mbedtls_internal_sha512_process(input_ctx input_data)
  ```

  **Реализация C:** [sha512.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-748)

  Источник: [sha512.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-131) · [LMX adapter: crypto.lm2:18627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18627) · [sha512.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-143) · [LMX adapter: crypto.lm2:18627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18627)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_63412c52608a7fb8).

  <a id="reading-method-capi_63412c52608a7fb8"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10203)

  Процедура проверки SHA-224 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10203):**

  ```lm2
  crypto.mbedtls\mbedtls_sha224_self_test(input_verbose)
  ```

  **Реализация C:** [sha256.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-975)

  Источник: [sha256.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-175) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [sha256.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-181) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5dd34d33c707ffd6).

  <a id="reading-method-capi_5dd34d33c707ffd6"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L10641)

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

  **Форма вызова [`mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L10641):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256(input_input input_ilen input_output input_is224)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат SHA-256  рассчитывается как выход = input buffer SHA-256().

  вывод = SHA-256( input buffer)

  </details>

  **Реализация C:** [sha256.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-776)

  Источник: [sha256.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-773) · [sha256.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-145) · [LMX adapter: crypto.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0fcc607dc4263d4b).

  <a id="reading-method-capi_0fcc607dc4263d4b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18547)

  Эта function клонирует состояние context SHA-256 .

  **Форма вызова [`mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18547):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256_clone(input_dst input_src)
  ```

  **Реализация C:** [sha256.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-242)

  Источник: [sha256.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-71) · [LMX adapter: crypto.lm2:18540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18540) · [sha256.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-77) · [LMX adapter: crypto.lm2:18540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2274a9642a496a8c).

  <a id="reading-method-capi_2274a9642a496a8c"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18563)

  Эта function завершает операцию SHA-256  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18563):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-256 финальный дайджест

  </details>

  **Реализация C:** [sha256.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-703)

  Источник: [sha256.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-700) · [sha256.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-114) · [LMX adapter: crypto.lm2:18552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d4142611c0895ad).

  <a id="reading-method-capi_3d4142611c0895ad"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L22510)

  Эта function очищает context SHA-256 .

  **Форма вызова [`mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L22510):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256_free(input_ctx)
  ```

  **Реализация C:** [sha256.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-233)

  Источник: [sha256.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-62) · [LMX adapter: crypto.lm2:22504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22504) · [sha256.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-69) · [LMX adapter: crypto.lm2:22504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2fcfc72f538e5198).

  <a id="reading-method-capi_2fcfc72f538e5198"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L22516)

  Эта function инициализирует context SHA-256 .

  **Форма вызова [`mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L22516):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256_init(input_ctx)
  ```

  **Реализация C:** [sha256.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-228)

  Источник: [sha256.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-55) · [LMX adapter: crypto.lm2:22504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22504) · [sha256.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-60) · [LMX adapter: crypto.lm2:22504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b9b17265614d21da).

  <a id="reading-method-capi_b9b17265614d21da"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10210)

  Процедура проверки SHA-256 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10210):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256_self_test(input_verbose)
  ```

  **Реализация C:** [sha256.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-968)

  Источник: [sha256.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-185) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [sha256.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-191) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_671e6b335ea324ec).

  <a id="reading-method-capi_671e6b335ea324ec"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18535)

  Эта function запускает вычисление контрольной суммы SHA-224  или SHA-256 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18535):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256_starts(input_ctx input_is224)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-256  Настройка context

  примечание: is224 должен быть определен в соответствии с включенными символами MBEDTLS_SHA224_C/MBEDTLS_SHA256_C , иначе function вернет #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **Реализация C:** [sha256.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-251)

  Источник: [sha256.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-248) · [sha256.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-80) · [LMX adapter: crypto.lm2:18526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9528e6a9b53078c9).

  <a id="reading-method-capi_9528e6a9b53078c9"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L18521)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-256 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L18521):**

  ```lm2
  crypto.mbedtls\mbedtls_sha256_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-256 buffer процесса

  </details>

  **Реализация C:** [sha256.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-648)

  Источник: [sha256.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=ru#line-645) · [sha256.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=ru#line-97) · [LMX adapter: crypto.lm2:18508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_252c9b4fe3fc997a).

  <a id="reading-method-capi_252c9b4fe3fc997a"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10217)

  Процедура проверки SHA-384 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10217):**

  ```lm2
  crypto.mbedtls\mbedtls_sha384_self_test(input_verbose)
  ```

  **Реализация C:** [sha512.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-1105)

  Источник: [sha512.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-183) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [sha512.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-189) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_19264019035f4ed4).

  <a id="reading-method-capi_19264019035f4ed4"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L10660)

  Эта function вычисляет контрольную сумму SHA-512  или SHA-384  buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L10660):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512(input_input input_ilen input_output input_is384)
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

  Источник: [sha512.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-887) · [sha512.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-146) · [LMX adapter: crypto.lm2:10645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10645)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e82c281c56f24056).

  <a id="reading-method-capi_e82c281c56f24056"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18682)

  Эта function клонирует состояние context SHA-512 .

  **Форма вызова [`mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18682):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512_clone(input_dst input_src)
  ```

  **Реализация C:** [sha512.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-238)

  Источник: [sha512.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:18675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18675) · [sha512.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-78) · [LMX adapter: crypto.lm2:18675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18675)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29a57fccb8d68573).

  <a id="reading-method-capi_29a57fccb8d68573"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18698)

  Эта function завершает операцию SHA-512  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18698):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-512 финальный дайджест

  </details>

  **Реализация C:** [sha512.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-817)

  Источник: [sha512.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-814) · [sha512.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-115) · [LMX adapter: crypto.lm2:18687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18687)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e879c12e86f44bf9).

  <a id="reading-method-capi_e879c12e86f44bf9"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L22544)

  Эта function очищает context SHA-512 .

  **Форма вызова [`mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L22544):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512_free(input_ctx)
  ```

  **Реализация C:** [sha512.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-229)

  Источник: [sha512.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-62) · [LMX adapter: crypto.lm2:22538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22538) · [sha512.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-70) · [LMX adapter: crypto.lm2:22538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_942c99ffd8d82af5).

  <a id="reading-method-capi_942c99ffd8d82af5"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L22550)

  Эта function инициализирует context SHA-512 .

  **Форма вызова [`mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L22550):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512_init(input_ctx)
  ```

  **Реализация C:** [sha512.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-224)

  Источник: [sha512.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-54) · [LMX adapter: crypto.lm2:22538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22538) · [sha512.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-60) · [LMX adapter: crypto.lm2:22538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ba318841d87ad5b).

  <a id="reading-method-capi_5ba318841d87ad5b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10231)

  Процедура проверки SHA-512 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10231):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512_self_test(input_verbose)
  ```

  **Реализация C:** [sha512.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-1098)

  Источник: [sha512.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-193) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [sha512.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-199) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00a4474fdd7edfe7).

  <a id="reading-method-capi_00a4474fdd7edfe7"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18670)

  Эта function запускает вычисление контрольной суммы SHA-384  или SHA-512 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18670):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512_starts(input_ctx input_is384)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-512  Настройка context

  примечание: is384 должен быть определен в соответствии с включенными символами MBEDTLS_SHA384_C/MBEDTLS_SHA512_C , иначе function вернет #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **Реализация C:** [sha512.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-247)

  Источник: [sha512.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-244) · [sha512.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-81) · [LMX adapter: crypto.lm2:18661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7df63bd0dea8397c).

  <a id="reading-method-capi_7df63bd0dea8397c"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L18656)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-512 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L18656):**

  ```lm2
  crypto.mbedtls\mbedtls_sha512_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-512 buffer процесса

  </details>

  **Реализация C:** [sha512.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-763)

  Источник: [sha512.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=ru#line-760) · [sha512.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=ru#line-98) · [LMX adapter: crypto.lm2:18643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18643)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_08fcf015cbce99be).

  <a id="reading-method-capi_08fcf015cbce99be"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

### SHA-3 и Keccak

Семейство включает операции над состоянием Keccak и функции получения результата на его основе.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | `state` хранит SHA-3; Mbed TLS `id` выбирает его размер, clone копирует состояние из `src` в `dst`. |
| `input`, `ilen`, `in`, `inlen` | Байты сообщения и их длина. |
| `output`, `olen`, `out` | Выходной буфер принимает hash выбранного размера. Libsodium SHA3-256/512 записывает 32/64 байта; Mbed TLS получает ёмкость `olen`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto.crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L4028)

  **Форма вызова [`crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L4028):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3256(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-153)

  Источник: [crypto_hash_sha3.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-28) · [LMX adapter: crypto.lm2:4005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4005) · [hash_sha3.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d57bb3043ad5fbe9).

  <a id="reading-method-capi_d57bb3043ad5fbe9"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7034)

  **Форма вызова [`crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7034):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3256_bytes()
  ```

  <a id="worked-capi_1170f6d3d2021fea"></a>
  **Пример на LMX · `crypto_hash_sha3256_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_hash_sha3256_bytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_hash_sha3256_bytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [hash_sha3.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-120)

  Источник: [crypto_hash_sha3.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1170f6d3d2021fea).

  <a id="reading-method-capi_1170f6d3d2021fea"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2901)

  **Форма вызова [`crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2901):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3256_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha3.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-147)

  Источник: [crypto_hash_sha3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2894) · [hash_sha3.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_89104bc4c8b0a7df).

  <a id="reading-method-capi_89104bc4c8b0a7df"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8167)

  **Форма вызова [`crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8167):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3256_init(input_state)
  ```

  **Реализация C:** [hash_sha3.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-132)

  Источник: [crypto_hash_sha3.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-32) · [LMX adapter: crypto.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8162) · [hash_sha3.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_086b121892e32ee7).

  <a id="reading-method-capi_086b121892e32ee7"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7039)

  **Форма вызова [`crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7039):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3256_statebytes()
  ```

  **Реализация C:** [hash_sha3.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-126)

  Источник: [crypto_hash_sha3.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a69894b7b3632f56).

  <a id="reading-method-capi_a69894b7b3632f56"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2889)

  **Форма вызова [`crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2889):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-140)

  Источник: [crypto_hash_sha3.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:2879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2879) · [hash_sha3.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30b164620f72ae91).

  <a id="reading-method-capi_30b164620f72ae91"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L4035)

  **Форма вызова [`crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L4035):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3512(input_out input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-199)

  Источник: [crypto_hash_sha3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-58) · [LMX adapter: crypto.lm2:4005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4005) · [hash_sha3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0407636f120105f4).

  <a id="reading-method-capi_0407636f120105f4"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7044)

  **Форма вызова [`crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7044):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3512_bytes()
  ```

  **Реализация C:** [hash_sha3.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-166)

  Источник: [crypto_hash_sha3.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-55) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_22023f12c73f53f4).

  <a id="reading-method-capi_22023f12c73f53f4"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L2928)

  **Форма вызова [`crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L2928):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3512_final(input_state input_out)
  ```

  **Реализация C:** [hash_sha3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-193)

  Источник: [crypto_hash_sha3.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:2921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2921) · [hash_sha3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5a0870bf61a990a1).

  <a id="reading-method-capi_5a0870bf61a990a1"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8177)

  **Форма вызова [`crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8177):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3512_init(input_state)
  ```

  **Реализация C:** [hash_sha3.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-178)

  Источник: [crypto_hash_sha3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-62) · [LMX adapter: crypto.lm2:8172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8172) · [hash_sha3.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3305ed985fa3d92e).

  <a id="reading-method-capi_3305ed985fa3d92e"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7049)

  **Форма вызова [`crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7049):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3512_statebytes()
  ```

  **Реализация C:** [hash_sha3.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-172)

  Источник: [crypto_hash_sha3.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-51) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8061f4dab2a138a5).

  <a id="reading-method-capi_8061f4dab2a138a5"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L2916)

  **Форма вызова [`crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L2916):**

  ```lm2
  crypto.libsodium\crypto_hash_sha3512_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [hash_sha3.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-186)

  Источник: [crypto_hash_sha3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=ru#line-66) · [LMX adapter: crypto.lm2:2906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2906) · [hash_sha3.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=ru#line-186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_868943eed543030f).

  <a id="reading-method-capi_868943eed543030f"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L11077)

  Эта function вычисляет контрольную сумму SHA-3  buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L11077):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3(input_id input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат SHA-3  рассчитывается как выход = SHA-3(id, input buffer, d).

  вывод = SHA-3( input buffer)

  </details>

  **Реализация C:** [sha3.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-379)

  Источник: [sha3.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-376) · [sha3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-130) · [LMX adapter: crypto.lm2:11061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c8b59f7c02b51b1f).

  <a id="reading-method-capi_c8b59f7c02b51b1f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18605)

  Эта function клонирует состояние context SHA-3 .

  **Форма вызова [`mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18605):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3_clone(input_dst input_src)
  ```

  **Реализация C:** [sha3.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-261)

  Источник: [sha3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-74) · [LMX adapter: crypto.lm2:18598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18598) · [sha3.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-80) · [LMX adapter: crypto.lm2:18598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_043a04733372503d).

  <a id="reading-method-capi_043a04733372503d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18622)

  Эта function завершает операцию SHA-3  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18622):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3_finish(input_ctx input_output input_olen)
  ```

  **Реализация C:** [sha3.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-342)

  Источник: [sha3.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-112) · [LMX adapter: crypto.lm2:18610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18610) · [sha3.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-127) · [LMX adapter: crypto.lm2:18610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18610)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_319fda030e26ba0d).

  <a id="reading-method-capi_319fda030e26ba0d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L22527)

  Эта function очищает context SHA-3 .

  **Форма вызова [`mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L22527):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3_free(input_ctx)
  ```

  **Реализация C:** [sha3.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-252)

  Источник: [sha3.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-65) · [LMX adapter: crypto.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22521) · [sha3.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8723cc5d636245dc).

  <a id="reading-method-capi_8723cc5d636245dc"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L22533)

  Эта function инициализирует context SHA-3 .

  **Форма вызова [`mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L22533):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3_init(input_ctx)
  ```

  **Реализация C:** [sha3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-247)

  Источник: [sha3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-58) · [LMX adapter: crypto.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22521) · [sha3.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-63) · [LMX adapter: crypto.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b1cac73fbd9b2ed5).

  <a id="reading-method-capi_b1cac73fbd9b2ed5"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10224)

  Процедура проверки алгоритмов, реализуемых этим модулем: SHA3-224, SHA3-256, SHA3-384, SHA3-512..

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10224):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3_self_test(input_verbose)
  ```

  **Реализация C:** [sha3.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-665)

  Источник: [sha3.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-159) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [sha3.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-165) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46a868fa94a5b351).

  <a id="reading-method-capi_46a868fa94a5b351"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18593)

  Эта function запускает вычисление контрольной суммы SHA-3 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18593):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3_starts(input_ctx input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-3  Настройка context

  </details>

  **Реализация C:** [sha3.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-270)

  Источник: [sha3.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-267) · [sha3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-83) · [LMX adapter: crypto.lm2:18584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18584)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0666b050cd298d42).

  <a id="reading-method-capi_0666b050cd298d42"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L18579)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-3 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L18579):**

  ```lm2
  crypto.mbedtls\mbedtls_sha3_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-3 buffer процесса

  </details>

  **Реализация C:** [sha3.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-302)

  Источник: [sha3.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=ru#line-299) · [sha3.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=ru#line-95) · [LMX adapter: crypto.lm2:18568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18568)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d6cdb7ecbb4cd655).

  <a id="reading-method-capi_d6cdb7ecbb4cd655"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Короткие хеши с ключом

Эти функции вычисляют короткий результат с заданным ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `inlen` | Входные байты сообщения и их количество. |
| `k` | 16-байтовый ключ SipHash; keygen заполняет его новым значением. |
| `out` | SipHash-2-4 записывает 8 байтов, SipHash-x-2-4 — 16. Запросы байты/keybytes возвращают размеры выбранного семейства. |

- [`crypto.crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L4139)

  **Форма вызова [`crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L4139):**

  ```lm2
  crypto.libsodium\crypto_shorthash(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [crypto_shorthash.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-24)

  Источник: [crypto_shorthash.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1382e5ff597851f8).

  <a id="reading-method-capi_1382e5ff597851f8"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7786)

  **Форма вызова [`crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7786):**

  ```lm2
  crypto.libsodium\crypto_shorthash_bytes()
  ```

  **Реализация C:** [crypto_shorthash.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-6)

  Источник: [crypto_shorthash.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_adbf3548fef99c63).

  <a id="reading-method-capi_adbf3548fef99c63"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7791)

  **Форма вызова [`crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7791):**

  ```lm2
  crypto.libsodium\crypto_shorthash_keybytes()
  ```

  **Реализация C:** [crypto_shorthash.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-12)

  Источник: [crypto_shorthash.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_401e4b237c1345b7).

  <a id="reading-method-capi_401e4b237c1345b7"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8605)

  **Форма вызова [`crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8605):**

  ```lm2
  crypto.libsodium\crypto_shorthash_keygen(input_k)
  ```

  **Реализация C:** [crypto_shorthash.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-31)

  Источник: [crypto_shorthash.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:8601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_94ae35f17f5baa62).

  <a id="reading-method-capi_94ae35f17f5baa62"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6382)

  **Форма вызова [`crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6382):**

  ```lm2
  crypto.libsodium\crypto_shorthash_primitive()
  ```

  **Реализация C:** [crypto_shorthash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=ru#line-18)

  Источник: [crypto_shorthash.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=ru#line-26) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_183f7e2526bf8917).

  <a id="reading-method-capi_183f7e2526bf8917"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L4147)

  **Форма вызова [`crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L4147):**

  ```lm2
  crypto.libsodium\crypto_shorthash_siphash24(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [shorthash_siphash24_ref.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fref%2Fshorthash_siphash24_ref.c&lang=ru#line-6)

  Источник: [crypto_shorthash_siphash24.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4bb7ee347a69aeee).

  <a id="reading-method-capi_4bb7ee347a69aeee"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7797)

  -- 64-битовый вывод --

  **Форма вызова [`crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7797):**

  ```lm2
  crypto.libsodium\crypto_shorthash_siphash24_bytes()
  ```

  <a id="worked-capi_22acf1124dc20a15"></a>
  **Пример на LMX · `crypto_shorthash_siphash24_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_shorthash_siphash24_bytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_shorthash_siphash24_bytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [shorthash_siphash24.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphash24.c&lang=ru#line-4)

  Источник: [crypto_shorthash_siphash24.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-14) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_shorthash_siphash24.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_22acf1124dc20a15).

  <a id="reading-method-capi_22acf1124dc20a15"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7802)

  **Форма вызова [`crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7802):**

  ```lm2
  crypto.libsodium\crypto_shorthash_siphash24_keybytes()
  ```

  **Реализация C:** [shorthash_siphash24.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphash24.c&lang=ru#line-9)

  Источник: [crypto_shorthash_siphash24.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ed5a34d677bc745e).

  <a id="reading-method-capi_ed5a34d677bc745e"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L4155)

  **Форма вызова [`crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L4155):**

  ```lm2
  crypto.libsodium\crypto_shorthash_siphashx24(input_out input_in input_inlen input_k)
  ```

  **Реализация C:** [shorthash_siphashx24_ref.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fref%2Fshorthash_siphashx24_ref.c&lang=ru#line-6)

  Источник: [crypto_shorthash_siphash24.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b01501328ec63eb3).

  <a id="reading-method-capi_b01501328ec63eb3"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7808)

  -- 128-битовый вывод --

  **Форма вызова [`crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7808):**

  ```lm2
  crypto.libsodium\crypto_shorthash_siphashx24_bytes()
  ```

  **Реализация C:** [shorthash_siphashx24.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphashx24.c&lang=ru#line-4)

  Источник: [crypto_shorthash_siphash24.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433) · [crypto_shorthash_siphash24.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_61db3ef0fcc848b9).

  <a id="reading-method-capi_61db3ef0fcc848b9"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7813)

  **Форма вызова [`crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7813):**

  ```lm2
  crypto.libsodium\crypto_shorthash_siphashx24_keybytes()
  ```

  **Реализация C:** [shorthash_siphashx24.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphashx24.c&lang=ru#line-9)

  Источник: [crypto_shorthash_siphash24.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ab59f782e415a476).

  <a id="reading-method-capi_ab59f782e415a476"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

### SHAKE и расширяемый выход

Длина получаемого выхода задаётся потребителем поддерживающей это функции.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `domain` | `state` хранит SHAKE/TurboSHAKE; init_with_domain выбирает байт разделения доменов для этого вычисления. |
| `in`, `inlen` | Update добавляет `inlen` входных байтов до перехода к squeeze. |
| `out`, `outlen` | Squeeze записывает `outlen` байтов; последующие squeeze продолжают тот же выходной поток. |

- [`crypto.crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L5514)

  **Форма вызова [`crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L5514):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_shake128.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-24)

  Источник: [crypto_xof_shake128.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-32) · [LMX adapter: crypto.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_93a836c5988702f1).

  <a id="reading-method-capi_93a836c5988702f1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8015)

  **Форма вызова [`crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8015):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128_blockbytes()
  ```

  <a id="worked-capi_e644f993f2530e0d"></a>
  **Пример на LMX · `crypto_xof_shake128_blockbytes`**

  Сравним результат `crypto_xof_shake128_blockbytes` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t crypto.libsodium\crypto_xof_shake128_blockbytes()
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xof_shake128.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-6)

  Источник: [crypto_xof_shake128.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e644f993f2530e0d).

  <a id="reading-method-capi_e644f993f2530e0d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8078)

  **Форма вызова [`crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8078):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128_domain_standard()
  ```

  **Реализация C:** [xof_shake128.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-18)

  Источник: [crypto_xof_shake128.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_79ea91219824f03f).

  <a id="reading-method-capi_79ea91219824f03f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8226)

  **Форма вызова [`crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8226):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128_init(input_state)
  ```

  **Реализация C:** [xof_shake128.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-33)

  Источник: [crypto_xof_shake128.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:8221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fa465ecf37413e94).

  <a id="reading-method-capi_fa465ecf37413e94"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3324)

  **Форма вызова [`crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3324):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_shake128.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-43)

  Источник: [crypto_xof_shake128.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-39) · [LMX adapter: crypto.lm2:3317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_57982193ec5716dd).

  <a id="reading-method-capi_57982193ec5716dd"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3312)

  **Форма вызова [`crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3312):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_shake128.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-63)

  Источник: [crypto_xof_shake128.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:3303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5ff996e491230b8c).

  <a id="reading-method-capi_5ff996e491230b8c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8020)

  **Форма вызова [`crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8020):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128_statebytes()
  ```

  **Реализация C:** [xof_shake128.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-12)

  Источник: [crypto_xof_shake128.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56c9e7bf4e8f431d).

  <a id="reading-method-capi_56c9e7bf4e8f431d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3298)

  **Форма вызова [`crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3298):**

  ```lm2
  crypto.libsodium\crypto_xof_shake128_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_shake128.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=ru#line-53)

  Источник: [crypto_xof_shake128.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:3289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b66edf1330c0f2f).

  <a id="reading-method-capi_6b66edf1330c0f2f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L5523)

  Одноразовый API

  **Форма вызова [`crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L5523):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_shake256.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-24)

  Источник: [crypto_xof_shake256.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-27) · [LMX adapter: crypto.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5503) · [crypto_xof_shake256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3783f8d2f82e4bd6).

  <a id="reading-method-capi_3783f8d2f82e4bd6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8025)

  **Форма вызова [`crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8025):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256_blockbytes()
  ```

  **Реализация C:** [xof_shake256.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-6)

  Источник: [crypto_xof_shake256.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2e97c50700611d79).

  <a id="reading-method-capi_2e97c50700611d79"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8083)

  **Форма вызова [`crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8083):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256_domain_standard()
  ```

  **Реализация C:** [xof_shake256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-18)

  Источник: [crypto_xof_shake256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a259f870aec4a94).

  <a id="reading-method-capi_9a259f870aec4a94"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8237)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8237):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256_init(input_state)
  ```

  **Реализация C:** [xof_shake256.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-33)

  Источник: [crypto_xof_shake256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-32) · [LMX adapter: crypto.lm2:8231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8231) · [crypto_xof_shake256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:8231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8264828249d86d9f).

  <a id="reading-method-capi_8264828249d86d9f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3365)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3365):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_shake256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-43)

  Источник: [crypto_xof_shake256.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:3357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3357) · [crypto_xof_shake256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:3357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3357)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5d959876c1caa51).

  <a id="reading-method-capi_a5d959876c1caa51"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3352)

  **Форма вызова [`crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3352):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_shake256.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-63)

  Источник: [crypto_xof_shake256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:3343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30de41b83d1de438).

  <a id="reading-method-capi_30de41b83d1de438"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8030)

  **Форма вызова [`crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8030):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256_statebytes()
  ```

  **Реализация C:** [xof_shake256.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-12)

  Источник: [crypto_xof_shake256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6ecc471b820c0130).

  <a id="reading-method-capi_6ecc471b820c0130"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3338)

  **Форма вызова [`crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3338):**

  ```lm2
  crypto.libsodium\crypto_xof_shake256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_shake256.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=ru#line-53)

  Источник: [crypto_xof_shake256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3329)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_21a66c96a811a4b6).

  <a id="reading-method-capi_21a66c96a811a4b6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L5532)

  Одноразовый API

  **Форма вызова [`crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L5532):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake128.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-24)

  Источник: [crypto_xof_turboshake128.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-27) · [LMX adapter: crypto.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5503) · [crypto_xof_turboshake128.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e908d5477c3661cf).

  <a id="reading-method-capi_e908d5477c3661cf"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8035)

  **Форма вызова [`crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8035):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128_blockbytes()
  ```

  **Реализация C:** [xof_turboshake128.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-6)

  Источник: [crypto_xof_turboshake128.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f41998f4f8ab1c89).

  <a id="reading-method-capi_f41998f4f8ab1c89"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8088)

  **Форма вызова [`crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8088):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128_domain_standard()
  ```

  **Реализация C:** [xof_turboshake128.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-18)

  Источник: [crypto_xof_turboshake128.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4f3184d46e464c7f).

  <a id="reading-method-capi_4f3184d46e464c7f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8248)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8248):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128_init(input_state)
  ```

  **Реализация C:** [xof_turboshake128.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-33)

  Источник: [crypto_xof_turboshake128.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-32) · [LMX adapter: crypto.lm2:8242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8242) · [crypto_xof_turboshake128.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:8242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_326fdb0e88f76312).

  <a id="reading-method-capi_326fdb0e88f76312"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3406)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3406):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_turboshake128.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-43)

  Источник: [crypto_xof_turboshake128.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3398) · [crypto_xof_turboshake128.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8d21f64eb02fb234).

  <a id="reading-method-capi_8d21f64eb02fb234"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3393)

  **Форма вызова [`crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3393):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_turboshake128.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-64)

  Источник: [crypto_xof_turboshake128.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:3384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d273fac014618487).

  <a id="reading-method-capi_d273fac014618487"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8040)

  **Форма вызова [`crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8040):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128_statebytes()
  ```

  **Реализация C:** [xof_turboshake128.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-12)

  Источник: [crypto_xof_turboshake128.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a60dc5e9a26c7a50).

  <a id="reading-method-capi_a60dc5e9a26c7a50"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3379)

  **Форма вызова [`crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3379):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake128_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake128.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=ru#line-54)

  Источник: [crypto_xof_turboshake128.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:3370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7507491dfbbd387e).

  <a id="reading-method-capi_7507491dfbbd387e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L5541)

  Одноразовый API

  **Форма вызова [`crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L5541):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256(input_out input_outlen input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake256.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-24)

  Источник: [crypto_xof_turboshake256.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-27) · [LMX adapter: crypto.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5503) · [crypto_xof_turboshake256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_38fe4972efe96d07).

  <a id="reading-method-capi_38fe4972efe96d07"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8045)

  **Форма вызова [`crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8045):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256_blockbytes()
  ```

  **Реализация C:** [xof_turboshake256.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-6)

  Источник: [crypto_xof_turboshake256.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-13) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b0ddad6d96311bc2).

  <a id="reading-method-capi_b0ddad6d96311bc2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8093)

  **Форма вызова [`crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8093):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256_domain_standard()
  ```

  **Реализация C:** [xof_turboshake256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-18)

  Источник: [crypto_xof_turboshake256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bd0eb82f2ac1d396).

  <a id="reading-method-capi_bd0eb82f2ac1d396"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8259)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8259):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256_init(input_state)
  ```

  **Реализация C:** [xof_turboshake256.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-33)

  Источник: [crypto_xof_turboshake256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-32) · [LMX adapter: crypto.lm2:8253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8253) · [crypto_xof_turboshake256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-34) · [LMX adapter: crypto.lm2:8253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6fcaf065b23f19f7).

  <a id="reading-method-capi_6fcaf065b23f19f7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3447)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3447):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256_init_with_domain(input_state input_domain)
  ```

  **Реализация C:** [xof_turboshake256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-43)

  Источник: [crypto_xof_turboshake256.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3439) · [crypto_xof_turboshake256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-38) · [LMX adapter: crypto.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3439)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_51dde345cd220eb3).

  <a id="reading-method-capi_51dde345cd220eb3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3434)

  **Форма вызова [`crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3434):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256_squeeze(input_state input_out input_outlen)
  ```

  **Реализация C:** [xof_turboshake256.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-64)

  Источник: [crypto_xof_turboshake256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:3425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_848f1f02a905bfeb).

  <a id="reading-method-capi_848f1f02a905bfeb"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8050)

  **Форма вызова [`crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8050):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256_statebytes()
  ```

  **Реализация C:** [xof_turboshake256.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-12)

  Источник: [crypto_xof_turboshake256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_507d295a6f5a4429).

  <a id="reading-method-capi_507d295a6f5a4429"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3420)

  **Форма вызова [`crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3420):**

  ```lm2
  crypto.libsodium\crypto_xof_turboshake256_update(input_state input_in input_inlen)
  ```

  **Реализация C:** [xof_turboshake256.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=ru#line-54)

  Источник: [crypto_xof_turboshake256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3411)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_91153fc25fc102bc).

  <a id="reading-method-capi_91153fc25fc102bc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### MD2, MD4 и MD5

Для каждого алгоритма предусмотрены своё состояние, обработка частей и получение результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 16 байтов результата MD5; `verbose` включает вывод результатов самопроверки. |

- [`crypto.mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L16726)

  MD5 Блок данных процесса (только для внутреннего использования)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L16726):**

  ```lm2
  crypto.mbedtls\mbedtls_internal_md5_process(input_ctx input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-64)

  Источник: [md5.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-136) · [LMX adapter: crypto.lm2:16717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16717) · [md5.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-149) · [LMX adapter: crypto.lm2:16717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6079a66a6ea08f46).

  <a id="reading-method-capi_6079a66a6ea08f46"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L10676)

  Выход = MD5 (input buffer)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L10676):**

  ```lm2
  crypto.mbedtls\mbedtls_md5(input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вывод = MD5(input buffer)

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-317)

  Источник: [md5.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-314) · [md5.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-152) · [LMX adapter: crypto.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_efb58874df2e76df).

  <a id="reading-method-capi_efb58874df2e76df"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L16754)

  Клонировать (состояние) context MD5

  **Форма вызова [`mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L16754):**

  ```lm2
  crypto.mbedtls\mbedtls_md5_clone(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-41)

  Источник: [md5.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-74) · [LMX adapter: crypto.lm2:16747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16747) · [md5.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:16747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16747)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_96ea8b7e6cea2255).

  <a id="reading-method-capi_96ea8b7e6cea2255"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16768)

  MD5 окончательный дайджест

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16768):**

  ```lm2
  crypto.mbedtls\mbedtls_md5_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-255)

  Источник: [md5.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-120) · [LMX adapter: crypto.lm2:16759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16759) · [md5.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-133) · [LMX adapter: crypto.lm2:16759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16759)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b0f459c60e80d0d).

  <a id="reading-method-capi_8b0f459c60e80d0d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L22213)

  Очистить context MD5

  **Форма вызова [`mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L22213):**

  ```lm2
  crypto.mbedtls\mbedtls_md5_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-32)

  Источник: [md5.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-62) · [LMX adapter: crypto.lm2:22208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22208) · [md5.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-72) · [LMX adapter: crypto.lm2:22208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_872e82c1c56e0736).

  <a id="reading-method-capi_872e82c1c56e0736"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L22219)

  Инициализировать context MD5

  **Форма вызова [`mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L22219):**

  ```lm2
  crypto.mbedtls\mbedtls_md5_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм MD5 был разработан Роном Ривестом в 1991.

  http://www.ietf.org/rfc/rfc1321.txt.

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-27)

  Источник: [md5.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-7) · [md5.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-50) · [LMX adapter: crypto.lm2:22208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3f220489cb0b085a).

  <a id="reading-method-capi_3f220489cb0b085a"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10140)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10140):**

  ```lm2
  crypto.mbedtls\mbedtls_md5_self_test(input_verbose)
  ```

  <a id="worked-capi_dc4c752f7b206c5b"></a>
  **Пример на LMX · `mbedtls_md5_self_test`**

  Проверим `MD5` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_md5_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-385)

  Источник: [md5.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-382) · [md5.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-172) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc4c752f7b206c5b).

  <a id="reading-method-capi_dc4c752f7b206c5b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22204)

  MD5 Настройка context

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22204):**

  ```lm2
  crypto.mbedtls\mbedtls_md5_starts(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-50)

  Источник: [md5.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-88) · [LMX adapter: crypto.lm2:22197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22197) · [md5.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-100) · [LMX adapter: crypto.lm2:22197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4d735a695f10ed0d).

  <a id="reading-method-capi_4d735a695f10ed0d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L16742)

  MD5 buffer процесса

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L16742):**

  ```lm2
  crypto.mbedtls\mbedtls_md5_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: MD5 считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [md5.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=ru#line-203)

  Источник: [md5.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-102) · [LMX adapter: crypto.lm2:16731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16731) · [md5.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=ru#line-116) · [LMX adapter: crypto.lm2:16731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16731)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f6189ff8a94e6782).

  <a id="reading-method-capi_f6189ff8a94e6782"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### SHA-1

Однократная и потоковая формы дают результат одного выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 20 байтов результата SHA-1; `verbose` включает вывод результатов самопроверки. |

- [`crypto.mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L18443)

  SHA-1  Блок данных процесса (только для внутреннего использования).

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L18443):**

  ```lm2
  crypto.mbedtls\mbedtls_internal_sha1_process(input_ctx input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-65)

  Источник: [sha1.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-153) · [LMX adapter: crypto.lm2:18433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18433) · [sha1.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-168) · [LMX adapter: crypto.lm2:18433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7a49e2983da107b).

  <a id="reading-method-capi_c7a49e2983da107b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L10702)

  Эта function вычисляет контрольную сумму SHA-1  buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L10702):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1(input_input input_ilen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function выделяет context, выполняет вычисления и освобождает context.

  Результат SHA-1  рассчитывается как выход = input buffer SHA-1().

  вывод = SHA-1( input buffer)

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-354)

  Источник: [sha1.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-351) · [sha1.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-171) · [LMX adapter: crypto.lm2:10681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10681)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6397ebecfa78b385).

  <a id="reading-method-capi_6397ebecfa78b385"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18472)

  Эта function клонирует состояние context SHA-1 .

  **Форма вызова [`mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18472):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1_clone(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-41)

  Источник: [sha1.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-84) · [LMX adapter: crypto.lm2:18465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18465) · [sha1.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-95) · [LMX adapter: crypto.lm2:18465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a989ca8767eb8772).

  <a id="reading-method-capi_a989ca8767eb8772"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18487)

  Эта function завершает операцию SHA-1  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18487):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1_finish(input_ctx input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-1 финальный дайджест

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-291)

  Источник: [sha1.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-288) · [sha1.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-134) · [LMX adapter: crypto.lm2:18477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_522831cbcb0b2f6d).

  <a id="reading-method-capi_522831cbcb0b2f6d"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L22493)

  Эта function очищает context SHA-1 .

  **Форма вызова [`mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L22493):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-32)

  Источник: [sha1.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-69) · [LMX adapter: crypto.lm2:22487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22487) · [sha1.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-82) · [LMX adapter: crypto.lm2:22487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8eb3406876532b8b).

  <a id="reading-method-capi_8eb3406876532b8b"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L22499)

  Эта function инициализирует context SHA-1 .

  **Форма вызова [`mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L22499):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Стандарт SHA-1  был опубликован NIST в 1993.

  http://www.itl.nist.gov/fipspubs/fip180-1.htm.

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-27)

  Источник: [sha1.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-7) · [sha1.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-56) · [LMX adapter: crypto.lm2:22487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_551bf28c8ae056f1).

  <a id="reading-method-capi_551bf28c8ae056f1"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10196)

  Процедура проверки SHA-1 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10196):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1_self_test(input_verbose)
  ```

  <a id="worked-capi_bbefdb203fce0d67"></a>
  **Пример на LMX · `mbedtls_sha1_self_test`**

  Проверим `SHA1` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_sha1_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-409)

  Источник: [sha1.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-406) · [sha1.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-200) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bbefdb203fce0d67).

  <a id="reading-method-capi_bbefdb203fce0d67"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22483)

  Эта function запускает вычисление контрольной суммы SHA-1 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L22483):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1_starts(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-1  Настройка context

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-50)

  Источник: [sha1.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-47) · [sha1.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-98) · [LMX adapter: crypto.lm2:22476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_319b4dd7342d3601).

  <a id="reading-method-capi_319b4dd7342d3601"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

- [`crypto.mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L18460)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-1 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L18460):**

  ```lm2
  crypto.mbedtls\mbedtls_sha1_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SHA-1 buffer процесса

  предупреждение: SHA-1  считается слабым дайджестом сообщения, и его использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более строгие дайджесты сообщений.

  </details>

  **Реализация C:** [sha1.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-238)

  Источник: [sha1.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=ru#line-235) · [sha1.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=ru#line-113) · [LMX adapter: crypto.lm2:18448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b7eb1f9c9f214f2).

  <a id="reading-method-capi_9b7eb1f9c9f214f2"></a>

  [По теме: Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)

### Перестановка Keccak

Операции инициализируют состояние, применяют перестановку и читают или изменяют его байты.

| Аргументы | Назначение и применение |
| --- | --- |
| `state` | Состояние Keccak-f[1600] содержит 25 слов по 64 бита; permutation обновляет его на месте. |
| `bytes`, `offset`, `length` | Inject XOR-добавляет входные байты в состояние, extract читает байты из него. `offset` и `length` выбирают байтовый участок состояния. |

- [`crypto.crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2587)

  **Форма вызова [`crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2587):**

  ```lm2
  crypto.libsodium\crypto_core_keccak1600_extract_bytes(input_state input_bytes input_offset input_length)
  ```

  **Реализация C:** [keccak1600.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-40)

  Источник: [crypto_core_keccak1600.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-49) · [LMX adapter: crypto.lm2:2578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fd746443603983d8).

  <a id="reading-method-capi_fd746443603983d8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L8137)

  **Форма вызова [`crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L8137):**

  ```lm2
  crypto.libsodium\crypto_core_keccak1600_init(input_state)
  ```

  **Реализация C:** [keccak1600.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-26)

  Источник: [crypto_core_keccak1600.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-39) · [LMX adapter: crypto.lm2:8133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_807fd9887812d7b3).

  <a id="reading-method-capi_807fd9887812d7b3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L8142)

  **Форма вызова [`crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L8142):**

  ```lm2
  crypto.libsodium\crypto_core_keccak1600_permute_12(input_state)
  ```

  **Реализация C:** [keccak1600.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-54)

  Источник: [crypto_core_keccak1600.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-59) · [LMX adapter: crypto.lm2:8133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_77de5e3beb292894).

  <a id="reading-method-capi_77de5e3beb292894"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L8147)

  **Форма вызова [`crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L8147):**

  ```lm2
  crypto.libsodium\crypto_core_keccak1600_permute_24(input_state)
  ```

  **Реализация C:** [keccak1600.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-48)

  Источник: [crypto_core_keccak1600.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-55) · [LMX adapter: crypto.lm2:8133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d2fba2af27313a62).

  <a id="reading-method-capi_d2fba2af27313a62"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6854)

  **Форма вызова [`crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6854):**

  ```lm2
  crypto.libsodium\crypto_core_keccak1600_statebytes()
  ```

  <a id="worked-capi_6146eb8bcf25c1c2"></a>
  **Пример на LMX · `crypto_core_keccak1600_statebytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_core_keccak1600_statebytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_core_keccak1600_statebytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [keccak1600.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-20)

  Источник: [crypto_core_keccak1600.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6146eb8bcf25c1c2).

  <a id="reading-method-capi_6146eb8bcf25c1c2"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2744)

  **Форма вызова [`crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2744):**

  ```lm2
  crypto.libsodium\crypto_core_keccak1600_xor_bytes(input_state input_bytes input_offset input_length)
  ```

  **Реализация C:** [keccak1600.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=ru#line-32)

  Источник: [crypto_core_keccak1600.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=ru#line-43) · [LMX adapter: crypto.lm2:2735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f97ea33bfc7bf0d5).

  <a id="reading-method-capi_f97ea33bfc7bf0d5"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
