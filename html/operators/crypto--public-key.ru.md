# Асимметричное шифрование и ключи

Асимметричное шифрование и ключи — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Здесь собраны операции с открытым и закрытым ключами: подготовка ключевой пары, шифрование, расшифрование и связанные проверки. Для RSA режим padding и параметры хеша входят в выбор операции; для box отдельно задаются ключи сторон и nonce.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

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

- [`crypto\crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L2995)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box(c := input_c; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f7ea63dae2d65a18).

- [`crypto\crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2617)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_afternm(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_25341e770e5b0e77).

- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3188)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_beforenm(k := input_k; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cdf9fa6e3640be40).

- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6447)

  -- Precomputation interface --

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_beforenmbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L88) · [crypto_box.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96a8fd1c9797f2dc).

- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6452)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_boxzerobytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_90a67baf49fb8edb).

- [`crypto\crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3429)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_detached(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_84443439cbccdad9).

- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4135)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_detached_afternm(c := input_c; mac := input_mac; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ef569d53e6e290da).

- [`crypto\crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L3025)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_easy(c := input_c; m := input_m; mlen := input_mlen; n := input_n; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_61dfce327634c93c).

- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2644)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_easy_afternm(c := input_c; m := input_m; mlen := input_mlen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fb36dd3c87632f7d).

- [`crypto\crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L1837)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_keypair(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8880c0e4885b1f72).

- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6543)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_macbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5677616029ea101c).

- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6548)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_040b59364b040e34).

- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6553)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_noncebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_680d0db8ab601f4e).

- [`crypto\crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L3064)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_open(m := input_m; c := input_c; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ede653abf675cd3e).

- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2787)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_open_afternm(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e599498ea4abe2aa).

- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4388)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_open_detached(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_23c0782bfa09636a).

- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3154)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_open_detached_afternm(m := input_m; c := input_c; mac := input_mac; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d89f88b5f169fb6a).

- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L3074)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_open_easy(m := input_m; c := input_c; clen := input_clen; n := input_n; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1a2749c1c87cd27d).

- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2796)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_open_easy_afternm(m := input_m; c := input_c; clen := input_clen; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e72706bb6d951477).

- [`crypto\crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6065)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63329f1af3265a81).

- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6558)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96d992bdc4473110).

- [`crypto\crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L3651)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_seal(c := input_c; m := input_m; mlen := input_mlen; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4f90dc5fe63b38a0).

- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L2858)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_seal_open(m := input_m; c := input_c; clen := input_clen; pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e770a2403075e51c).

- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6564)

  -- Ephemeral SK interface --

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_sealbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L123) · [crypto_box.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_39d9f51ab3f8ce99).

- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6569)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d73c82280fd71d0d).

- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4429)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_box.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d9e73ef4971ef6e6).

- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6574)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_604567f425eeb66d).

- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6580)

  -- NaCl compatibility interface ; Requires padding --

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_box_zerobytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_box.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L140) · [crypto_box.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_box.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_91a7712d6e64cd44).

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

- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L11345)

  Tell if a context can do the operation given by type

  **Результат:** 1 if the context can do operations on the given type.
  0 if the context cannot do the operations on the given
  type. This is always the case for a context that has
  been initialized but not set up, or that has been
  cleared with mbedtls_pk_free().

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do(ctx := input_ctx; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L249) · [pk.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2b95ea5e89daa5c9).

- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L11366)

  Tell if context can do the operation given by PSA algorithm

  **Результат:** 1 if the context can do operations on the given type.
  0 if the context cannot do the operations on the given
  type, for non-allowed algorithms and usage flags, or
  for a context that has been initialized but not set up
  or that has been cleared with mbedtls_pk_free().

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do_ext(ctx := input_ctx; alg := input_alg; usage := input_usage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L265) · [pk.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d49b80fdecf3b50f).

- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L11329)

  Check if a public-private pair of keys matches.

  **Результат:** `0` on success (keys were checked and match each other).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE if the keys could not
  be checked - in that case they may or may not match.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA if a context is invalid.
  Another non-zero value if the keys do not match.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_check_pair(pub := input_pub; prv := input_prv; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L985) · [pk.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8107234d0d1b37ec).

- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13548)

  Create a PK context starting from a key stored in PSA. This key: - must be exportable and - must be an RSA or EC key pair or public key (FFDH is not supported in PK).

  **Результат:** 0 on success.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA in case the provided input
  parameters are not correct.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_from_psa(key_id := input_key_id; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L654) · [pk.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93031c841a29fd03).

- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13556)

  Create a PK context for the public key of a PSA key.

  **Результат:** 0 on success.
  MBEDTLS_ERR_PK_BAD_INPUT_DATA in case the provided input
  parameters are not correct.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_public_from_psa(key_id := input_key_id; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L690) · [pk.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L721)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d04346454d8f90b).

- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L11407)

  Export debug information

  **Результат:** 0 on success or MBEDTLS_ERR_PK_BAD_INPUT_DATA

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_debug(ctx := input_ctx; items := input_items)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1004) · [pk.h:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec512e73bd701ac8).

- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18123)

  Decrypt message (including padding if relevant).

  **Результат:** 0 on success, or a specific error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_decrypt(ctx := input_ctx; input := input_input; ilen := input_ilen; output := input_output; olen := input_olen; osize := input_osize; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L930) · [pk.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d8ffe3657dabed3).

- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L9475)

  Quick access to an EC context inside a PK context.

  **Результат:** The internal EC context held by the PK context, or NULL.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_ec(pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1056) · [pk.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d08ecb10caa4cdd2).

- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18137)

  Encrypt message (including padding if relevant).

  **Результат:** 0 on success, or a specific error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_encrypt(ctx := input_ctx; input := input_input; ilen := input_ilen; output := input_output; olen := input_olen; osize := input_osize; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L959) · [pk.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d9cf6c8f299b4cf).

- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L21490)

  Free the components of a #mbedtls_pk_context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L81) · [pk.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a5ab55270d7d5500).

- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L9520)

  Get the size in bits of the underlying key

  **Результат:** Key size in bits, or 0 on error

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_bitlen(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1547) · [pk.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f35c66358fa8b2fe).

- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L9527)

  Get the length in bytes of the underlying key

  **Результат:** Key length in bytes, or 0 on error

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_len(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L435) · [pk.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c98c202987af0aa).

- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L9498)

  Access the type name

  **Результат:** Type name on success, or "invalid PK"

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_name(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1578) · [pk.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_31bfe5f6d6318b19).

- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L11393)

  Determine valid PSA attributes that can be used to import a key into PSA.

  **Результат:** 0 on success.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH if `pk` does not contain
  a key of the type identified in `attributes.`
  Another error code on other failures.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_psa_attributes(pk := input_pk; usage := input_usage; attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L494) · [pk.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a50e63960ac5933d).

- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L9509)

  Get the key type

  **Результат:** Type on success.
  #MBEDTLS_PK_NONE for a context that has not been set up.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_type(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1590) · [pk.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6fa96dfead3d1562).

- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L11309)

  Import a key into the PSA key store.

  **Результат:** 0 on success.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH if `pk` does not contain
  a key of the type identified in `attributes.`
  Another error code on other failures.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_import_into_psa(pk := input_pk; attributes := input_attributes; key_id := input_key_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L607) · [pk.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da3f0c10419d964a).

- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9931)

  Return information associated with the given PK type

  **Результат:** The PK info associated with the type or NULL if not found.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_info_from_type(pk_type := input_pk_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L132) · [pk.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bf6c4de3bd09274a).

- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L21496)

  Initialize a #mbedtls_pk_context (as NONE).

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L63) · [pk.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8546f429adf56f98).

- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L18097)

  Parse a private key in PEM or DER format

  **Результат:** 0 if successful, or a specific PK or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_key(ctx := input_ctx; key := input_key; keylen := input_keylen; pwd := input_pwd; pwdlen := input_pwdlen; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1082) · [pk.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7a609588ee961337).

- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18006)

  Load and parse a private key

  **Результат:** 0 if successful, or a specific PK or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_keyfile(ctx := input_ctx; path := input_path; password := input_password; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1155) · [pk.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_254dfd4c6ae848c3).

- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L18069)

  Parse a public key in PEM or DER format

  **Результат:** 0 if successful, or a specific PK or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_key(ctx := input_ctx; key := input_key; keylen := input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkparse.c:1177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkparse.c#L1177) · [pk.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a641d8fd4ac8cb84).

- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18020)

  Load and parse a public key

  **Результат:** 0 if successful, or a specific PK or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_keyfile(ctx := input_ctx; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1186) · [pk.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_32125b301ff6ecb8).

- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L12776)

  Parse a SubjectPublicKeyInfo DER structure

  **Результат:** 0 if successful, or a specific PK error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_subpubkey(p := input_p; end := input_end; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkparse.c:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkparse.c#L512) · [pk.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_308de695d08b630d).

- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L21507)

  Free the components of a restart context

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L337) · [pk.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25cdef416491fad8).

- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L21513)

  Initialize a restart context

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L329) · [pk.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c58c82c36ba84d1c).

- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18035)

  Initialize a PK context with the information given and allocates the type-specific PK subcontext.

  **Результат:** 0 on success,
  MBEDTLS_ERR_PK_BAD_INPUT_DATA on invalid input,
  MBEDTLS_ERR_PK_ALLOC_FAILED on allocation failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup(ctx := input_ctx; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L158) · [pk.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d64be4ff96709c0).

- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L18051)

  Initialize a PK context to wrap a PSA key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA on invalid input (context already
  used, invalid key identifier).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE if the key is not an ECC or
  RSA key pair.
  #MBEDTLS_ERR_PK_ALLOC_FAILED on allocation failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_opaque(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L178) · [pk.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_32b3db19a789645c).

- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18195)

  Verify signature (including padding if relevant).

  **Результат:** 0 on success (signature is valid),
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH if there is a valid
  signature in `sig` but its length is less than `sig_len`,
  or a specific error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify(ctx := input_ctx; md_alg := input_md_alg; hash := input_hash; hash_len := input_hash_len; sig := input_sig; sig_len := input_sig_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1184) · [pk.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d6a590d7bdebf3f).

- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13025)

  Verify signature, with options. (Includes verification of the padding depending on type.)

  **Результат:** 0 on success (signature is valid),
  #MBEDTLS_ERR_PK_TYPE_MISMATCH if the PK context can't be
  used for this type of signatures,
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH if there is a valid
  signature in `sig` but its length is less than `sig_len`,
  or a specific error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_ext(type := input_type; options := input_options; ctx := input_ctx; md_alg := input_md_alg; hash := input_hash; hash_len := input_hash_len; sig := input_sig; sig_len := input_sig_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1195) · [pk.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_68472de8d1629442).

- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18220)

  Restartable version of `mbedtls_pk_verify`()

  **Результат:** See `mbedtls_pk_verify`(), or
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_restartable(ctx := input_ctx; md_alg := input_md_alg; hash := input_hash; hash_len := input_hash_len; sig := input_sig; sig_len := input_sig_len; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pk.c#L1134) · [pk.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_baf4c1f361578b5c).

- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L11259)

  Write a private key to a PKCS#1 or SEC1 DER structure Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  **Результат:** length of data written if successful, or a specific
  error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_der(ctx := input_ctx; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1207) · [pk.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9aea9817f8491cf2).

- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L11268)

  Write a private key to a PKCS#1 or SEC1 PEM string

  **Результат:** 0 if successful, or a specific error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_pem(ctx := input_ctx; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1250) · [pk.h:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ffb36a8de4eba15).

- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L12744)

  Write a subjectPublicKey to ASN.1 data Note: function works backwards in data buffer

  **Результат:** the length written or a negative error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey(p := input_p; start := input_start; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkwrite.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkwrite.c#L418) · [pk.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_525201d459a7171a).

- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L11278)

  Write a public key to a SubjectPublicKeyInfo DER structure Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  **Результат:** length of data written if successful, or a specific
  error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_der(ctx := input_ctx; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1222) · [pk.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9579e4bee48d51ff).

- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L11287)

  Write a public key to a PEM string

  **Результат:** 0 if successful, or a specific error code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_pem(ctx := input_ctx; buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1238) · [pk.h:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e6a89cc11152952a).

- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L21524)

  Unallocate all PKCS #7 data and zeroize the memory. It doesn't free `pkcs7` itself. This should be done by the caller.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_free(pkcs7 := input_pkcs7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs7.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkcs7.c#L758) · [pkcs7.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9489ce524b072228).

- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L21530)

  Initialize mbedtls_pkcs7 structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_init(pkcs7 := input_pkcs7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs7.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/pkcs7.c#L32) · [pkcs7.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7748819bca37d704).

- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L18322)

  Parse a single DER formatted PKCS #7 detached signature.

  **Результат:** The `mbedtls_pkcs7_type` of `buf`, if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_parse_der(pkcs7 := input_pkcs7; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs7.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L157) · [pkcs7.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8bec2419e34e334b).

- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13506)

  Decrypt a short message with a private key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small. You can
  determine a sufficient buffer size by calling
  #PSA_ASYMMETRIC_DECRYPT_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  where `key_type` and `key_bits` are the type and bit-size
  respectively of `key.`
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INVALID_PADDING \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_asymmetric_decrypt(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; salt := input_salt; salt_length := input_salt_length; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3136) · [crypto.h:3197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3af4f8f0e3a217f1).

- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13533)

  Encrypt a short message with a public key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small. You can
  determine a sufficient buffer size by calling
  #PSA_ASYMMETRIC_ENCRYPT_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  where `key_type` and `key_bits` are the type and bit-size
  respectively of `key.`
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_asymmetric_encrypt(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; salt := input_salt; salt_length := input_salt_length; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3075) · [crypto.h:3126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_22aaa933232a0d8c).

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

- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L9486)

  Quick access to an RSA context inside a PK context.

  **Результат:** The internal RSA context held by the PK context, or NULL.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_rsa(pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1034) · [pk.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L1044)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_29f715854c3614be).

- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L18270)

  Initialize an RSA-alt context

  **Результат:** 0 on success, or MBEDTLS_ERR_PK_BAD_INPUT_DATA if the
  context wasn't already initialized as RSA_ALT.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_rsa_alt(ctx := input_ctx; key := input_key; decrypt_func := input_decrypt_func; sign_func := input_sign_func; key_len_func := input_key_len_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pk.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L405) · [pk.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16f01f0b9033ed11).

- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L9539)

  This function checks if a context contains an RSA private key and perform basic consistency checks.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_privkey(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1177) · [rsa.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a45d9135d59c5d1).

- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L9591)

  This function checks a public-private RSA key pair.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pub_priv(pub := input_pub; prv := input_prv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1202) · [rsa.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90c8e067237fabc1).

- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L9546)

  This function checks if a context contains at least an RSA public key.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pubkey(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1155) · [rsa.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ae5dfbf4c871e606).

- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L21617)

  This function completes an RSA context from a set of imported core parameters.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA if the attempted derivations
  failed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_complete(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L275) · [rsa.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93e7a084d69c1bd9).

- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18488)

  This function copies the components of an RSA context.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory allocation failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_copy(dst := input_dst; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2825) · [rsa.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e9a421b92d72e9c).

- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L11489)

  This function exports the core parameters of an RSA key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED if exporting the
  requested parameters cannot be done due to missing
  functionality or because of security policies.
  A non-zero return code on any other failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export(ctx := input_ctx; N := input_N; P := input_P; Q := input_Q; D := input_D; E := input_E)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L309) · [rsa.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5dac373e97dafe62).

- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L11462)

  This function exports CRT parameters of a private RSA key.

  **Результат:** `0` on success.
  A non-zero error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_crt(ctx := input_ctx; DP := input_DP; DQ := input_DQ; QP := input_QP)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L910) · [rsa.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_19a011ef9d36d7fb).

- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L11444)

  This function exports core parameters of an RSA key in raw big-endian binary format.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED if exporting the
  requested parameters cannot be done due to missing
  functionality or because of security policies.
  A non-zero return code on any other failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_raw(ctx := input_ctx; N := input_N; N_len := input_N_len; P := input_P; P_len := input_P_len; Q := input_Q; Q_len := input_Q_len; D := input_D; D_len := input_D_len; E := input_E; E_len := input_E_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L353) · [rsa.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e61ac86364298276).

- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L21627)

  This function frees the components of an RSA key.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2865) · [rsa.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_784ab9f539691812).

- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L18930)

  This function generates an RSA keypair.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_gen_key(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; nbits := input_nbits; exponent := input_exponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L449) · [rsa.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11ee47934a25a9cb).

- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L9571)

  This function retrieves the length of the RSA modulus in bits.

  **Результат:** The length of the RSA modulus in bits.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_bitlen(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1021) · [rsa.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_521f27be886869e8).

- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L9578)

  This function retrieves the length of RSA modulus in Bytes.

  **Результат:** The length of the RSA modulus in Bytes.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_len(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1029) · [rsa.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9276a00f80261aff).

- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L9553)

  This function retrieves hash identifier of mbedtls_md_type_t type.

  **Результат:** Hash identifier of mbedtls_md_type_t type.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_md_alg(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1013) · [rsa.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c2705d6164da1f43).

- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L9560)

  This function retrieves padding mode of initialized RSA context.

  **Результат:** RSA padding mode.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_padding_mode(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1005) · [rsa.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_356b179b2b52438d).

- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L18474)

  This function imports a set of core parameters into an RSA context.

  **Результат:** `0` on success.
  A non-zero error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import(ctx := input_ctx; N := input_N; P := input_P; Q := input_Q; D := input_D; E := input_E)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L200) · [rsa.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_81502c84ee19c76a).

- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L18538)

  This function imports core RSA parameters, in raw big-endian binary format, into an RSA context.

  **Результат:** `0` on success.
  A non-zero error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import_raw(ctx := input_ctx; N := input_N; N_len := input_N_len; P := input_P; P_len := input_P_len; Q := input_Q; Q_len := input_Q_len; D := input_D; D_len := input_D_len; E := input_E; E_len := input_E_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L234) · [rsa.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2af0ca13be10bd65).

- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L21633)

  This function initializes an RSA context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L951) · [rsa.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfb6897d3b607f5e).

- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18854)

  This function performs an RSA operation, then removes the message padding.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_decrypt(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; olen := input_olen; input := input_input; output := input_output; output_max_len := input_output_max_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L690) · [rsa.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e1d7cac41c49078).

- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18894)

  This function adds the message padding, then performs an RSA operation.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_encrypt(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; ilen := input_ilen; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L598) · [rsa.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c1df8b61094a6245).

- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18593)

  This function performs a public RSA operation and checks the message digest.

  **Результат:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_verify(ctx := input_ctx; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2794) · [rsa.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8729aba5ad91c020).

- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L18724)

  This function performs an RSA private key operation.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_private(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L563) · [rsa.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e7eedb46d7479bd1).

- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L18506)

  This function performs an RSA public key operation.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_public(ctx := input_ctx; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:1221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L1221) · [rsa.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_65cd701baf36af32).

- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18702)

  This function performs a PKCS#1 v2.1 OAEP decryption operation (RSAES-OAEP-DECRYPT).

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_decrypt(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; label := input_label; label_len := input_label_len; olen := input_olen; input := input_input; output := input_output; output_max_len := input_output_max_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L781) · [rsa.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b930219bb984af6).

- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18671)

  This function performs a PKCS#1 v2.1 OAEP encryption operation (RSAES-OAEP-ENCRYPT).

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_encrypt(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; label := input_label; label_len := input_label_len; ilen := input_ilen; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L655) · [rsa.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L682)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51bc6bb25b0785c3).

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18870)

  This function performs a PKCS#1 v1.5 decryption operation (RSAES-PKCS1-v1_5-DECRYPT).

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_decrypt(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; olen := input_olen; input := input_input; output := input_output; output_max_len := input_output_max_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L735) · [rsa.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc88657cbdc693e1).

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18909)

  This function performs a PKCS#1 v1.5 encryption operation (RSAES-PKCS1-v1_5-ENCRYPT).

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_encrypt(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; ilen := input_ilen; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L628) · [rsa.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1631a6a5daef5f35).

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18608)

  This function performs a PKCS#1 v1.5 verification operation (RSASSA-PKCS1-v1_5-VERIFY).

  **Результат:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_verify(ctx := input_ctx; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:2727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2727) · [rsa.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c1bd5c95ff7248e6).

- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18623)

  This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).

  **Результат:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify(ctx := input_ctx; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:2699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2699) · [rsa.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1057)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e26e409df2eafab).

- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L18569)

  This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).

  **Результат:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify_ext(ctx := input_ctx; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; mgf1_hash_id := input_mgf1_hash_id; expected_salt_len := input_expected_salt_len; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:2582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2582) · [rsa.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d9a47b2ac7bc6a9d).

- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10252)

  The RSA checkup routine.

  **Результат:** `0` on success.
  `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L2969) · [rsa.h:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L1156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_aaf2e9530e115465).

- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L18641)

  This function sets padding for an already initialized RSA context.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_RSA_INVALID_PADDING failure:

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_set_padding(ctx := input_ctx; padding := input_padding; hash_id := input_hash_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [rsa.c:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/rsa.c#L969) · [rsa.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e03ff27511647862).

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
