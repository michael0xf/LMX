# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `hash`.

Хеш удобно использовать как короткий ключ для поиска и сравнения данных. Однократная форма обрабатывает готовый массив; потоковая инициализирует состояние, принимает части через update и выдаёт итог через final или digest. Варианты с seed включают это начальное значение в вычисление.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L413) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L524) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| xxHash | [Справка](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L579) | Быстрые некриптографические контрольные суммы для воспроизводимого хеширования явных диапазонов байтов. |

## Содержание

- [Потоковое вычисление хеша](#purpose-incremental)
- [Вычисление хеша](#purpose-hashes)
- [Представление и сравнение](#purpose-representation)

<a id="purpose-incremental"></a>
## Потоковое вычисление хеша

Инициализируйте состояние выбранного алгоритма, передавайте части через update и получите итог через final или digest.

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH32; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 32-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L2182)

  Copies one `XXH32_state_t` to another.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_copyState(dst_state := input_dst_state; src_state := input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:680](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L680) · [xxhash.h:688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f0ff099a1bef78b9).

- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2240)

  Allocates an `XXH32_state_t`.

  **Результат:** An allocated pointer of `XXH32_state_t` on success.
  `NULL` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xxhash.h:656](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L656) · [xxhash.h:666](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5f5baa759e6ce78c).

- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2270)

  Frees an `XXH32_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_freeState(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:667](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L667) · [xxhash.h:679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_07a17da11114e842).

- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2207)

  Sets up the initial accumulator state for XXH32().

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_initAccs(acc := input_acc; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3016](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3016) · [xxhash.h:3021](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3021)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2ee85297ab4566e6).

- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L2154)

  Resets an `XXH32_state_t` to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_reset(statePtr := input_statePtr; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:690](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L690) · [xxhash.h:706](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7ed9c99e4054dc25).

- [`hash\XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L2170)

  Consumes a block of `input` to an `XXH32_state_t`.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_update(statePtr := input_statePtr; input := input_input; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L708) · [xxhash.h:729](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L729)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_afd807ac54ad629a).

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Состояние потокового XXH3; reset начинает вычисление, update добавляет данные, copy читает источник и изменяет назначение. |
| `input`, `length`, `len` | Очередной входной диапазон и длина в байтах. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed` либо входной `secret` длиной не менее `XXH3_SECRET_SIZE_MIN` байт. После reset-with-`secret` его память сохраняют на всё время использования состояния. |
| `f_acc`, `f_scramble` | Функции накопления и перемешивания XXH3, выбирающие вычислительный вариант update. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L603)

  Resets an `XXH3_state_t` to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1462) · [xxhash.h:1480](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1480)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c295a4eb7bfa9f71).

- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L998)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  `secret` is referenced, it _must outlive_ the hash streaming session.
  Similar to one-shot API, `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`,
  and the quality of produced hash values depends on secret's entropy
  (secret's content should look like a bunch of random bytes).
  When in doubt about the randomness of a candidate `secret`,
  consider employing `XXH3_generateSecret()` instead (see below).

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecret(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1502](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1502) · [xxhash.h:1524](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1524)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_32669b2540cba4e5).

- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L922)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:2019](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2019) · [xxhash.h:2041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2041)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_beda811d0ec6b580).

- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L946)

  Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSeed(statePtr := input_statePtr; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1482](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1482) · [xxhash.h:1501](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1501)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c950430659a45a49).

- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L970)

  Consumes a block of `input` to an `XXH3_state_t`.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_update(statePtr := input_statePtr; input := input_input; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1526](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1526) · [xxhash.h:1547](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1547)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4eda636f720c2859).

- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L610)

  Resets an `XXH3_state_t` to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1250](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1250) · [xxhash.h:1269](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1269)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e1a146a1d437ea73).

- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1007)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecret(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1293](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1293) · [xxhash.h:1317](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1317)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9d193616e3617606).

- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L932)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:2001](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2001) · [xxhash.h:2015](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2015)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9ee0059ba486dbb0).

- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L954)

  Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSeed(statePtr := input_statePtr; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1271](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1271) · [xxhash.h:1291](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1291)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7275c9571c507885).

- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L979)

  Consumes a block of `input` to an `XXH3_state_t`.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_update(statePtr := input_statePtr; input := input_input; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1319](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1319) · [xxhash.h:1340](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9e4f9a416fc81057).

- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L904)

  Copies one `XXH3_state_t` to another.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_copyState(dst_state := input_dst_state; src_state := input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1240](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1240) · [xxhash.h:1248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1248)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4653973ef0bd52e4).

- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2248)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xxhash.h:1237](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1237)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1a9533d99101ec50).

- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2280)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_freeState(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1238](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1238)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_06463f115aee73fc).

- [`hash\XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L880)

  This function accepts f_acc and f_scramble as function pointers, making it possible to implement multiple variants with different acc & scramble stages. This is notably useful to implement multiple vector variants with different intrinsics.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_update(state := input_state; input := input_input; len := input_len; f_acc := input_f_acc; f_scramble := input_f_scramble)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6737](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6737) · [xxhash.h:6742](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6742)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7e40c7143c800e01).

- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1021)

  Both XXH3_64bits_update and XXH3_128bits_update use this routine.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_update_regular(state := input_state; input := input_input; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6821](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6821) · [xxhash.h:6825](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6825)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_91f925b5ad5e4c93).

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH64; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 64-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |
| `hash`, `ptr`, `len`, `align` | В `finalize` — частичный хеш, хвост входа, его длина в байтах и признак выравнивания памяти. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1075)

  Copies one `XXH64_state_t` to another.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_copyState(dst_state := input_dst_state; src_state := input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:946](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L946) · [xxhash.h:954](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f50f353f7d790d74).

- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2258)

  Allocates an `XXH64_state_t`.

  **Результат:** An allocated pointer of `XXH64_state_t` on success.
  `NULL` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xxhash.h:921](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L921) · [xxhash.h:931](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ad37dd8a3a733aff).

- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2093)

  Processes the last 0-31 bytes of `ptr.`

  **Результат:** The finalized hash

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_finalize(hash := input_hash; ptr := input_ptr; len := input_len; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3622](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3622) · [xxhash.h:3638](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3638)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6466829dba2afc95).

- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2292)

  Frees an `XXH64_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_freeState(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:933](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L933) · [xxhash.h:944](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L944)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c6cd13b317a9dea6).

- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2219)

  Sets up the initial accumulator state for XXH64().

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_initAccs(acc := input_acc; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3543](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3543) · [xxhash.h:3548](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3548)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7ed2d2c8ea97a947).

- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1047)

  Resets an `XXH64_state_t` to begin a new hash.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_reset(statePtr := input_statePtr; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:956](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L956) · [xxhash.h:972](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L972)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e70bc7022925e138).

- [`hash\XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1063)

  Consumes a block of `input` to an `XXH64_state_t`.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_update(statePtr := input_statePtr; input := input_input; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:974](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L974) · [xxhash.h:995](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_33d0039e2448633a).

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | Состояние MD4, MD5 или SHA-1: init подготавливает его, update добавляет очередную порцию, final завершает вычисление. |
| `input`, `inputLen` | Входные байты и их количество; SHA-1 `update_binary` читает их без преобразования кодировки. |
| `digest` | Выход хеша: 16 байт для MD4/MD5, 20 байт для SHA-1. |
| `xlate` | Подготовленное преобразование кодировки, связываемое с контекстом MD4. |

- [`hash\md4_final`](../../docs/core_catalog/bindings/hash.lm2#L135)

  MD4 finalization. Ends an MD4 message-digest operation, writing the message digest and zeroing the context

  **Форма вызова:**

  ```lm2
  hash\apr_util\md4_final(digest := input_digest; context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md4.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L110) · [apr_md4.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14fdb0e8c57c6028).

- [`hash\md4_init`](../../docs/core_catalog/bindings/hash.lm2#L343)

  MD4 Initialize. Begins an MD4 operation, writing a new context.

  **Форма вызова:**

  ```lm2
  hash\apr_util\md4_init(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md4.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L80) · [apr_md4.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c98dc22cfc652bad).

- [`hash\md4_update`](../../docs/core_catalog/bindings/hash.lm2#L260)

  MD4 block update operation. Continue an MD4 message-digest operation, processing another message block, and updating the context.

  **Форма вызова:**

  ```lm2
  hash\apr_util\md4_update(context := input_context; input := input_input; inputLen := input_inputLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md4.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L99) · [apr_md4.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_55407dfe1f9da87b).

- [`hash\md5_final`](../../docs/core_catalog/bindings/hash.lm2#L163)

  MD5 finalization. Ends an MD5 message-digest operation, writing the message digest and zeroing the context

  **Форма вызова:**

  ```lm2
  hash\apr_util\md5_final(digest := input_digest; context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L113) · [apr_md5.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a44d7ef737ab2cb6).

- [`hash\md5_init`](../../docs/core_catalog/bindings/hash.lm2#L354)

  MD5 Initialize. Begins an MD5 operation, writing a new context.

  **Форма вызова:**

  ```lm2
  hash\apr_util\md5_init(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L87) · [apr_md5.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cb9b413e34888401).

- [`hash\md5_update`](../../docs/core_catalog/bindings/hash.lm2#L290)

  MD5 block update operation. Continue an MD5 message-digest operation, processing another message block, and updating the context.

  **Форма вызова:**

  ```lm2
  hash\apr_util\md5_update(context := input_context; input := input_input; inputLen := input_inputLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L102) · [apr_md5.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f3ad172afc5d1165).

- [`hash\sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L190)

  Finish computing the SHA digest

  **Форма вызова:**

  ```lm2
  hash\apr_util\sha1_final(digest := input_digest; context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sha1.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L109) · [apr_sha1.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b728ed9a844c0ca4).

- [`hash\sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L364)

  Initialize the SHA digest

  **Форма вызова:**

  ```lm2
  hash\apr_util\sha1_init(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sha1.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L84) · [apr_sha1.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9c1da02650e06b80).

- [`hash\sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L318)

  Update the SHA digest

  **Форма вызова:**

  ```lm2
  hash\apr_util\sha1_update(context := input_context; input := input_input; inputLen := input_inputLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sha1.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L90) · [apr_sha1.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f2de77e29514fb87).

- [`hash\sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L332)

  Update the SHA digest with binary data

  **Форма вызова:**

  ```lm2
  hash\apr_util\sha1_update_binary(context := input_context; input := input_input; inputLen := input_inputLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sha1.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L99) · [apr_sha1.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f73327a5e4540cbf).

- [`hash\md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L274)

  MDr4 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

  **Форма вызова:**

  ```lm2
  hash\apr_util\md4_set_xlate(context := input_context; xlate := input_xlate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md4.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L87) · [apr_md4.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3b3cf4cec83b1962).

<a id="purpose-hashes"></a>
## Вычисление хеша

Однократные функции принимают весь вход. Вспомогательные шаги и варианты под наборы инструкций сгруппированы отдельно.

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `input`, `src`, `len`, `inputLen`, `crc`, `seed` | Входные данные и длина в байтах. `crc` — начальное/предыдущее значение `crc`; `seed` — начальное значение MurmurHash. |
| `digest`, `context`, `xlate` | `digest` получает 16 байт MD4/MD5; `context/xlate` связывают состояние MD5 с преобразованием кодировки. |
| `pw`, `password`, `passwd`, `clear`, `hash` | Входной пароль; `hash` в `password_validate` — сохранённое кодированное значение. `sha1_base64` читает `len` байт из `clear`. |
| `salt`, `salt_len`, `count`, `result`, `nbytes`, `out`, `out_len` | `salt` и выход кодированного пароля. Для bcrypt `count` — параметр стоимости 4…31, `salt_len ≥ 16`, `out_len ≥ 61` байт. `nbytes` — ёмкость результата MD5; SipHash-auth пишет в `out` 8 байт. |
| `key`, `c`, `d` | 16-байтовый ключ SipHash; числа раундов сжатия и финализации. Варианты 24/48 фиксируют эти числа. |
| `ptr`, `a`, `b`, `lhs`, `rhs`, `acc`, `val` | Исходный адрес и векторные значения для вспомогательных инструкций xxHash; multiply-accumulate прибавляет произведения к значению `acc`, `revb` переставляет байты вектора `val`. |
| `v64`, `shift` | 64-битное значение и число битов: `xorshift64` возвращает `v64 XOR (v64 >> shift)`. |

- [`hash\crc16`](../../docs/core_catalog/bindings/hash.lm2#L538)

  Calculate a CRC-16 value.

  **Результат:** a CRC-16 checksum value of all blocks in the data set.

  **Форма вызова:**

  ```lm2
  hash\sdl\crc16(crc := input_crc; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:2419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2419) · [SDL_stdinc.h:2438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2438)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e67165b01fdd7123).

- [`hash\sdl\crc32`](../../docs/core_catalog/bindings/hash.lm2#L554)

  Calculate a CRC-32 value.

  **Результат:** a CRC-32 checksum value of all blocks in the data set.

  **Форма вызова:**

  ```lm2
  hash\sdl\crc32(crc := input_crc; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:2440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2440) · [SDL_stdinc.h:2459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c67f571e9728a59).

- [`hash\murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L570)

  Calculate a 32-bit MurmurHash3 value for a block of data.

  **Результат:** a Murmur3 32-bit hash value.

  **Форма вызова:**

  ```lm2
  hash\sdl\murmur3_32(data := input_data; len := input_len; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2461) · [SDL_stdinc.h:2485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43cd7e28c7b3963c).

- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L748)

  Performs an unaligned vector load and byte swaps it on big endian.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_vec_loadu(ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4318](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4318) · [xxhash.h:4321](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4321)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_15cbd2784a41bcd1).

- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L793)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_vec_mule(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4355](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4355)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_cc39d506f9a17030).

- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L800)

  Adapted from https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_vec_mulo(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4348](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4348) · [xxhash.h:4349](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4349)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_dd9e7909556c6d06).

- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L840)

  A polyfill for POWER9's vec_revb().

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_vec_revb(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4306](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4306) · [xxhash.h:4309](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4309)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_707a0b2461c70f17).

- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2230)

  Obtains the xxHash version.

  **Результат:** `XXH_VERSION_NUMBER` of the invoked library.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_versionNumber()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xxhash.h:555](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L555) · [xxhash.h:563](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_040781edb2982009).

- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L781)

  `vld1q_u64` but faster and alignment-safe.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_vld1q_u64(ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4134](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4134) · [xxhash.h:4148](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4148)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6dd2b3652beba0d0).

- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2067)

  XXH_vmlal_low_u32 Assume the compiler converts this to vmlal_high_u32 on aarch64

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_high_u32(acc := input_acc; lhs := input_lhs; rhs := input_rhs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4188](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4188) · [xxhash.h:4176](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4176)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0c78c5dff01fe1c6).

- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2075)

  `vmlal_u32` on low and high halves of a vector.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_low_u32(acc := input_acc; lhs := input_lhs; rhs := input_rhs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4159](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4159) · [xxhash.h:4169](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4169)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d326d9fed76989a1).

- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2106)

  Seems to produce slightly better code on GCC for some reason.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_xorshift64(v64 := input_v64; shift := input_shift)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4617](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4617) · [xxhash.h:4618](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4618)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_158afc6641faedb2).

- [`hash\bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L74)

  Encode a password using the bcrypt algorithm

  **Форма вызова:**

  ```lm2
  hash\apr_util\bcrypt_encode(pw := input_pw; count := input_count; salt := input_salt; salt_len := input_salt_len; out := input_out; out_len := input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L142) · [apr_md5.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5046a88d088390b0).

- [`hash\md5`](../../docs/core_catalog/bindings/hash.lm2#L178)

  MD5 in one step

  **Форма вызова:**

  ```lm2
  hash\apr_util\md5(digest := input_digest; input := input_input; inputLen := input_inputLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L122) · [apr_md5.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1ab1e4ac11333a53).

- [`hash\md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L38)

  Encode a password using an MD5 algorithm

  **Форма вызова:**

  ```lm2
  hash\apr_util\md5_encode(password := input_password; salt := input_salt; result := input_result; nbytes := input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L132) · [apr_md5.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1675876de42f295f).

- [`hash\md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L304)

  MD5 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

  **Форма вызова:**

  ```lm2
  hash\apr_util\md5_set_xlate(context := input_context; xlate := input_xlate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L93) · [apr_md5.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_234d00a809100534).

- [`hash\password_validate`](../../docs/core_catalog/bindings/hash.lm2#L21)

  Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it. On platforms that don't support crypt(3), this falls back to a clear text string comparison.

  **Форма вызова:**

  ```lm2
  hash\apr_util\password_validate(passwd := input_passwd; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md5.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L157) · [apr_md5.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a8a5d9888e0f0ac).

- [`hash\sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L53)

  Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.

  **Форма вызова:**

  ```lm2
  hash\apr_util\sha1_base64(clear := input_clear; len := input_len; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sha1.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L67) · [apr_sha1.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2aaf8354e842b63b).

- [`hash\siphash`](../../docs/core_catalog/bindings/hash.lm2#L122)

  Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

  **Результат:** The hash value as a 64bit unsigned integer

  **Форма вызова:**

  ```lm2
  hash\apr_util\siphash(src := input_src; len := input_len; key := input_key; c := input_c; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_siphash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L60) · [apr_siphash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f68c5b92d62ea62e).

- [`hash\siphash24`](../../docs/core_catalog/bindings/hash.lm2#L91)

  Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

  **Результат:** The hash value as a 64bit unsigned integer

  **Форма вызова:**

  ```lm2
  hash\apr_util\siphash24(src := input_src; len := input_len; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_siphash.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L92) · [apr_siphash.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8188a964af2c756b).

- [`hash\siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L232)

  Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

  **Результат:** The hash value as a 64bit unsigned integer

  **Форма вызова:**

  ```lm2
  hash\apr_util\siphash24_auth(out := input_out; src := input_src; len := input_len; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_siphash.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L103) · [apr_siphash.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f7bcfdebf05b8cca).

- [`hash\siphash48`](../../docs/core_catalog/bindings/hash.lm2#L101)

  Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

  **Результат:** The hash value as a 64bit unsigned integer

  **Форма вызова:**

  ```lm2
  hash\apr_util\siphash48(src := input_src; len := input_len; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_siphash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L118) · [apr_siphash.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5a5eeb223edae854).

- [`hash\siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L244)

  Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

  **Результат:** The hash value as a 64bit unsigned integer

  **Форма вызова:**

  ```lm2
  hash\apr_util\siphash48_auth(out := input_out; src := input_src; len := input_len; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_siphash.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L129) · [apr_siphash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_806be4195b2a6f08).

- [`hash\siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L213)

  Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

  **Результат:** The hash value as a 64bit unsigned integer

  **Форма вызова:**

  ```lm2
  hash\apr_util\siphash_auth(out := input_out; src := input_src; len := input_len; key := input_key; c := input_c; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_siphash.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L74) · [apr_siphash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e9ac09439bcd11b0).

- [`hash\adler32`](../../docs/core_catalog/bindings/hash.lm2#L424)

  /////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  hash\gb\adler32(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1750](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1750) · [gb.h:1756](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dc9af2074fe5918f).

- [`hash\crc32`](../../docs/core_catalog/bindings/hash.lm2#L430)

  **Форма вызова:**

  ```lm2
  hash\gb\crc32(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1758](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_291ed1376352032b).

- [`hash\crc64`](../../docs/core_catalog/bindings/hash.lm2#L460)

  **Форма вызова:**

  ```lm2
  hash\gb\crc64(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1759](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b4cb6090b5de4c12).

- [`hash\fnv32`](../../docs/core_catalog/bindings/hash.lm2#L436)

  **Форма вызова:**

  ```lm2
  hash\gb\fnv32(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1761](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cd6818a6f3f6d087).

- [`hash\fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L442)

  **Форма вызова:**

  ```lm2
  hash\gb\fnv32a(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1763](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_93e8ba0de736fdd8).

- [`hash\fnv64`](../../docs/core_catalog/bindings/hash.lm2#L466)

  **Форма вызова:**

  ```lm2
  hash\gb\fnv64(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1762](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe81db9404371a7f).

- [`hash\fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L472)

  **Форма вызова:**

  ```lm2
  hash\gb\fnv64a(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1764](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d219db477de9dadc).

- [`hash\murmur32`](../../docs/core_catalog/bindings/hash.lm2#L449)

  Default seed of 0x9747b28c NOTE(bill): I prefer using murmur64 for most hashes

  **Форма вызова:**

  ```lm2
  hash\gb\murmur32(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1766](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1766) · [gb.h:1768](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ea445baed02fcc86).

- [`hash\murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L492)

  **Форма вызова:**

  ```lm2
  hash\gb\murmur32_seed(data := input_data; len := input_len; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1771](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ffec062d3029a113).

- [`hash\murmur64`](../../docs/core_catalog/bindings/hash.lm2#L478)

  **Форма вызова:**

  ```lm2
  hash\gb\murmur64(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1769](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_64d25dae16efa046).

- [`hash\murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L506)

  **Форма вызова:**

  ```lm2
  hash\gb\murmur64_seed(data := input_data; len := input_len; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1772](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_02a24b418363c8e0).

- [`hash\md4`](../../docs/core_catalog/bindings/hash.lm2#L150)

  MD4 digest computation

  **Форма вызова:**

  ```lm2
  hash\apr_util\md4(digest := input_digest; input := input_input; inputLen := input_inputLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_md4.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L120) · [apr_md4.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2e62a922beaef536).

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `input`, `len`, `length` | Входные байты и их длина для однопроходного XXH3. |
| `state`, `statePtr`, `acc` | Готовое состояние для digest; `digest_long` записывает рабочие накопители в `acc`, не изменяя исходное состояние. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed`, входной `secret` и его размер в байтах. Для публичных with-`secret` нужен размер не менее `XXH3_SECRET_SIZE_MIN`. |
| `secretBuffer`, `customSeed`, `customSeedSize`, `customSecret` | Выходной `secret` и исходные байты для его получения. `generateSecret` пишет `secretSize` байт; варианты from-`seed`/init-custom-`secret` заполняют `XXH_SECRET_DEFAULT_SIZE` байт. |
| `dst`, `h128` | `combine16` изменяет 16 байт `dst`: XOR с двумя 64-битными половинами `h128` в little-endian представлении. |
| `lane` | Индекс изменяемого 64-битного накопителя для scalar-round/scramble; накопители и входной блок состоят из 8 элементов. |

- [`hash\XXH128`](../../docs/core_catalog/bindings/hash.lm2#L1186)

  Calculates the 128-bit hash of `data` using XXH3.

  **Результат:** The calculated 128-bit XXH3 value.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH128(data := input_data; len := input_len; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1815](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1815) · [xxhash.h:1831](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1831)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7da40c924800d3bd).

- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1235)

  Calculates 128-bit unseeded variant of XXH3 of `data.`

  **Результат:** The calculated 128-bit variant of XXH3 value.

  The 128-bit variant of XXH3 has more strength, but it has a bit of overhead
  for shorter inputs.

  This is equivalent to `XXH3_128bits_withSeed`() with a seed of `0`, however
  it may have slightly better performance due to constant propagation of the
  defaults.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits(data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1380](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1380) · [xxhash.h:1398](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1398)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_43c05cb1f434a727).

- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L634)

  Returns the calculated XXH3 128-bit hash value from an `XXH3_state_t`.

  **Результат:** The calculated XXH3 128-bit hash value from that state.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_digest(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1549](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1549) · [xxhash.h:1564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1564)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9cd0c73b7a01d08f).

- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1170)

  Calculates 128-bit variant of XXH3 with a custom "secret".

  **Результат:** The calculated 128-bit variant of XXH3 value.

  It's possible to provide any blob of bytes as a "secret" to generate the hash.
  This makes it more difficult for an external actor to prepare an intentional collision.
  The main condition is that `secretSize` *must* be large enough (>= `XXH3_SECRET_SIZE_MIN`).
  However, the quality of the secret impacts the dispersion of the hash algorithm.
  Therefore, the secret _must_ look like a bunch of random bytes.
  Avoid "trivial" or structured data such as repeated sequences or a text document.
  Whenever in doubt about the "randomness" of the blob of bytes,
  consider employing `XXH3_generateSecret`() instead (see below).
  It will generate a proper high entropy secret derived from the blob of bytes.
  Another advantage of using XXH3_generateSecret() is that
  it guarantees that all bits within the initial blob of bytes
  will impact every bit of the output.
  This is not necessarily the case when using the blob of bytes directly
  because, when hashing _small_ inputs, only a portion of the secret is employed.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecret(data := input_data; len := input_len; secret := input_secret; secretSize := input_secretSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1419](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1419) · [xxhash.h:1446](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1446)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4795460fc2bc5511).

- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1126)

  Calculates 128-bit seeded variant of XXH3 hash of `data.`

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input := input_input; length := input_length; secret := input_secret; secretSize := input_secretSize; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1981](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1981) · [xxhash.h:1996](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1996)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_25f409cf9aed049c).

- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1195)

  Calculates 128-bit seeded variant of XXH3 hash of `data.`

  **Результат:** The calculated 128-bit variant of XXH3 value.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSeed(data := input_data; len := input_len; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1399](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1399) · [xxhash.h:1418](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1418)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c6ef21c21ae38a99).

- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L1248)

  Calculates 64-bit unseeded variant of XXH3 hash of `input.`

  **Результат:** The calculated 64-bit XXH3 hash value.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits(input := input_input; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1127](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1127) · [xxhash.h:1149](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ef396c0b182c0973).

- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L645)

  Returns the calculated XXH3 64-bit hash value from an `XXH3_state_t`.

  **Результат:** The calculated XXH3 64-bit hash value from that state.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_digest(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1342](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1342) · [xxhash.h:1358](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1358)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_51e31110af40536b).

- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1144)

  Calculates 64-bit variant of XXH3 with a custom "secret".

  **Результат:** The calculated 64-bit XXH3 hash value.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecret(data := input_data; len := input_len; secret := input_secret; secretSize := input_secretSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1186](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1186) · [xxhash.h:1218](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1218)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_31b006cbd328e87a).

- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1107)

  Calculates 64/128-bit seeded variant of XXH3 hash of `data.`

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecretandSeed(data := input_data; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1942](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1942) · [xxhash.h:1977](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1977)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_310372fd73f87f1f).

- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1210)

  Calculates 64-bit seeded variant of XXH3 hash of `input.`

  **Результат:** The calculated 64-bit XXH3 hash value.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSeed(input := input_input; length := input_length; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1151](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1151) · [xxhash.h:1175](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1175)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_01157d8d3937b2a3).

- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2117)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_combine16(dst := input_dst; h128 := input_h128)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7451](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7451)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_27070425e19cfa8f).

- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L2195)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_digest_long(acc := input_acc; state := input_state; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6840)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_3a591be4f0b84629).

- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L1272)

  Derive a high-entropy secret from any user-defined content, named customSeed.

  **Результат:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  The generated secret can be used in combination with `*_withSecret()` functions.
  The `_withSecret()` variants are useful to provide a higher level of protection
  than 64-bit seed, as it becomes much more difficult for an external actor to
  guess how to impact the calculation logic.

  The function accepts as input a custom seed of any length and any content,
  and derives from it a high-entropy secret of length `secretSize` into an
  already allocated buffer `secretBuffer.`

  The generated secret can then be used with any `*_withSecret()` variant.
  The functions `XXH3_128bits_withSecret`(), `XXH3_64bits_withSecret`(),

  **Пример из документации:**

  ```c
     #include <stdio.h>
     #include <stdlib.h>
     #include <string.h>
     #define XXH_STATIC_LINKING_ONLY // expose unstable API
     #include "xxhash.h"
     // Hashes argv[2] using the entropy from argv[1].
     int main(int argc, char* argv[])
     {
         char secret[XXH3_SECRET_SIZE_MIN];
         if (argv != 3) { return 1; }
         XXH3_generateSecret(secret, sizeof(secret), argv[1], strlen(argv[1]));
         XXH64_hash_t h = XXH3_64bits_withSecret(
              argv[2], strlen(argv[2]),
              secret, sizeof(secret)
         );
         printf("%016llx\n", (unsigned long long) h);
     }
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [xxhash.h:1837](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1837) · [xxhash.h:1895](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1895)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_8cc758caf46133f6).

- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L1285)

  Generate the same secret as the _withSeed() variants.

  **Пример из документации:**

  ```cpp
     #include <string>
     #define XXH_STATIC_LINKING_ONLY // expose unstable API
     #include "xxhash.h"
     // Slow, seeds each time
     class HashSlow {
         XXH64_hash_t seed;
     public:
         HashSlow(XXH64_hash_t s) : seed{s} {}
         size_t operator()(const std::string& x) const {
             return size_t{XXH3_64bits_withSeed(x.c_str(), x.length(), seed)};
         }
     };
     // Fast, caches the seeded secret for future uses.
     class HashFast {
         unsigned char secret[XXH3_SECRET_DEFAULT_SIZE];
     public:
         HashFast(XXH64_hash_t s) {
             XXH3_generateSecret_fromSeed(secret, seed);
         }
         size_t operator()(const std::string& x) const {
             return size_t{
                 XXH3_64bits_withSecret(x.c_str(), x.length(), secret, sizeof(secret))
             };
         }
     };
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [xxhash.h:1897](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1897) · [xxhash.h:1935](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1935)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5022c866a9fdd82d).

- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L1844)

  Scalar round for `XXH3_accumulate_512_scalar`().

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_scalarRound(acc := input_acc; input := input_input; secret := input_secret; lane := input_lane)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6042](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6042) · [xxhash.h:5359](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5359)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6448734258aaab42).

- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L1828)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_scalarScrambleRound(acc := input_acc; secret := input_secret; lane := input_lane)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5363](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5363)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_98ac6c434c155476).

- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L1809)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_rvv(customSecret := input_customSecret; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5969](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5969)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_77b97ff98d564099).

- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L1815)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_scalar(customSecret := input_customSecret; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6131](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_44822593dd8f2a21).

### Обработка блоков и вычислительные варианты

Семейство содержит шаги алгоритма для разных длин входа и наборов машинных инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `input_1`, `input_2`, `len` | Входные байты и длина. `mix16B` читает 16 байт, `mix32B` — по 16 байт из двух входов; accumulate-512 обрабатывает полосу 64 байта. |
| `acc` | Рабочие накопители: у XXH3 accumulate/scramble — 8 изменяемых 64-битных элементов; у числового `mult32to64_add64` — прибавляемое 64-битное значение. |
| `secret`, `secretLen`, `secretSize`, `secretLimit`, `seed`, `seed64`, `customSecret` | Входной `secret`, его длина и смещение последней полосы в нём; `seed` — 64 бита. `initCustomSecret` записывает `XXH_SECRET_DEFAULT_SIZE` байт в `customSecret`. |
| `nbStripes`, `nbStripesPerBlock`, `nbStripesSoFarPtr` | Число 64-байтовых полос, число полос в блоке и изменяемый счётчик полос текущего блока. |
| `f_acc`, `f_scramble`, `f_initSec`, `f_hashLong`, `f_hl128` | Выбранные функции накопления, перемешивания, построения `secret` и обработки длинного входа с результатом 64/128 бит. |
| `memPtr`, `ptr`, `align`, `dst`, `v64` | Адрес чтения 32/64-битного слова и режим выравнивания; `writeLE64` записывает `v64` в 8 байт по адресу `dst` в little-endian порядке. |
| `x`, `y`, `lhs`, `rhs` | Числовые множители для получения 64-битного произведения 32-битных значений. |

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L859)

  A bit slower than XXH3_mix16B, but handles multiply by zero better.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH128_mix32B(acc := input_acc; input_1 := input_input_1; input_2 := input_input_2; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7060](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7060) · [xxhash.h:7064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7064)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_53d980204113a47b).

- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1547)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_internal(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen; f_hl128 := input_f_hl128)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7268](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_20769341237e24ab).

- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1305)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_internal(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen; f_hashLong := input_f_hashLong)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6444](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6444)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e9ee42fa35beceed).

- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L1858)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx2(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5142](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5142)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_009908897a03fa16).

- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L1871)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx512(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5039](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5039)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ff23e62f65cba257).

- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L1896)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lasx(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5822](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5822)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_84074c1a3f10fcbd).

- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L1903)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lsx(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5758](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5758)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b3990102f9dfc80d).

- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L1911)

  The bulk processing loop for NEON and WASM SIMD128.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_neon(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5366](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5366) · [xxhash.h:5391](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5391)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b90b02e689959003).

- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L1918)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_rvv(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5894)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_16f86657219c14ca).

- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L1926)

  Processes a 64 byte block of data using the scalar path.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_scalar(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6068](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6068) · [xxhash.h:6073](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6073)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_69c5d7cbfa131357).

- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L1884)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sse2(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5248)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ee446b46233021e8).

- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L1933)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sve(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5648](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5648)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_486603fd17bff0c3).

- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L1940)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_vsx(acc := input_acc; input := input_input; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5578](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5578)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_3316b566f7ea1fc2).

- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2031)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_sve(acc := input_acc; input := input_input; secret := input_secret; nbStripes := input_nbStripes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5688)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fdb288837f209c2b).

- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2016)

  Processes a large input for XXH3_update() and XXH3_digest_long().

  **Результат:** Pointer past the end of `input` after processing

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_consumeStripes(acc := input_acc; nbStripesSoFarPtr := input_nbStripesSoFarPtr; nbStripesPerBlock := input_nbStripesPerBlock; input := input_input; nbStripes := input_nbStripes; secret := input_secret; secretLimit := input_secretLimit; f_acc := input_f_acc; f_scramble := input_f_scramble)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6679) · [xxhash.h:6697](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6697)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e7984b148d43d0c5).

- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1343)

  It's important for performance that XXH3_hashLong() is not inlined.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_default(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7204](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7204) · [xxhash.h:7208](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7208)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_02d8281e49532d2b).

- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1443)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_internal(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; f_acc := input_f_acc; f_scramble := input_f_scramble)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7189](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7189)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fcd11e7c70ed856a).

- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1325)

  It's important for performance to pass `secretLen` (when it's static) to the compiler, so that it can properly optimize the vectorized loop.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7217](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7217) · [xxhash.h:7225](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7225)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7f263453e6c959d1).

- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1505)

  It's important for performance that XXH3_hashLong is not inlined.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7252](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7252) · [xxhash.h:7256](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7256)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_3fb5303517e81f0f).

- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1463)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input := input_input; len := input_len; seed64 := input_seed64; f_acc := input_f_acc; f_scramble := input_f_scramble; f_initSec := input_f_initSec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7235](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7235)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4ea75fb72662fd0d).

- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1385)

  It's preferable for performance that XXH3_hashLong is not inlined, as it results in a smaller function for small data, easier to the instruction cache. Note that inside this no_inline function, we do inline the internal loop, and provide a statically defined secret size to allow optimization of vector loop.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_default(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6382](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6382) · [xxhash.h:6389](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6389)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0846ae7fdf1b4dcf).

- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1423)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_internal(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; f_acc := input_f_acc; f_scramble := input_f_scramble)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6352](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6352)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_19518f19c39acde7).

- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1365)

  It's important for performance to transmit secret's size (when it's static) so that the compiler can properly optimize the vectorized loop. This makes a big performance difference for "medium" keys (<1 KB) when using AVX instruction set. When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE breaks -Og, this is XXH_NO_INLINE.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6367](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6367) · [xxhash.h:6375](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6375)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_76e4fd68840a20c2).

- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1403)

  It's important for performance that XXH3_hashLong is not inlined.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input := input_input; len := input_len; seed := input_seed; secret := input_secret; secretLen := input_secretLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6427](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6427) · [xxhash.h:6431](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6431)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4dde472568b38433).

- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1527)

  Generate a custom key based on alteration of default XXH3_kSecret with the seed, and then use this key for long mode hashing.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input := input_input; len := input_len; seed := input_seed; f_acc := input_f_acc; f_scramble := input_f_scramble; f_initSec := input_f_initSec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6396](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6396) · [xxhash.h:6408](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6408)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7f1d4dd4cfe24ed5).

- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2052)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_internal_loop(acc := input_acc; input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; f_acc := input_f_acc; f_scramble := input_f_scramble)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6272](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6272)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_524586ba69016a24).

- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L1698)

  Assumption: `secret` size is >= XXH3_SECRET_SIZE_MIN

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7041) · [xxhash.h:7045](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7045)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7dd0123d5a75a41e).

- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L1740)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4741](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4741)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1bb641face33291c).

- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1638)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_128b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7120](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7120)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ee8fec7c4c35458e).

- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1611)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_64b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4876](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4876)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_83f58f6ceabf9915).

- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1647)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_128b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:7076](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7076)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_14073a38494508fb).

- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1621)

  For mid range keys, XXH3 uses a Mum-hash variant.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_64b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4838](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4838) · [xxhash.h:4840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4840)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_678646b6106d5e10).

- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L1709)

  ========================================== XXH3 128 bits (a.k.a XXH128) ========================================== XXH3's 128-bit variant has better mixing and strength than the 64-bit variant, even without counting the significantly larger output size.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6894) · [xxhash.h:6914](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6914)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_88193e53ee1f0912).

- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L1749)

  At very short lengths, there isn't enough input to fully hide secrets, or use the entire secret.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4669](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4669) · [xxhash.h:4686](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4686)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_cde1f4dee991ba72).

- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L1717)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6943](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6943)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_437281d0da59dca0).

- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L1757)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4708)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_561892d5a185d67b).

- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L1725)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6970](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6970)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_70ecacebdba8189f).

- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L1765)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4724](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4724)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5c48a76a328d1805).

- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1593)

  DISCLAIMER: the mid-size code path built on XXH3_mix16B() (lengths 17 to 240) has known collision weaknesses. XXH3 is a non-cryptographic hash: collision resistance is not one of its guarantees, and the seed (or custom secret) only makes intentional collisions *harder*, it is not a security boundary. These weaknesses are nonetheless documented here, so that users relying on a seed for a low per-pair collision probability know what to expect.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_mix16B(input := input_input; secret := input_secret; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4751](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4751) · [xxhash.h:4806](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4806)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0c5cf4aec90544bc).

- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1575)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_mix2Accs(acc := input_acc; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6305](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6305)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c77c83efa63e8677).

- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_de4f1a92b1b8b1e1)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5177](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5177)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_de4f1a92b1b8b1e1).

- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b727f5634931d72b)

  XXH3_scrambleAcc: Scrambles the accumulators to improve mixing.

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5067](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5067) · [xxhash.h:5089](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5089)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b727f5634931d72b).

- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e30849b89f0144a5)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5856](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e30849b89f0144a5).

- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1680c2be9980631b)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5792](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5792)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1680c2be9980631b).

- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b880b90303149929)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5519](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5519)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b880b90303149929).

- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_97f4f147cc069c63)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5939](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5939)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_97f4f147cc069c63).

- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L1952)

  Scrambles the accumulators after a large chunk has been read

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_scrambleAcc_scalar(acc := input_acc; secret := input_secret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6117](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6117) · [xxhash.h:6122](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6122)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_31f0167e709bb7ef).

- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d523b2b61a48315e)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5284](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5284)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d523b2b61a48315e).

- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6cebb4ceafdbe727)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [xxhash.h:5614](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5614)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6cebb4ceafdbe727).

- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L829)

  Calculates a 32-bit to 64-bit long multiply.

  **Результат:** 64-bit product of the low 32 bits of `x` and `y.`

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4433](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4433) · [xxhash.h:4450](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4450)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fc3a42549028395c).

- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L816)

  In XXH3_scalarRound(), GCC and Clang have a similar codegen issue, where they emit an excess mask and a full 64-bit multiply-add (MADD X-form).

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64_add64(lhs := input_lhs; rhs := input_rhs; acc := input_acc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:6012](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6012) · [xxhash.h:6027](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6027)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_afa73e02fa14ab14).

- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L717)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_readBE32(memPtr := input_memPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:2871](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2871)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_07fa92b2f3cf2af4).

- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L732)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_readBE64(memPtr := input_memPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3436](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3436)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2f5aee7c7a1cd1de).

- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L723)

  XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_readLE32(memPtr := input_memPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:2855](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2855) · [xxhash.h:2862](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2862)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5e1ac1ea1e2590ef).

- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1475)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_readLE32_align(ptr := input_ptr; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:2893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2893)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_804afe076de25b07).

- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L738)

  XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_readLE64(memPtr := input_memPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3420](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3420) · [xxhash.h:3423](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3423)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fe72815877933aa8).

- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1486)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_readLE64_align(ptr := input_ptr; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3462)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2f93d7b29162ead5).

- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2128)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH_writeLE64(dst := input_dst; v64 := input_v64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:4987](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4987)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ae623d17919ef79c).

- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L1788)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx2(customSecret := input_customSecret; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5205](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5205)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2c812dbc84f99651).

- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L1799)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx512(customSecret := input_customSecret; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5112](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5112)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1033cd4bc5d1d922).

- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L1777)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_sse2(customSecret := input_customSecret; seed64 := input_seed64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:5312](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5312)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ff8234e5a59128ac).

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 32-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 32-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1563)

  Calculates the 32-bit hash of `input` using xxHash32.

  **Результат:** The calculated 32-bit xxHash32 value.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32(input := input_input; length := input_length; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:628](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L628) · [xxhash.h:644](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_327485432ae5d732).

- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L1970)

  Consumes a block of data for XXH32().

  **Результат:** the end input pointer.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_consumeLong(acc := input_acc; input := input_input; len := input_len; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3030](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3030) · [xxhash.h:3037](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3037)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5218d1d4ff9231ce).

- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L707)

  Returns the calculated hash value from an `XXH32_state_t`.

  **Результат:** The calculated 32-bit xxHash32 value from that state.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_digest(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:731](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L731) · [xxhash.h:747](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b75898e006e14d91).

- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L1681)

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_endian_align(input := input_input; len := input_len; seed := input_seed; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3181](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3181)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4857118e968f6b43).

- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L759)

  Merges the accumulator lanes together for XXH32()

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_mergeAccs(acc := input_acc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3059](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3059) · [xxhash.h:3064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3064)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e6443bdf92ae6edc).

<a id="example-capi_327485432ae5d732"></a>
#### Шаблон вызова: `hash\XXH32`

Хеширование трёх ASCII-байтов abc через XXH32 с seed 0.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e: input
        size_t: length
        c.XXH32_hash_t: seed
        return: c.lmx_text_hash_extra_xxhash_modern_XXH_PUREF_XXH32_hash_t_578fed0766
        run:
            return: hash\XXH32(input := input; length := length; seed := seed)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `input` | An admitted readable three-byte span containing ASCII abc. |
| `length` | `3` — Input byte count. |
| `seed` | `0` — An admitted XXH32_hash_t seed with numeric value zero. |

Условия этого примера:

- The one-shot function borrows input and retains no pointer or hashing state.

Проверка ожидает нативный результат: `852579327`.

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L56) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 64-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 64-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH64`](../../docs/core_catalog/bindings/hash.lm2#L1219)

  Calculates the 64-bit hash of `input` using xxHash64.

  **Результат:** The calculated 64-bit xxHash64 value.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64(input := input_input; length := input_length; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L893) · [xxhash.h:909](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9414e22b0fb42608).

- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L1988)

  Consumes a block of data for XXH64().

  **Результат:** the end input pointer.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_consumeLong(acc := input_acc; input := input_input; len := input_len; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3557](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3557) · [xxhash.h:3564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3564)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6eb37a2d22285302).

- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L669)

  Returns the calculated hash value from an `XXH64_state_t`.

  **Результат:** The calculated 64-bit xxHash64 value from that state.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_digest(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:997](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L997) · [xxhash.h:1013](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0dc543cb77af2d6b).

- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L1665)

  The implementation for `XXH64`().

  **Результат:** The calculated hash.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_endian_align(input := input_input; len := input_len; seed := input_seed; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3673](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3673) · [xxhash.h:3682](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3682)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d215c06bd00a4190).

- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L770)

  Merges the accumulator lanes together for XXH64()

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_mergeAccs(acc := input_acc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:3595](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3595) · [xxhash.h:3600](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3600)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b2d79ba51ae27877).

<a id="purpose-representation"></a>
## Представление и сравнение

Готовый хеш преобразуется в устойчивую байтовую запись или сравнивается с другим результатом того же формата.

| Аргументы | Назначение и применение |
| --- | --- |
| `hash`, `dst`, `src` | Числовой хеш и каноническое big-endian представление размером 4/8/16 байт для XXH32/64/128. `canonicalFromHash` записывает `dst`, `hashFromCanonical` читает `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Два 128-битных хеша: `cmp` получает адреса и возвращает порядок, `isEqual` получает значения и проверяет равенство. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L892)

  Converts an `XXH128_hash_t` to a big endian `XXH128_canonical_t`.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH128_canonicalFromHash(dst := input_dst; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1601](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1601) · [xxhash.h:1611](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1611)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_a977de4c77947022).

- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L683)

  Compares two `XXH128_hash_t`

  **Результат:** >0 if `h128_1`  > `h128_2`
  =0 if `h128_1` == `h128_2`
  <0 if `h128_1`  < `h128_2`

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH128_cmp(h128_1 := input_h128_1; h128_2 := input_h128_2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1582](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1582) · [xxhash.h:1594](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1594)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_82050e4386a73973).

- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L622)

  Converts an `XXH128_canonical_t` to a native `XXH128_hash_t`.

  **Результат:** The converted hash.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH128_hashFromCanonical(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1613](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1613) · [xxhash.h:1624](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1624)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f83924b708b24616).

- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L591)

  Check equality of two XXH128_hash_t values

  **Результат:** `1` if `h1` and `h2` are equal.
  `0` if they are not.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH128_isEqual(h1 := input_h1; h2 := input_h2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1571](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1571) · [xxhash.h:1580](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1580)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b00a50d9054b3b6e).

- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L2140)

  Converts an `XXH32_hash_t` to a big endian `XXH32_canonical_t`.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_canonicalFromHash(dst := input_dst; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:759](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L759) · [xxhash.h:770](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f930caf481ee0e13).

- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L695)

  Converts an `XXH32_canonical_t` to a native `XXH32_hash_t`.

  **Результат:** The converted hash.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH32_hashFromCanonical(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:772](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L772) · [xxhash.h:784](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1a816a8a97e669ae).

- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1033)

  Converts an `XXH64_hash_t` to a big endian `XXH64_canonical_t`.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_canonicalFromHash(dst := input_dst; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1022](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1022) · [xxhash.h:1033](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1033)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_500862020779b3c2).

- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L657)

  Converts an `XXH64_canonical_t` to a native `XXH64_hash_t`.

  **Результат:** The converted hash.

  **Форма вызова:**

  ```lm2
  hash\xxhash_modern\XXH64_hashFromCanonical(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:1035](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1035) · [xxhash.h:1047](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_bb994af40cae9290).

[Все группы операторов](../operators.ru.md)
