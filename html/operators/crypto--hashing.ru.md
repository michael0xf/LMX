# Криптографические хеши

Криптографические хеши — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Хеш преобразует сообщение произвольной длины в результат заданного размера. Однократная форма принимает весь вход; потоковая — состояние и последовательные части. Размер результата и наличие ключа зависят от выбранного семейства.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L24184)

  **Форма вызова [`crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L24184):**

  ```lm2
  crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:126](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_5e60129d361b6c2e).

- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L23878)

  **Форма вызова [`crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L23878):**

  ```lm2
  crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:149](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_c2e3c77fe7175bf2).

- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L23889)

  **Форма вызова [`crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L23889):**

  ```lm2
  crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:144](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_de7d476f373255e6).

- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L24203)

  **Форма вызова [`crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L24203):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8951e2d212bfaa25).

- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L23904)

  **Форма вызова [`crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L23904):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:145](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_e88c50881d8249e9).

- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L23867)

  **Форма вызова [`crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L23867):**

  ```lm2
  crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [monocypher.h:147](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4e926c77875958ce).

- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L4494)

  **Форма вызова [`crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L4494):**

  ```lm2
  crypto\libsodium\crypto_generichash(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c8a6c632c84db84a).

- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L4504)

  **Форма вызова [`crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L4504):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash_blake2b.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d806aa9ec556a34b).

- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6735)

  **Форма вызова [`crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6735):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_72b3843556087515).

- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6740)

  **Форма вызова [`crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6740):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f9e82d6aa8a7d7f).

- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6745)

  **Форма вызова [`crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6745):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_min()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e6b416c7ee16636b).

- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L5311)

  **Форма вызова [`crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L5311):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_final(input_state input_out input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash_blake2b.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3f4abf1f7e8a0eb3).

- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L5297)

  **Форма вызова [`crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L5297):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init(input_state input_key input_keylen input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash_blake2b.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48d556df15562733).

- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5281)

  **Форма вызова [`crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5281):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init_salt_personal(input_state input_key input_keylen input_outlen input_salt input_personal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash_blake2b.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_09290d29072afe9d).

- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6750)

  **Форма вызова [`crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6750):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_37e756dafb32657b).

- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6755)

  **Форма вызова [`crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6755):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9615c21f0ae27bdd).

- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6760)

  **Форма вызова [`crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6760):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_min()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5cf782cf8c7c8182).

- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1983)

  **Форма вызова [`crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1983):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash_blake2b.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2df59edb54659bf3).

- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6765)

  **Форма вызова [`crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6765):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_personalbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bde5f69321a76126).

- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L4474)

  **Форма вызова [`crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L4474):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_salt_personal(input_out input_outlen input_in input_inlen input_key input_keylen input_salt input_personal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash_blake2b.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4063df9357bae65c).

- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6770)

  **Форма вызова [`crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6770):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_saltbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cdcf74da9d8e831e).

- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6775)

  **Форма вызова [`crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6775):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash_blake2b.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e71cf5c8a43e194).

- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L5261)

  **Форма вызова [`crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L5261):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash_blake2b.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_54f52e316d308e19).

- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6780)

  **Форма вызова [`crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6780):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_28e5aa1bee01d7ed).

- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6785)

  **Форма вызова [`crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6785):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2a17499bfce61233).

- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6790)

  **Форма вызова [`crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6790):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_min()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63f80d14249275be).

- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L5355)

  **Форма вызова [`crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L5355):**

  ```lm2
  crypto\libsodium\crypto_generichash_final(input_state input_out input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55211ebc650d742e).

- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L5341)

  **Форма вызова [`crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L5341):**

  ```lm2
  crypto\libsodium\crypto_generichash_init(input_state input_key input_keylen input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ae3b449211c373f6).

- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6795)

  **Форма вызова [`crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6795):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a6440a958585e948).

- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6800)

  **Форма вызова [`crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6800):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_98b5e18c9b1476f2).

- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6805)

  **Форма вызова [`crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6805):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_min()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5aa1648340c067c).

- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1974)

  **Форма вызова [`crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1974):**

  ```lm2
  crypto\libsodium\crypto_generichash_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_de3b10edf5ccb5fc).

- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6070)

  **Форма вызова [`crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6070):**

  ```lm2
  crypto\libsodium\crypto_generichash_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3b43a6c244ba6260).

- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6810)

  **Форма вызова [`crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6810):**

  ```lm2
  crypto\libsodium\crypto_generichash_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_generichash.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f36cc9305a2e29d3).

- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L5325)

  **Форма вызова [`crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L5325):**

  ```lm2
  crypto\libsodium\crypto_generichash_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_generichash.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a56ccc7ef5044c09).

### Контексты хеширования и проверки хеша

Общие операции выбирают алгоритм, накапливают входные данные и получают или сравнивают итог.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Состояние `hash` сохраняет вычисление между update и finish; clone получает отдельные источник и назначение. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | Идентификатор или descriptor выбирает `hash`; Mbed TLS setup использует `hmac` для подготовки `hmac`-возможности контекста. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Вход — байты с длиной либо файл `path`. `internal_process` RIPEMD-160 получает один полный блок. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish записывает `hash` в буфер заданной ёмкости; compare/verify читает ожидаемый `hash`. `hash_length` сообщает длину или задаёт её в форме verify. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L2872)

  **Форма вызова [`crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L2872):**

  ```lm2
  crypto\libsodium\crypto_hash(input_out input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L28) · [crypto_hash.c:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/crypto_hash.c#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5d8e52e8566b5e2b).

- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6815)

  **Форма вызова [`crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6815):**

  ```lm2
  crypto\libsodium\crypto_hash_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00579edfd8132c1d).

- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6075)

  **Форма вызова [`crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6075):**

  ```lm2
  crypto\libsodium\crypto_hash_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d349983683efb6ca).

- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L18438)

  RIPEMD-160  Блок данных процесса (только для внутреннего использования)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L18438):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_ripemd160_process(input_ctx input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L66) · [ripemd160.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_505a6f56bf5019c7).

- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L11103)

  Эта function вычисляет дайджест сообщения buffer в соответствии с настраиваемым алгоритмом дайджеста сообщения за один вызов.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L11103):**

  ```lm2
  crypto\mbedtls\mbedtls_md(input_md_info input_input input_ilen input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L318) · [md.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c3918559f4ddfa8f).

- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17285)

  Эта function клонирует состояние context дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_MD_FEATURE_UNAVAILABLE, если оба context не используют один и тот же механизм. Этого можно избежать, переместив вызов psa_crypto_init() перед первым вызовом mbedtls_md_setup().

  **Форма вызова [`mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17285):**

  ```lm2
  crypto\mbedtls\mbedtls_md_clone(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L199) · [md.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e900febdba2aac9).

- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L11120)

  Эта function вычисляет результат контрольной суммы дайджеста сообщения для содержимого предоставленного файла.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_FILE_IO_ERROR при ошибке ввода-вывода при доступе к файлу, указанному `path.`.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA, если `md_info` был NULL.

  **Форма вызова [`mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L11120):**

  ```lm2
  crypto\mbedtls\mbedtls_md_file(input_md_info input_path input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L389) · [md.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_019bd87bfba84611).

- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17365)

  Эта function завершает операцию дайджеста и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17365):**

  ```lm2
  crypto\mbedtls\mbedtls_md_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L297) · [md.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2421f501f242ae0e).

- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L21412)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L21412):**

  ```lm2
  crypto\mbedtls\mbedtls_md_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L161) · [md.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_934cceda0091a734).

- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L9394)

  Эта function возвращает имя дайджеста сообщения для заданной информационной structure дайджеста сообщения.

  **Результат:** Имя дайджеста сообщения.

  **Форма вызова [`mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L9394):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_name(input_md_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L364) · [md.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b0e70bda7841c6c).

- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L9405)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L9405):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size(input_md_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L226) · [md.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4febc6afb8366bc4).

- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9908)

  Эта function дает размер дайджеста сообщения, связанный с type дайджеста сообщения.

  **Результат:** Размер вывода дайджеста сообщения в byte или 0, если type дайджеста сообщения неизвестен.

  **Форма вызова [`mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9908):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size_from_type(input_md_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L237) · [md.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3526697e9aa236d2).

- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L9416)

  Эта function извлекает type дайджеста сообщения из информационной structure дайджеста сообщения.

  **Результат:** type дайджеста сообщения.

  **Форма вызова [`mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L9416):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_type(input_md_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L251) · [md.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f53116bade0c7f97).

- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L9382)

  Эта function возвращает информацию о дайджесте сообщения из заданного context.

  **Результат:** Информация дайджеста сообщения, связанная с `ctx.`
  `NULL` , если `ctx`: `NULL.`.

  **Форма вызова [`mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L9382):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_ctx(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L375) · [md.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d8d94da08f2801f0).

- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9108)

  Эта function возвращает информацию о дайджесте сообщения, связанную с данным именем дайджеста.

  **Результат:** Информация о дайджесте сообщения, связанная с `md_name.`
  NULL , если соответствующая информация о дайджесте сообщения не найдена.

  **Форма вызова [`mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9108):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_string(input_md_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L353) · [md.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7c435961b900b46).

- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9897)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9897):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_type(input_md_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L140) · [md.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0075fb115fb5cc43).

- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L21418)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L21418):**

  ```lm2
  crypto\mbedtls\mbedtls_md_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L151) · [md.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_636b128c08ddfed9).

- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L20619)

  Эта function возвращает список дайджестов, поддерживаемых общим модулем дайджеста.

  **Результат:** Статически выделенный array дайджестов. Каждый элемент в возвращаемом списке представляет собой integer, принадлежащее перечислению дайджеста сообщения #mbedtls_md_type_t.
  Последняя запись — 0.

  **Форма вызова [`mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L20619):**

  ```lm2
  crypto\mbedtls\mbedtls_md_list()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [md.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L340) · [md.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d052f623c320b3f).

- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9919)

  Эта function возвращает идентификатор алгоритма PSA, связанный с данным type дайджеста.

  **Результат:** Идентификатор алгоритма PSA, связанный с `md_type`, независимо от того, поддерживается он или нет.

  **Форма вызова [`mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9919):**

  ```lm2
  crypto\mbedtls\mbedtls_md_psa_alg_from_type(input_md_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_util.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L106) · [psa_util.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5439f7bf1522f2cd).

- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L17269)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L17269):**

  ```lm2
  crypto\mbedtls\mbedtls_md_setup(input_ctx input_md_info input_hmac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L177) · [md.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6a5ed46942b97c49).

- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21402)

  Эта function запускает вычисление дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21402):**

  ```lm2
  crypto\mbedtls\mbedtls_md_starts(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L262) · [md.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00245f351c88900d).

- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L10010)

  Эта function возвращает заданный type дайджеста, связанный с идентификатором алгоритма PSA.

  **Результат:** type MD, связанный с `psa_alg`, независимо от того, поддерживается он или нет.

  **Форма вызова [`mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L10010):**

  ```lm2
  crypto\mbedtls\mbedtls_md_type_from_psa_alg(input_psa_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [psa_util.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L126) · [psa_util.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f76792e9abcce007).

- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17310)

  Эта function передает input buffer в текущие вычисления дайджеста сообщения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA при сбое проверки parameter.

  **Форма вызова [`mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17310):**

  ```lm2
  crypto\mbedtls\mbedtls_md_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L278) · [md.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f1433d950cf3449).

- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L12016)

  Выход = RIPEMD-160( input buffer)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L12016):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160(input_input input_ilen input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.c:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L370) · [ripemd160.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d092b325eaa8d1b).

- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18408)

  Клонировать (состояние) context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18408):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_clone(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L55) · [ripemd160.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9a20283a3565c8d).

- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18452)

  RIPEMD-160 финальный дайджест

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18452):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L86) · [ripemd160.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee0abe73fa8af672).

- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L21599)

  Очистить context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L21599):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L48) · [ripemd160.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_87b47935e48c4321).

- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L21605)

  Инициализировать context RIPEMD-160

  **Форма вызова [`mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L21605):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L8) · [ripemd160.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d2f953e9a54d93e1).

- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10245)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10245):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L443) · [ripemd160.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_58d28472cbd6864e).

- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21590)

  RIPEMD-160  Настройка context

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21590):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_starts(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L64) · [ripemd160.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1c1ba001f42cc30f).

- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L18424)

  RIPEMD-160 buffer процесса

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L18424):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ripemd160.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L73) · [ripemd160.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0149aca2a0c79e4d).

- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L9999)

  Проверьте, способен ли PSA обрабатывать указанный алгоритм хеширования.

  **Результат:** 1, если PSA может обрабатывать `hash_alg`, 0 , в противном случае.

  **Форма вызова [`psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L9999):**

  ```lm2
  crypto\mbedtls\psa_can_do_hash(input_hash_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_extra.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L766) · [crypto_extra.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc6d82ccbdc14de7).

- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21757)

  Прервать хеш-операцию.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21757):**

  ```lm2
  crypto\mbedtls\psa_hash_abort(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1121) · [crypto.h:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1146)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9702a6908145c2a5).

- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L11631)

  Клонировать хеш-операцию.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE Состояние `source_operation` недопустимо (оно должно быть активно), либо состояние `target_operation` недопустимо (оно должно быть неактивно), либо библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L11631):**

  ```lm2
  crypto\mbedtls\psa_hash_clone(input_source_operation input_target_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1148) · [crypto.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8e3aed226ba5b25).

- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L13697)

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
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L13697):**

  ```lm2
  crypto\mbedtls\psa_hash_compare(input_alg input_input input_input_length input_hash input_hash_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L882) · [crypto.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee3e5344a7eb90cc).

- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13725)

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
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13725):**

  ```lm2
  crypto\mbedtls\psa_hash_compute(input_alg input_input input_input_length input_hash input_hash_size input_hash_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L844) · [crypto.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L875)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c525885a58630df9).

- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19663)

  Завершить вычисление хеша сообщения.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `hash` слишком мал. Вы можете определить достаточный размер buffer, вызвав #PSA_HASH_LENGTH(`alg`)
  , где `alg` — это вычисляемый алгоритм хэширования.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19663):**

  ```lm2
  crypto\mbedtls\psa_hash_finish(input_operation input_hash input_hash_size input_hash_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1034) · [crypto.h:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8f2d29dde693ab5).

- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20701)

  Возвращает начальное значение для object хэш-операции.

  **Форма вызова [`psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20701):**

  ```lm2
  crypto\mbedtls\psa_hash_operation_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L952) · [crypto.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3256e59710e9a325).

- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19638)

  Настройте многочастную хэш-операцию.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19638):**

  ```lm2
  crypto\mbedtls\psa_hash_setup(input_operation input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L956) · [crypto.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7b09c6411c0f6635).

- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L19617)

  Добавьте фрагмент сообщения в составную операцию хеширования.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L19617):**

  ```lm2
  crypto\mbedtls\psa_hash_update(input_operation input_input input_input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1007) · [crypto.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9cad265ab36544c).

- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19598)

  Завершите вычисление хеша сообщения и сравните его с ожидаемым значением.

  **Результат:** #PSA_SUCCESS Ожидаемый хэш идентичен фактическому хешу сообщения.
  #PSA_ERROR_INVALID_SIGNATURE Хэш сообщения был успешно вычислен, но он отличается от ожидаемого.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19598):**

  ```lm2
  crypto\mbedtls\psa_hash_verify(input_operation input_hash input_hash_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1081) · [crypto.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9f77cb9a0e6312e).

### SHA-2

SHA-256 и SHA-512 имеют отдельные состояния и размеры результата; update принимает очередную часть входа.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | Состояние выбранного SHA-2; clone копирует промежуточное вычисление. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update читает очередные байты; `internal_process` получает полный блок: 64 байта для SHA-256, 128 для SHA-512. |
| `is224`, `is384`, `output`, `out` | `is224` выбирает SHA-224 вместо SHA-256, `is384` — SHA-384 вместо SHA-512. Используйте выходной буфер по контракту функции: SHA-256 API объявляет 32 байта, SHA-512 API — 64. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L2879)

  **Форма вызова [`crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L2879):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256(input_out input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L38) · [hash_sha256_cp.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_95f857204b37b4fc).

- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6820)

  **Форма вызова [`crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6820):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha256.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b69266aa468fc95e).

- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5381)

  **Форма вызова [`crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5381):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L52) · [hash_sha256_cp.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ea5d2941a3f7f43c).

- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7910)

  **Форма вызова [`crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7910):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L42) · [hash_sha256_cp.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f366ff213529d8d2).

- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6825)

  **Форма вызова [`crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6825):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha256.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0f0c8c4409573354).

- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5369)

  **Форма вызова [`crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5369):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha256.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L46) · [hash_sha256_cp.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_df6c8df17efedd20).

- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L2900)

  **Форма вызова [`crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L2900):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512(input_out input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha512.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L38) · [hash_sha512_cp.c:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e9838d728a64b785).

- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6850)

  **Форма вызова [`crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6850):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha512.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f051f5c2bcd74c8).

- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5459)

  **Форма вызова [`crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5459):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L52) · [hash_sha512_cp.c:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e1756a23d8a7cec).

- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7940)

  **Форма вызова [`crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7940):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L42) · [hash_sha512_cp.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ef79d7b64756e47).

- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6855)

  **Форма вызова [`crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6855):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha512.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_470548968e84e85f).

- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5447)

  **Форма вызова [`crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5447):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha512.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L46) · [hash_sha512_cp.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_92a09b6955b1f336).

- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19017)

  Эта function обрабатывает один блок данных в рамках текущего вычисления SHA-256 . Эта function предназначена только для внутреннего использования.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19017):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha256_process(input_ctx input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L130) · [sha256.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b109b89716dca82).

- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19170)

  Эта function обрабатывает один блок данных в рамках текущего вычисления SHA-512 . Эта function предназначена только для внутреннего использования.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19170):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha512_process(input_ctx input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L131) · [sha512.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_63412c52608a7fb8).

- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10266)

  Процедура проверки SHA-224 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10266):**

  ```lm2
  crypto\mbedtls\mbedtls_sha224_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L175) · [sha256.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5dd34d33c707ffd6).

- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L12046)

  Эта function вычисляет контрольную сумму SHA-224  или SHA-256  buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L12046):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256(input_input input_ilen input_output input_is224)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L773) · [sha256.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0fcc607dc4263d4b).

- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19001)

  Эта function клонирует состояние context SHA-256 .

  **Форма вызова [`mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19001):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_clone(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L71) · [sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2274a9642a496a8c).

- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19051)

  Эта function завершает операцию SHA-256  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19051):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.c:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L700) · [sha256.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d4142611c0895ad).

- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L21672)

  Эта function очищает context SHA-256 .

  **Форма вызова [`mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L21672):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L62) · [sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2fcfc72f538e5198).

- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L21678)

  Эта function инициализирует context SHA-256 .

  **Форма вызова [`mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L21678):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L55) · [sha256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b9b17265614d21da).

- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10273)

  Процедура проверки SHA-256 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10273):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L185) · [sha256.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_671e6b335ea324ec).

- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19065)

  Эта function запускает вычисление контрольной суммы SHA-224  или SHA-256 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19065):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_starts(input_ctx input_is224)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L248) · [sha256.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9528e6a9b53078c9).

- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19035)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-256 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19035):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha256.c:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L645) · [sha256.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_252c9b4fe3fc997a).

- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10280)

  Процедура проверки SHA-384 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10280):**

  ```lm2
  crypto\mbedtls\mbedtls_sha384_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L183) · [sha512.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_19264019035f4ed4).

- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L12065)

  Эта function вычисляет контрольную сумму SHA-512  или SHA-384  buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L12065):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512(input_input input_ilen input_output input_is384)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.c:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L887) · [sha512.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e82c281c56f24056).

- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19136)

  Эта function клонирует состояние context SHA-512 .

  **Форма вызова [`mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19136):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_clone(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L72) · [sha512.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29a57fccb8d68573).

- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19186)

  Эта function завершает операцию SHA-512  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19186):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L814) · [sha512.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e879c12e86f44bf9).

- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L21706)

  Эта function очищает context SHA-512 .

  **Форма вызова [`mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L21706):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L62) · [sha512.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_942c99ffd8d82af5).

- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L21712)

  Эта function инициализирует context SHA-512 .

  **Форма вызова [`mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L21712):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L54) · [sha512.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ba318841d87ad5b).

- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10294)

  Процедура проверки SHA-512 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10294):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L193) · [sha512.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00a4474fdd7edfe7).

- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19200)

  Эта function запускает вычисление контрольной суммы SHA-384  или SHA-512 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19200):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_starts(input_ctx input_is384)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L244) · [sha512.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7df63bd0dea8397c).

- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19154)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-512 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19154):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha512.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L760) · [sha512.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_08fcf015cbce99be).

### SHA-3 и Keccak

Семейство включает операции над состоянием Keccak и функции получения результата на его основе.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | `state` хранит SHA-3; Mbed TLS `id` выбирает его размер, clone копирует состояние из `src` в `dst`. |
| `input`, `ilen`, `in`, `inlen` | Байты сообщения и их длина. |
| `output`, `olen`, `out` | Выходной буфер принимает hash выбранного размера. Libsodium SHA3-256/512 записывает 32/64 байта; Mbed TLS получает ёмкость `olen`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L2886)

  **Форма вызова [`crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L2886):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256(input_out input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L28) · [hash_sha3.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d57bb3043ad5fbe9).

- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6830)

  **Форма вызова [`crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6830):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha3.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1170f6d3d2021fea).

- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5407)

  **Форма вызова [`crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5407):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L42) · [hash_sha3.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_89104bc4c8b0a7df).

- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7920)

  **Форма вызова [`crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7920):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L32) · [hash_sha3.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_086b121892e32ee7).

- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6835)

  **Форма вызова [`crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6835):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha3.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a69894b7b3632f56).

- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5395)

  **Форма вызова [`crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5395):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L36) · [hash_sha3.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30b164620f72ae91).

- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L2893)

  **Форма вызова [`crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L2893):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512(input_out input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L58) · [hash_sha3.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0407636f120105f4).

- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6840)

  **Форма вызова [`crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6840):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha3.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_22023f12c73f53f4).

- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5433)

  **Форма вызова [`crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5433):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_final(input_state input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L72) · [hash_sha3.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5a0870bf61a990a1).

- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7930)

  **Форма вызова [`crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7930):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L62) · [hash_sha3.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3305ed985fa3d92e).

- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6845)

  **Форма вызова [`crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6845):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_hash_sha3.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8061f4dab2a138a5).

- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5421)

  **Форма вызова [`crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5421):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_hash_sha3.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L66) · [hash_sha3.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_868943eed543030f).

- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L13096)

  Эта function вычисляет контрольную сумму SHA-3  buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L13096):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3(input_id input_input input_ilen input_output input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha3.c#L376) · [sha3.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c8b59f7c02b51b1f).

- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19077)

  Эта function клонирует состояние context SHA-3 .

  **Форма вызова [`mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19077):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_clone(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L74) · [sha3.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_043a04733372503d).

- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19124)

  Эта function завершает операцию SHA-3  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19124):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_finish(input_ctx input_output input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L112) · [sha3.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_319fda030e26ba0d).

- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L21689)

  Эта function очищает context SHA-3 .

  **Форма вызова [`mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L21689):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L65) · [sha3.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8723cc5d636245dc).

- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L21695)

  Эта function инициализирует context SHA-3 .

  **Форма вызова [`mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L21695):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L58) · [sha3.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b1cac73fbd9b2ed5).

- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10287)

  Процедура проверки алгоритмов, реализуемых этим модулем: SHA3-224, SHA3-256, SHA3-384, SHA3-512..

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10287):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L159) · [sha3.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46a868fa94a5b351).

- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19107)

  Эта function запускает вычисление контрольной суммы SHA-3 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19107):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_starts(input_ctx input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha3.c#L267) · [sha3.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0666b050cd298d42).

- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19093)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-3 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19093):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha3.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha3.c#L299) · [sha3.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d6cdb7ecbb4cd655).

### Короткие хеши с ключом

Эти функции вычисляют короткий результат с заданным ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `inlen` | Входные байты сообщения и их количество. |
| `k` | 16-байтовый ключ SipHash; keygen заполняет его новым значением. |
| `out` | SipHash-2-4 записывает 8 байтов, SipHash-x-2-4 — 16. Запросы байты/keybytes возвращают размеры выбранного семейства. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L3714)

  **Форма вызова [`crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L3714):**

  ```lm2
  crypto\libsodium\crypto_shorthash(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_shorthash.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1382e5ff597851f8).

- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7582)

  **Форма вызова [`crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7582):**

  ```lm2
  crypto\libsodium\crypto_shorthash_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_shorthash.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_adbf3548fef99c63).

- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7587)

  **Форма вызова [`crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7587):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_shorthash.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_401e4b237c1345b7).

- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2100)

  **Форма вызова [`crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2100):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keygen(input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_shorthash.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_94ae35f17f5baa62).

- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6135)

  **Форма вызова [`crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6135):**

  ```lm2
  crypto\libsodium\crypto_shorthash_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_shorthash.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_183f7e2526bf8917).

- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L3722)

  **Форма вызова [`crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L3722):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_shorthash_siphash24.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4bb7ee347a69aeee).

- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7593)

  -- 64-битовый вывод --

  **Форма вызова [`crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7593):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_shorthash_siphash24.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L14) · [crypto_shorthash_siphash24.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_22acf1124dc20a15).

- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7598)

  **Форма вызова [`crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7598):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_shorthash_siphash24.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ed5a34d677bc745e).

- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L3730)

  **Форма вызова [`crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L3730):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24(input_out input_in input_inlen input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_shorthash_siphash24.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b01501328ec63eb3).

- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7604)

  -- 128-битовый вывод --

  **Форма вызова [`crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7604):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_shorthash_siphash24.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L30) · [crypto_shorthash_siphash24.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_61db3ef0fcc848b9).

- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7609)

  **Форма вызова [`crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7609):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_keybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_shorthash_siphash24.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ab59f782e415a476).

### SHAKE и расширяемый выход

Длина получаемого выхода задаётся потребителем поддерживающей это функции.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `domain` | `state` хранит SHAKE/TurboSHAKE; init_with_domain выбирает байт разделения доменов для этого вычисления. |
| `in`, `inlen` | Update добавляет `inlen` входных байтов до перехода к squeeze. |
| `out`, `outlen` | Squeeze записывает `outlen` байтов; последующие squeeze продолжают тот же выходной поток. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L4538)

  **Форма вызова [`crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L4538):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128(input_out input_outlen input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake128.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_93a836c5988702f1).

- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7811)

  **Форма вызова [`crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7811):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_blockbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_shake128.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e644f993f2530e0d).

- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6173)

  **Форма вызова [`crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6173):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_domain_standard()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_shake128.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_79ea91219824f03f).

- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L7979)

  **Форма вызова [`crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L7979):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fa465ecf37413e94).

- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5817)

  **Форма вызова [`crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5817):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init_with_domain(input_state input_domain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake128.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_57982193ec5716dd).

- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5805)

  **Форма вызова [`crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5805):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_squeeze(input_state input_out input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake128.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5ff996e491230b8c).

- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7816)

  **Форма вызова [`crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7816):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_shake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56c9e7bf4e8f431d).

- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5791)

  **Форма вызова [`crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5791):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake128.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b66edf1330c0f2f).

- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L4547)

  Одноразовый API

  **Форма вызова [`crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L4547):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256(input_out input_outlen input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake256.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L27) · [crypto_xof_shake256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3783f8d2f82e4bd6).

- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7821)

  **Форма вызова [`crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7821):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_blockbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_shake256.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2e97c50700611d79).

- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6178)

  **Форма вызова [`crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6178):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_domain_standard()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_shake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a259f870aec4a94).

- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7990)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7990):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L32) · [crypto_xof_shake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8264828249d86d9f).

- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5858)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5858):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init_with_domain(input_state input_domain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L36) · [crypto_xof_shake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a5d959876c1caa51).

- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5845)

  **Форма вызова [`crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5845):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_squeeze(input_state input_out input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30de41b83d1de438).

- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7826)

  **Форма вызова [`crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7826):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_shake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6ecc471b820c0130).

- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5831)

  **Форма вызова [`crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5831):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_shake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_21a66c96a811a4b6).

- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L4556)

  Одноразовый API

  **Форма вызова [`crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L4556):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128(input_out input_outlen input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake128.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L27) · [crypto_xof_turboshake128.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e908d5477c3661cf).

- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7831)

  **Форма вызова [`crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7831):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_blockbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_turboshake128.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f41998f4f8ab1c89).

- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6183)

  **Форма вызова [`crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6183):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_domain_standard()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_turboshake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4f3184d46e464c7f).

- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8001)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8001):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake128.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L32) · [crypto_xof_turboshake128.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_326fdb0e88f76312).

- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5899)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5899):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init_with_domain(input_state input_domain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L36) · [crypto_xof_turboshake128.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8d21f64eb02fb234).

- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5886)

  **Форма вызова [`crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5886):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_squeeze(input_state input_out input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake128.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d273fac014618487).

- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7836)

  **Форма вызова [`crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7836):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_turboshake128.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a60dc5e9a26c7a50).

- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5872)

  **Форма вызова [`crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5872):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake128.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7507491dfbbd387e).

- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L4565)

  Одноразовый API

  **Форма вызова [`crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L4565):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256(input_out input_outlen input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake256.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L27) · [crypto_xof_turboshake256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_38fe4972efe96d07).

- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7841)

  **Форма вызова [`crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7841):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_blockbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_turboshake256.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b0ddad6d96311bc2).

- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6188)

  **Форма вызова [`crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6188):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_domain_standard()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_turboshake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bd0eb82f2ac1d396).

- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8012)

  Потоковая передача API со стандартным доменом

  **Форма вызова [`crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8012):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L32) · [crypto_xof_turboshake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6fcaf065b23f19f7).

- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5940)

  Потоковая передача API с личным доменом

  **Форма вызова [`crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5940):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init_with_domain(input_state input_domain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L36) · [crypto_xof_turboshake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_51dde345cd220eb3).

- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5927)

  **Форма вызова [`crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5927):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_squeeze(input_state input_out input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_848f1f02a905bfeb).

- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7846)

  **Форма вызова [`crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7846):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_xof_turboshake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_507d295a6f5a4429).

- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5913)

  **Форма вызова [`crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5913):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_update(input_state input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_xof_turboshake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_91153fc25fc102bc).

### MD2, MD4 и MD5

Для каждого алгоритма предусмотрены своё состояние, обработка частей и получение результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 16 байтов результата MD5; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17237)

  MD5 Блок данных процесса (только для внутреннего использования)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17237):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_md5_process(input_ctx input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L136) · [md5.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6079a66a6ea08f46).

- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L12081)

  Выход = MD5 (input buffer)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L12081):**

  ```lm2
  crypto\mbedtls\mbedtls_md5(input_input input_ilen input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.c:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/md5.c#L314) · [md5.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_efb58874df2e76df).

- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17207)

  Клонировать (состояние) context MD5

  **Форма вызова [`mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17207):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_clone(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L74) · [md5.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_96ea8b7e6cea2255).

- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17251)

  MD5 окончательный дайджест

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17251):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L120) · [md5.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b0f459c60e80d0d).

- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L21377)

  Очистить context MD5

  **Форма вызова [`mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L21377):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L62) · [md5.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_872e82c1c56e0736).

- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L21383)

  Инициализировать context MD5

  **Форма вызова [`mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L21383):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/md5.c#L7) · [md5.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3f220489cb0b085a).

- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10203)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10203):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/md5.c#L382) · [md5.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc4c752f7b206c5b).

- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21368)

  MD5 Настройка context

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21368):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_starts(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L88) · [md5.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4d735a695f10ed0d).

- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17223)

  MD5 buffer процесса

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17223):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [md5.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L102) · [md5.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f6189ff8a94e6782).

### SHA-1

Однократная и потоковая формы дают результат одного выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 20 байтов результата SHA-1; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L18974)

  SHA-1  Блок данных процесса (только для внутреннего использования).

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L18974):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha1_process(input_ctx input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L153) · [sha1.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7a49e2983da107b).

- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L12026)

  Эта function вычисляет контрольную сумму SHA-1  buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L12026):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1(input_input input_ilen input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L351) · [sha1.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6397ebecfa78b385).

- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18942)

  Эта function клонирует состояние context SHA-1 .

  **Форма вызова [`mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18942):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_clone(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L84) · [sha1.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a989ca8767eb8772).

- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18989)

  Эта function завершает операцию SHA-1  и записывает результат в output buffer.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18989):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_finish(input_ctx input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L288) · [sha1.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_522831cbcb0b2f6d).

- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L21655)

  Эта function очищает context SHA-1 .

  **Форма вызова [`mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L21655):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L69) · [sha1.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8eb3406876532b8b).

- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L21661)

  Эта function инициализирует context SHA-1 .

  **Форма вызова [`mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L21661):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L7) · [sha1.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_551bf28c8ae056f1).

- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10259)

  Процедура проверки SHA-1 .

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10259):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L406) · [sha1.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bbefdb203fce0d67).

- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21645)

  Эта function запускает вычисление контрольной суммы SHA-1 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21645):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_starts(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L47) · [sha1.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_319b4dd7342d3601).

- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L18959)

  Эта function передает input buffer в текущий расчет контрольной суммы SHA-1 .

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L18959):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_update(input_ctx input_input input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sha1.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L235) · [sha1.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b7eb1f9c9f214f2).

### Перестановка Keccak

Операции инициализируют состояние, применяют перестановку и читают или изменяют его байты.

| Аргументы | Назначение и применение |
| --- | --- |
| `state` | Состояние Keccak-f[1600] содержит 25 слов по 64 бита; permutation обновляет его на месте. |
| `bytes`, `offset`, `length` | Inject XOR-добавляет входные байты в состояние, extract читает байты из него. `offset` и `length` выбирают байтовый участок состояния. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2397)

  **Форма вызова [`crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2397):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_extract_bytes(input_state input_bytes input_offset input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_core_keccak1600.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fd746443603983d8).

- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L7890)

  **Форма вызова [`crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L7890):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_core_keccak1600.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_807fd9887812d7b3).

- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L7895)

  **Форма вызова [`crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L7895):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_12(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_core_keccak1600.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_77de5e3beb292894).

- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L7900)

  **Форма вызова [`crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L7900):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_24(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_core_keccak1600.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d2fba2af27313a62).

- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6650)

  **Форма вызова [`crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6650):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crypto_core_keccak1600.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6146eb8bcf25c1c2).

- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5247)

  **Форма вызова [`crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5247):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_xor_bytes(input_state input_bytes input_offset input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [crypto_core_keccak1600.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f97ea33bfc7bf0d5).

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
