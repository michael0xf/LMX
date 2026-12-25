# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `hash`.

Хеш удобно использовать как короткий ключ для поиска и сравнения данных. Однократная форма обрабатывает готовый массив; потоковая инициализирует состояние, принимает части через update и выдаёт итог через final или digest. Варианты с seed включают это начальное значение в вычисление.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L479) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L6) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L621) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| xxHash | [Справка](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L697) | Быстрые некриптографические контрольные суммы для воспроизводимого хеширования явных диапазонов байтов. |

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

- [`hash.XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1632)

  Копирует один `XXH32_state_t` в другой.

  **Форма вызова [`XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1632):**

  ```lm2
  hash.xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

  предварительно:

  </details>

  **Реализация в заголовке:** [xxhash.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3242) · [LMX adapter: hash.lm2:1625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1625)

  Источник: [xxhash.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-680) · [LMX adapter: hash.lm2:1625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1625) · [xxhash.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-688) · [LMX adapter: hash.lm2:1625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1625)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f0ff099a1bef78b9).

  <a id="reading-method-capi_f0ff099a1bef78b9"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2605)

  Выделяет `XXH32_state_t`.

  **Результат:** Выделенный pointer `XXH32_state_t` в случае успеха.
  `NULL` при сбое.

  **Форма вызова [`XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2605):**

  ```lm2
  hash.xxhash_modern\XXH32_createState()
  ```

  <a id="worked-capi_5f5baa759e6ce78c"></a>
  **Пример на LMX · `XXH32_createState`**

  Сохраним адрес, возвращённый `XXH32_createState`, и проверим его перед обращением к данным.

  ```lm2
  address :@hash.xxhash_modern\XXH_MALLOCF_XXH32_state_t hash.xxhash_modern\XXH32_createState()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: необходимо освободить с помощью XXH32_freeState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3230) · [LMX adapter: hash.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2598)

  Источник: [xxhash.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-656) · [LMX adapter: hash.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2598) · [xxhash.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-666) · [LMX adapter: hash.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2598)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5f5baa759e6ce78c).

  <a id="reading-method-capi_5f5baa759e6ce78c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2635)

  Освобождает `XXH32_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова [`XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2635):**

  ```lm2
  hash.xxhash_modern\XXH32_freeState(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: `statePtr` должен быть выделен с помощью XXH32_createState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3235) · [LMX adapter: hash.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2628)

  Источник: [xxhash.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-667) · [LMX adapter: hash.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2628) · [xxhash.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-679) · [LMX adapter: hash.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2628)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_07a17da11114e842).

  <a id="reading-method-capi_07a17da11114e842"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2206)

  Устанавливает начальное состояние аккумулятора для XXH32().

  **Форма вызова [`XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2206):**

  ```lm2
  hash.xxhash_modern\XXH32_initAccs(input_acc input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [LMX adapter: hash.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)

  Источник: [xxhash.h:3016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3016) · [LMX adapter: hash.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199) · [xxhash.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [LMX adapter: hash.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2ee85297ab4566e6).

  <a id="reading-method-capi_2ee85297ab4566e6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1604)

  Сбрасывает `XXH32_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1604):**

  ```lm2
  hash.xxhash_modern\XXH32_reset(input_statePtr input_seed)
  ```

  <a id="worked-capi_7ed9c99e4054dc25"></a>
  **Пример на LMX · `XXH32_reset`**

  Фрагмент выделяет XXH32 state через XXH32_createState и начинает hash с seed 0. `seed` — начальное значение hash.

  ```lm2
  state :@hash.xxhash_modern\XXH32_state_t hash.xxhash_modern\XXH32_createState()
  hash.xxhash_modern\XXH32_reset(state 0)
  ```

  Reset начинает новый hash, а не добавляет bytes к предыдущему. Его код возврата проверяют до update.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH32_update`().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3248) · [LMX adapter: hash.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1595)

  Источник: [xxhash.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-690) · [LMX adapter: hash.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1595) · [xxhash.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-706) · [LMX adapter: hash.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1595)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7ed9c99e4054dc25).

  <a id="reading-method-capi_7ed9c99e4054dc25"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1620)

  Потребляет блок от `input` до `XXH32_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1620):**

  ```lm2
  hash.xxhash_modern\XXH32_update(input_statePtr input_input input_length)
  ```

  <a id="worked-capi_afd807ac54ad629a"></a>
  **Пример на LMX · `XXH32_update`**

  state успешно сброшен с seed 0; first содержит a, second — bc.

  ```lm2
  state :@hash.xxhash_modern\XXH32_state_t hash.xxhash_modern\XXH32_createState()
  hash.xxhash_modern\XXH32_reset(state 0)
  first :[]uchar [97]
  second :[]uchar [98 99]
  hash.xxhash_modern\XXH32_update(state @first[0] 1)
  hash.xxhash_modern\XXH32_update(state @second[0] 2)
  hash.xxhash_modern\XXH32_digest(state)
  ```

  После успешных updates итог равен one-shot hash bytes abc. Границы кусков не меняют сообщение; другой порядок bytes меняет его.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  Примечание. Вызовите это для постепенного использования блоков данных.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3259) · [LMX adapter: hash.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1609)

  Источник: [xxhash.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-708) · [LMX adapter: hash.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1609) · [xxhash.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-729) · [LMX adapter: hash.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1609)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_afd807ac54ad629a).

  <a id="reading-method-capi_afd807ac54ad629a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Состояние потокового XXH3; reset начинает вычисление, update добавляет данные, copy читает источник и изменяет назначение. |
| `input`, `length`, `len` | Очередной входной диапазон и длина в байтах. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed` либо входной `secret` длиной не менее `XXH3_SECRET_SIZE_MIN` байт. После reset-with-`secret` его память сохраняют на всё время использования состояния. |
| `f_acc`, `f_scramble` | Функции накопления и перемешивания XXH3, выбирающие вычислительный вариант update. |

- [`hash.XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2669)

  Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2669):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_reset(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  - Эта function сбрасывает `statePtr` и генерирует секрет с parameter по умолчанию.
  - Вызовите его перед `XXH3_128bits_update`().
  - Дайджест будет эквивалентен `XXH3_128bits()`.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7343) · [LMX adapter: hash.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2662)

  Источник: [xxhash.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1462) · [LMX adapter: hash.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2662) · [xxhash.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1480) · [LMX adapter: hash.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2662)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c295a4eb7bfa9f71).

  <a id="reading-method-capi_c295a4eb7bfa9f71"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1737)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.
  Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
  Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

  **Форма вызова [`XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1737):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7350) · [LMX adapter: hash.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1722)

  Источник: [xxhash.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1502) · [LMX adapter: hash.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1722) · [xxhash.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1524) · [LMX adapter: hash.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1722)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_32669b2540cba4e5).

  <a id="reading-method-capi_32669b2540cba4e5"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1779)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1779):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

  Примечание. В более ранней версии этой function (<= v0.8.2) была ошибка, из-за которой она генерировала неправильное значение хеш-function, если `seed` == 0  и `length` < XXH3_MIDSIZE_MAX
   и `secret` отличаются от XXH3_generateSecret_fromSeed().
  Как указано в контракте, правильный результат хэширования должен быть таким же, как у XXH3_128bits_withSeed(), если результаты `length` <= XXH3_MIDSIZE_MAX.
  , сгенерированные этой старой версией, неверны и, следовательно, несопоставимы.

  </details>

  **Реализация в заголовке:** [xxhash.h:7364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7364) · [LMX adapter: hash.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1766)

  Источник: [xxhash.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2019) · [LMX adapter: hash.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1766) · [xxhash.h:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2041) · [LMX adapter: hash.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1766)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_beda811d0ec6b580).

  <a id="reading-method-capi_beda811d0ec6b580"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1673)

  Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1673):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  - Эта function сбрасывает `statePtr` и генерирует секрет из `seed`.
  - Вызовите его перед `XXH3_128bits_update`().
  - Дайджест будет эквивалентен `XXH3_128bits_withSeed()`.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7357) · [LMX adapter: hash.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1664)

  Источник: [xxhash.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1482) · [LMX adapter: hash.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1664) · [xxhash.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1501) · [LMX adapter: hash.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1664)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c950430659a45a49).

  <a id="reading-method-capi_c950430659a45a49"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1709)

  Потребляет блок от `input` до `XXH3_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1709):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите это, чтобы постепенно использовать блоки данных.

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  </details>

  **Реализация в заголовке:** [xxhash.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7371) · [LMX adapter: hash.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1698)

  Источник: [xxhash.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1526) · [LMX adapter: hash.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1698) · [xxhash.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1547) · [LMX adapter: hash.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1698)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4eda636f720c2859).

  <a id="reading-method-capi_4eda636f720c2859"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2676)

  Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2676):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_reset(input_statePtr)
  ```

  <a id="worked-capi_e1a146a1d437ea73"></a>
  **Пример на LMX · `XXH3_64bits_reset`**

  Соберём входные данные для `XXH3_64bits_reset` в одном описании метода.

  ```lm2
  ReadXXH364bitsReset:
      statePtr :@hash.xxhash_modern\XXH_NOESCAPE_XXH3_state_t
      return: hash.xxhash_modern\XXH_errorcode
      run:
          return: hash.xxhash_modern\XXH3_64bits_reset(statePtr)
  ```

  При вызове `run` получим значение типа `XXH_errorcode`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  - Эта function сбрасывает `statePtr` и генерирует секрет с parameter по умолчанию.
  - Вызовите эту function перед `XXH3_64bits_update`().
  - Дайджест будет эквивалентен `XXH3_64bits()`.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6637) · [LMX adapter: hash.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2662)

  Источник: [xxhash.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1250) · [LMX adapter: hash.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2662) · [xxhash.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1269) · [LMX adapter: hash.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2662)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e1a146a1d437ea73).

  <a id="reading-method-capi_e1a146a1d437ea73"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1746)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1746):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.

  Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
  Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:6646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6646) · [LMX adapter: hash.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1722)

  Источник: [xxhash.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1293) · [LMX adapter: hash.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1722) · [xxhash.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1317) · [LMX adapter: hash.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1722)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9d193616e3617606).

  <a id="reading-method-capi_9d193616e3617606"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1789)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1789):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

  </details>

  **Реализация в заголовке:** [xxhash.h:6669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6669) · [LMX adapter: hash.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1766)

  Источник: [xxhash.h:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2001) · [LMX adapter: hash.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1766) · [xxhash.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2015) · [LMX adapter: hash.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1766)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9ee0059ba486dbb0).

  <a id="reading-method-capi_9ee0059ba486dbb0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1681)

  Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1681):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  - Эта function сбрасывает `statePtr` и генерирует секрет из `seed`.
  - Вызовите эту function перед `XXH3_64bits_update`().
  - Дайджест будет эквивалентен `XXH3_64bits_withSeed()`.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6657) · [LMX adapter: hash.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1664)

  Источник: [xxhash.h:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1271) · [LMX adapter: hash.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1664) · [xxhash.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1291) · [LMX adapter: hash.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1664)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7275c9571c507885).

  <a id="reading-method-capi_7275c9571c507885"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1718)

  Потребляет блок от `input` до `XXH3_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1718):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  Примечание. Вызовите это для постепенного использования блоков данных.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:6833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6833) · [LMX adapter: hash.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1698)

  Источник: [xxhash.h:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1319) · [LMX adapter: hash.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1698) · [xxhash.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1340) · [LMX adapter: hash.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1698)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9e4f9a416fc81057).

  <a id="reading-method-capi_9e4f9a416fc81057"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1693)

  Копирует один `XXH3_state_t` в другой.

  **Форма вызова [`XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1693):**

  ```lm2
  hash.xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

  предварительно:

  </details>

  **Реализация в заголовке:** [xxhash.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6603) · [LMX adapter: hash.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1686)

  Источник: [xxhash.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1240) · [LMX adapter: hash.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1686) · [xxhash.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1248) · [LMX adapter: hash.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1686)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4653973ef0bd52e4).

  <a id="reading-method-capi_4653973ef0bd52e4"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2613)

  **Форма вызова [`XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2613):**

  ```lm2
  hash.xxhash_modern\XXH3_createState()
  ```

  **Реализация в заголовке:** [xxhash.h:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6575) · [LMX adapter: hash.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2608)

  Источник: [xxhash.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1237) · [LMX adapter: hash.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2608)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1a9533d99101ec50).

  <a id="reading-method-capi_1a9533d99101ec50"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2645)

  **Форма вызова [`XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2645):**

  ```lm2
  hash.xxhash_modern\XXH3_freeState(input_statePtr)
  ```

  **Реализация в заголовке:** [xxhash.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6595) · [LMX adapter: hash.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)

  Источник: [xxhash.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1238) · [LMX adapter: hash.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640) · [xxhash.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6587) · [LMX adapter: hash.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_06463f115aee73fc).

  <a id="reading-method-capi_06463f115aee73fc"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1199)

  Эта function принимает f_acc и f_scramble в качестве function pointer, что позволяет реализовать несколько вариантов с разными этапами ускорения и скремблирования. Это особенно полезно для реализации нескольких вариантов векторов с разными внутренними function.

  **Форма вызова [`XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1199):**

  ```lm2
  hash.xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [LMX adapter: hash.lm2:1182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1182)

  Источник: [xxhash.h:6737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6737) · [LMX adapter: hash.lm2:1182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1182) · [xxhash.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [LMX adapter: hash.lm2:1182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1182)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7e40c7143c800e01).

  <a id="reading-method-capi_7e40c7143c800e01"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1761)

  Эту процедуру используют как XXH3_64bits_update, так и XXH3_128bits_update.

  **Форма вызова [`XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1761):**

  ```lm2
  hash.xxhash_modern\XXH3_update_regular(input_state input_input input_len)
  ```

  **Реализация в заголовке:** [xxhash.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [LMX adapter: hash.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1750)

  Источник: [xxhash.h:6821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6821) · [LMX adapter: hash.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1750) · [xxhash.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [LMX adapter: hash.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1750)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_91f925b5ad5e4c93).

  <a id="reading-method-capi_91f925b5ad5e4c93"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH64; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 64-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |
| `hash`, `ptr`, `len`, `align` | В `finalize` — частичный хеш, хвост входа, его длина в байтах и признак выравнивания памяти. |

- [`hash.XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1843)

  Копирует один `XXH64_state_t` в другой.

  **Форма вызова [`XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1843):**

  ```lm2
  hash.xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

  предварительно:

  </details>

  **Реализация в заголовке:** [xxhash.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3739) · [LMX adapter: hash.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1836)

  Источник: [xxhash.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-946) · [LMX adapter: hash.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1836) · [xxhash.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-954) · [LMX adapter: hash.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1836)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f50f353f7d790d74).

  <a id="reading-method-capi_f50f353f7d790d74"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2623)

  Выделяет `XXH64_state_t`.

  **Результат:** Выделенный pointer `XXH64_state_t` в случае успеха.
  `NULL` при сбое.

  **Форма вызова [`XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2623):**

  ```lm2
  hash.xxhash_modern\XXH64_createState()
  ```

  <a id="worked-capi_ad37dd8a3a733aff"></a>
  **Пример на LMX · `XXH64_createState`**

  Сохраним адрес, возвращённый `XXH64_createState`, и проверим его перед обращением к данным.

  ```lm2
  address :@hash.xxhash_modern\XXH_MALLOCF_XXH64_state_t hash.xxhash_modern\XXH64_createState()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: необходимо освободить с помощью XXH64_freeState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3727) · [LMX adapter: hash.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2616)

  Источник: [xxhash.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-921) · [LMX adapter: hash.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2616) · [xxhash.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-931) · [LMX adapter: hash.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2616)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ad37dd8a3a733aff).

  <a id="reading-method-capi_ad37dd8a3a733aff"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2584)

  Обрабатывает последние 0-31 byte `ptr.`.

  **Результат:** Окончательный хеш

  **Форма вызова [`XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2584):**

  ```lm2
  hash.xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На входе может остаться до 31 byte.
  На этом заключительном этапе они будут обработаны, чтобы гарантировать, что все входные byte присутствуют в окончательном миксе.

  см.: XXH32_finalize().

  </details>

  **Реализация в заголовке:** [xxhash.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [LMX adapter: hash.lm2:2571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2571)

  Источник: [xxhash.h:3622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3622) · [LMX adapter: hash.lm2:2571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2571) · [xxhash.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [LMX adapter: hash.lm2:2571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2571)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6466829dba2afc95).

  <a id="reading-method-capi_6466829dba2afc95"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2657)

  Освобождает `XXH64_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова [`XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2657):**

  ```lm2
  hash.xxhash_modern\XXH64_freeState(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: `statePtr` должен быть выделен с помощью XXH64_createState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3732) · [LMX adapter: hash.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)

  Источник: [xxhash.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-933) · [LMX adapter: hash.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650) · [xxhash.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-944) · [LMX adapter: hash.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c6cd13b317a9dea6).

  <a id="reading-method-capi_c6cd13b317a9dea6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2218)

  Устанавливает начальное состояние аккумулятора для XXH64().

  **Форма вызова [`XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2218):**

  ```lm2
  hash.xxhash_modern\XXH64_initAccs(input_acc input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [LMX adapter: hash.lm2:2211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2211)

  Источник: [xxhash.h:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3543) · [LMX adapter: hash.lm2:2211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2211) · [xxhash.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [LMX adapter: hash.lm2:2211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2211)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7ed2d2c8ea97a947).

  <a id="reading-method-capi_7ed2d2c8ea97a947"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1815)

  Сбрасывает `XXH64_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1815):**

  ```lm2
  hash.xxhash_modern\XXH64_reset(input_statePtr input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH64_update`().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3745) · [LMX adapter: hash.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1806)

  Источник: [xxhash.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-956) · [LMX adapter: hash.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1806) · [xxhash.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-972) · [LMX adapter: hash.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1806)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e70bc7022925e138).

  <a id="reading-method-capi_e70bc7022925e138"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1831)

  Потребляет блок от `input` до `XXH64_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1831):**

  ```lm2
  hash.xxhash_modern\XXH64_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  Примечание. Вызовите это для постепенного использования блоков данных.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3755) · [LMX adapter: hash.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1820)

  Источник: [xxhash.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-974) · [LMX adapter: hash.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1820) · [xxhash.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-995) · [LMX adapter: hash.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1820)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_33d0039e2448633a).

  <a id="reading-method-capi_33d0039e2448633a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | Состояние MD4, MD5 или SHA-1: init подготавливает его, update добавляет очередную порцию, final завершает вычисление. |
| `input`, `inputLen` | Входные байты и их количество; SHA-1 `update_binary` читает их без преобразования кодировки. |
| `digest` | Выход хеша: 16 байт для MD4/MD5, 20 байт для SHA-1. |
| `xlate` | Подготовленное преобразование кодировки, связываемое с контекстом MD4. |

- [`hash.md4_final`](../../docs/core_catalog/bindings/hash.lm2#L305)

  Доработка MD4. Завершает операцию дайджеста сообщения MD4, записывая дайджест сообщения и обнуляя context.

  **Форма вызова [`apr_md4_final`](../../docs/core_catalog/bindings/hash.lm2#L305):**

  ```lm2
  hash.apr_util\md4_final(input_digest input_context)
  ```

  **Реализация C:** [apr_md4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-246)

  Источник: [apr_md4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-110) · [LMX adapter: hash.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-297) · [apr_md4.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-116) · [LMX adapter: hash.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_14fdb0e8c57c6028).

  <a id="reading-method-capi_14fdb0e8c57c6028"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md4_init`](../../docs/core_catalog/bindings/hash.lm2#L409)

  MD4 Инициализируйте. Начинает операцию MD4, записывая новый context.

  **Форма вызова [`apr_md4_init`](../../docs/core_catalog/bindings/hash.lm2#L409):**

  ```lm2
  hash.apr_util\md4_init(input_context)
  ```

  <a id="worked-capi_c98dc22cfc652bad"></a>
  **Пример на LMX · `apr_md4_init`**

  Вызовем `md4_init` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :hash.apr_util\apr_status_t hash.apr_util\md4_init(context)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_md4.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-114)

  Источник: [apr_md4.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-80) · [LMX adapter: hash.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-403) · [apr_md4.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-84) · [LMX adapter: hash.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c98dc22cfc652bad).

  <a id="reading-method-capi_c98dc22cfc652bad"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md4_update`](../../docs/core_catalog/bindings/hash.lm2#L205)

  MD4 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD4, обрабатывая другой блок сообщения и обновляя context.

  **Форма вызова [`apr_md4_update`](../../docs/core_catalog/bindings/hash.lm2#L205):**

  ```lm2
  hash.apr_util\md4_update(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_md4.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-160)

  Источник: [apr_md4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-99) · [LMX adapter: hash.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-194) · [apr_md4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-106) · [LMX adapter: hash.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-194)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_55407dfe1f9da87b).

  <a id="reading-method-capi_55407dfe1f9da87b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md5_final`](../../docs/core_catalog/bindings/hash.lm2#L333)

  Доработка MD5. Завершает операцию дайджеста сообщения MD5, записывая дайджест сообщения и обнуляя context.

  **Форма вызова [`apr_md5_final`](../../docs/core_catalog/bindings/hash.lm2#L333):**

  ```lm2
  hash.apr_util\md5_final(input_digest input_context)
  ```

  **Реализация C:** [apr_md5.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-288)

  Источник: [apr_md5.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-113) · [LMX adapter: hash.lm2:325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-325) · [apr_md5.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-119) · [LMX adapter: hash.lm2:325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-325)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a44d7ef737ab2cb6).

  <a id="reading-method-capi_a44d7ef737ab2cb6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md5_init`](../../docs/core_catalog/bindings/hash.lm2#L420)

  MD5 Инициализируйте. Начинает операцию MD5, записывая новый context.

  **Форма вызова [`apr_md5_init`](../../docs/core_catalog/bindings/hash.lm2#L420):**

  ```lm2
  hash.apr_util\md5_init(input_context)
  ```

  **Реализация C:** [apr_md5.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-145)

  Источник: [apr_md5.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-87) · [LMX adapter: hash.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-414) · [apr_md5.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-91) · [LMX adapter: hash.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-414)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cb9b413e34888401).

  <a id="reading-method-capi_cb9b413e34888401"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md5_update`](../../docs/core_catalog/bindings/hash.lm2#L235)

  MD5 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD5, обрабатывая другой блок сообщения и обновляя context.

  **Форма вызова [`apr_md5_update`](../../docs/core_catalog/bindings/hash.lm2#L235):**

  ```lm2
  hash.apr_util\md5_update(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_md5.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-278)

  Источник: [apr_md5.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-102) · [LMX adapter: hash.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-224) · [apr_md5.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-109) · [LMX adapter: hash.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f3ad172afc5d1165).

  <a id="reading-method-capi_f3ad172afc5d1165"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L345)

  Завершить расчет дайджеста SHA.

  **Форма вызова [`apr_sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L345):**

  ```lm2
  hash.apr_util\sha1_final(input_digest input_context)
  ```

  **Реализация C:** [apr_sha1.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-313)

  Источник: [apr_sha1.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-109) · [LMX adapter: hash.lm2:338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-338) · [apr_sha1.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-114) · [LMX adapter: hash.lm2:338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b728ed9a844c0ca4).

  <a id="reading-method-capi_b728ed9a844c0ca4"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L430)

  Инициализируйте дайджест SHA.

  **Форма вызова [`apr_sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L430):**

  ```lm2
  hash.apr_util\sha1_init(input_context)
  ```

  **Реализация C:** [apr_sha1.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-206)

  Источник: [apr_sha1.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-84) · [LMX adapter: hash.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-425) · [apr_sha1.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-88) · [LMX adapter: hash.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9c1da02650e06b80).

  <a id="reading-method-capi_9c1da02650e06b80"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L263)

  Обновите дайджест SHA.

  **Форма вызова [`apr_sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L263):**

  ```lm2
  hash.apr_util\sha1_update(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_sha1.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-259)

  Источник: [apr_sha1.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-90) · [LMX adapter: hash.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-254) · [apr_sha1.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-96) · [LMX adapter: hash.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f2de77e29514fb87).

  <a id="reading-method-capi_f2de77e29514fb87"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L277)

  Обновите дайджест SHA двоичными данными.

  **Форма вызова [`apr_sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L277):**

  ```lm2
  hash.apr_util\sha1_update_binary(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_sha1.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-220)

  Источник: [apr_sha1.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-99) · [LMX adapter: hash.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-268) · [apr_sha1.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-105) · [LMX adapter: hash.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f73327a5e4540cbf).

  <a id="reading-method-capi_f73327a5e4540cbf"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L219)

  Настройка перевода MDr4. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

  **Форма вызова [`apr_md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L219):**

  ```lm2
  hash.apr_util\md4_set_xlate(input_context input_xlate)
  ```

  **Реализация C:** [apr_md4.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-136)

  Источник: [apr_md4.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-87) · [LMX adapter: hash.lm2:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-210) · [apr_md4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-93) · [LMX adapter: hash.lm2:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3b3cf4cec83b1962).

  <a id="reading-method-capi_3b3cf4cec83b1962"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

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

- [`hash.crc16`](../../docs/core_catalog/bindings/hash.lm2#L656)

  Вычислите значение CRC-16 .

  **Результат:** значение контрольной суммы CRC-16  всех блоков в dataset.

  **Форма вызова [`SDL_crc16`](../../docs/core_catalog/bindings/hash.lm2#L656):**

  ```lm2
  hash.sdl\crc16(input_crc input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://en.wikipedia.org/wiki/Cyclic_redundancy_check

  Эту function можно вызывать несколько раз для потоковой передачи данных для суммирования контрольной суммы в блоках. Каждый вызов должен предоставлять предыдущее return value CRC-16 , которое будет обновлено в следующем блоке. Первый вызов этой function для набора блоков должен передать нулевое значение CRC.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_crc16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc16.c&lang=ru#line-44)

  Источник: [SDL_stdinc.h:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2419) · [LMX adapter: hash.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-645) · [SDL_stdinc.h:2438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2438) · [LMX adapter: hash.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e67165b01fdd7123).

  <a id="reading-method-capi_e67165b01fdd7123"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`hash.sdl\crc32`](../../docs/core_catalog/bindings/hash.lm2#L672)

  Вычислите значение CRC-32 .

  **Результат:** значение контрольной суммы CRC-32  всех блоков в dataset.

  **Форма вызова [`SDL_crc32`](../../docs/core_catalog/bindings/hash.lm2#L672):**

  ```lm2
  hash.sdl\crc32(input_crc input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://en.wikipedia.org/wiki/Cyclic_redundancy_check

  Эту function можно вызывать несколько раз для потоковой передачи данных для суммирования контрольной суммы в блоках. Каждый вызов должен предоставлять предыдущее return value CRC-32 , которое будет обновлено в следующем блоке. Первый вызов этой function для набора блоков должен передать нулевое значение CRC.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_crc32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc32.c&lang=ru#line-42)

  Источник: [SDL_stdinc.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2440) · [LMX adapter: hash.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-661) · [SDL_stdinc.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2459) · [LMX adapter: hash.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c67f571e9728a59).

  <a id="reading-method-capi_3c67f571e9728a59"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`hash.murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L688)

  Вычислите 32-битное значение MurmurHash3 для блока данных.

  **Результат:** битовое хэш-значение Murmur3 32.

  **Форма вызова [`SDL_murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L688):**

  ```lm2
  hash.sdl\murmur3_32(input_data input_len input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://en.wikipedia.org/wiki/MurmurHash

  Можно указать начальное значение, которое последовательно изменяет окончательные результаты, но это не работает так, как SDL_crc16 и SDL_crc32: вы не можете передать предыдущий результат из этой function обратно в себя в качестве следующего начального значения для вычисления хеша по частям; он не будет генерировать тот же хэш, как если бы одни и те же данные были предоставлены за один вызов.

  Если вы не уверены, что предоставить в качестве начального значения, подойдет ноль. Murmur3 не является криптографически безопасным, поэтому его не следует использовать для хеширования сверхсекретных данных.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_murmur3.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_murmur3.c&lang=ru#line-35)

  Источник: [SDL_stdinc.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2461) · [LMX adapter: hash.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-677) · [SDL_stdinc.h:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2485) · [LMX adapter: hash.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-677)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43cd7e28c7b3963c).

  <a id="reading-method-capi_43cd7e28c7b3963c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`hash.XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1160)

  Выполняет невыровненную векторную загрузку и меняет местами ее byte с прямым порядком byte.

  **Форма вызова [`XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1160):**

  ```lm2
  hash.xxhash_modern\XXH_vec_loadu(input_ptr)
  ```

  **Реализация в заголовке:** [xxhash.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [LMX adapter: hash.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1154)

  Источник: [xxhash.h:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4318) · [LMX adapter: hash.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1154) · [xxhash.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [LMX adapter: hash.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1154)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_15cbd2784a41bcd1).

  <a id="reading-method-capi_15cbd2784a41bcd1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L2805)

  **Форма вызова [`XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L2805):**

  ```lm2
  hash.xxhash_modern\XXH_vec_mule(input_a input_b)
  ```

  **Реализация в заголовке:** [xxhash.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [LMX adapter: hash.lm2:2799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2799)

  Источник: [xxhash.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [LMX adapter: hash.lm2:2799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2799)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_cc39d506f9a17030).

  <a id="reading-method-capi_cc39d506f9a17030"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L2812)

  Адаптировано из https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

  **Форма вызова [`XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L2812):**

  ```lm2
  hash.xxhash_modern\XXH_vec_mulo(input_a input_b)
  ```

  **Реализация в заголовке:** [xxhash.h:4349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [LMX adapter: hash.lm2:2799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2799)

  Источник: [xxhash.h:4348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4348) · [LMX adapter: hash.lm2:2799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2799) · [xxhash.h:4349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [LMX adapter: hash.lm2:2799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2799)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_dd9e7909556c6d06).

  <a id="reading-method-capi_dd9e7909556c6d06"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L2849)

  Полифилл для POWER9() из vec_revb().

  **Форма вызова [`XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L2849):**

  ```lm2
  hash.xxhash_modern\XXH_vec_revb(input_val)
  ```

  **Реализация в заголовке:** [xxhash.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [LMX adapter: hash.lm2:2843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2843)

  Источник: [xxhash.h:4306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4306) · [LMX adapter: hash.lm2:2843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2843) · [xxhash.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [LMX adapter: hash.lm2:2843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2843)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_707a0b2461c70f17).

  <a id="reading-method-capi_707a0b2461c70f17"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2595)

  Получает версию xxHash.

  **Результат:** `XXH_VERSION_NUMBER` вызываемой библиотеки.

  **Форма вызова [`XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2595):**

  ```lm2
  hash.xxhash_modern\XXH_versionNumber()
  ```

  <a id="worked-capi_040781edb2982009"></a>
  **Пример на LMX · `XXH_versionNumber`**

  Соберём входные данные для `XXH_versionNumber` в одном описании метода.

  ```lm2
  ReadXXHVersionNumber:
      return: hash.xxhash_modern\XXH_CONSTF_unsigned
      run:
          return: hash.xxhash_modern\XXH_versionNumber()
  ```

  При вызове `run` получим значение типа `XXH_CONSTF_unsigned`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это особенно полезно, когда xxHash компилируется как общая библиотека, поскольку возвращаемое значение поступает из библиотеки, а не из файла заголовка.

  </details>

  **Реализация в заголовке:** [xxhash.h:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2907) · [LMX adapter: hash.lm2:2588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2588)

  Источник: [xxhash.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-555) · [LMX adapter: hash.lm2:2588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2588) · [xxhash.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-563) · [LMX adapter: hash.lm2:2588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2588)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_040781edb2982009).

  <a id="reading-method-capi_040781edb2982009"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1150)

  `vld1q_u64`, но быстрее и безопаснее для alignment.

  **Форма вызова [`XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1150):**

  ```lm2
  hash.xxhash_modern\XXH_vld1q_u64(input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В AArch64 невыровненный доступ всегда безопасен, но в ARMv7-a это только
  *условно* безопасно (`vld1` имеет bit alignment, такой как `movdq[ua]` в x86).

  GCC для AArch64 рассматривает `vld1q_u8` как встроенную функцию, а не как загрузку, поэтому запрещает оптимизацию загрузки и хранения. Поэтому используется прямое разыменование.

  В противном случае `vld1q_u8` используется с `vreinterpretq_u8_u64` для безопасной невыровненной нагрузки.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [LMX adapter: hash.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1144) · [xxhash.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4153) · [LMX adapter: hash.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1144)

  Источник: [xxhash.h:4134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4134) · [LMX adapter: hash.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1144) · [xxhash.h:4148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [LMX adapter: hash.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1144)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6dd2b3652beba0d0).

  <a id="reading-method-capi_6dd2b3652beba0d0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2232)

  XXH_vmlal_low_u32 Предположим, что compiler преобразует это в vmlal_high_u32 на aarch64.

  **Форма вызова [`XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2232):**

  ```lm2
  hash.xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223) · [xxhash.h:4191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4191) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223)

  Источник: [xxhash.h:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4188) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223) · [xxhash.h:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0c78c5dff01fe1c6).

  <a id="reading-method-capi_0c78c5dff01fe1c6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2240)

  `vmlal_u32` на нижней и старшей половинах вектора.

  **Форма вызова [`XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2240):**

  ```lm2
  hash.xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это обходной путь для AArch64 GCC < 11 , который реализовал arm_neon.h с помощью встроенной сборки и поэтому не мог объединить `vget_{low, high}_u32` с `vmlal_u32`.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223) · [xxhash.h:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4184) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223)

  Источник: [xxhash.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4159) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223) · [xxhash.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [LMX adapter: hash.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2223)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d326d9fed76989a1).

  <a id="reading-method-capi_d326d9fed76989a1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2480)

  Кажется, по какой-то причине код на GCC получается немного лучше.

  **Форма вызова [`XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2480):**

  ```lm2
  hash.xxhash_modern\XXH_xorshift64(input_v64 input_shift)
  ```

  **Реализация в заголовке:** [xxhash.h:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [LMX adapter: hash.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2472)

  Источник: [xxhash.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4617) · [LMX adapter: hash.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2472) · [xxhash.h:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [LMX adapter: hash.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2472)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_158afc6641faedb2).

  <a id="reading-method-capi_158afc6641faedb2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L142)

  Зашифруйте пароль с помощью алгоритма bcrypt

  **Форма вызова [`apr_bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L142):**

  ```lm2
  hash.apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
  ```

  **Реализация C:** [apr_passwd.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-302)

  Источник: [apr_md5.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-142) · [LMX adapter: hash.lm2:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-126) · [apr_md5.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-151) · [LMX adapter: hash.lm2:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5046a88d088390b0).

  <a id="reading-method-capi_5046a88d088390b0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md5`](../../docs/core_catalog/bindings/hash.lm2#L320)

  MD5 за один шаг

  **Форма вызова [`apr_md5`](../../docs/core_catalog/bindings/hash.lm2#L320):**

  ```lm2
  hash.apr_util\md5(input_digest input_input input_inputLen)
  ```

  **Реализация C:** [apr_md5.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-321)

  Источник: [apr_md5.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-122) · [LMX adapter: hash.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-310) · [apr_md5.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-128) · [LMX adapter: hash.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1ab1e4ac11333a53).

  <a id="reading-method-capi_1ab1e4ac11333a53"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L106)

  Зашифруйте пароль, используя алгоритм MD5.

  **Форма вызова [`apr_md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L106):**

  ```lm2
  hash.apr_util\md5_encode(input_password input_salt input_result input_nbytes)
  ```

  **Реализация C:** [apr_md5.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-504)

  Источник: [apr_md5.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-132) · [LMX adapter: hash.lm2:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-95) · [apr_md5.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-139) · [LMX adapter: hash.lm2:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1675876de42f295f).

  <a id="reading-method-capi_1675876de42f295f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L249)

  Настройка перевода MD5. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

  **Форма вызова [`apr_md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L249):**

  ```lm2
  hash.apr_util\md5_set_xlate(input_context input_xlate)
  ```

  **Реализация C:** [apr_md5.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-163)

  Источник: [apr_md5.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-93) · [LMX adapter: hash.lm2:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-240) · [apr_md5.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-99) · [LMX adapter: hash.lm2:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_234d00a809100534).

  <a id="reading-method-capi_234d00a809100534"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.password_validate`](../../docs/core_catalog/bindings/hash.lm2#L90)

  Проверка хешей, созданных алгоритмами, поддерживаемыми APR: md5, bcrypt и sha1. хеши, созданные с помощью crypt, поддерживаются только на платформах, поддерживающих crypt(3), поэтому не полагайтесь на эту function, если вы не уверены, что ваше приложение будет запускаться только на платформах, которые ее поддерживают. На платформах, которые не поддерживают crypt(3), это возвращается к сравнению string открытого текста.

  **Форма вызова [`apr_password_validate`](../../docs/core_catalog/bindings/hash.lm2#L90):**

  ```lm2
  hash.apr_util\password_validate(input_passwd input_hash)
  ```

  **Реализация C:** [apr_passwd.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-192)

  Источник: [apr_md5.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-157) · [LMX adapter: hash.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-80) · [apr_md5.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-167) · [LMX adapter: hash.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6a8a5d9888e0f0ac).

  <a id="reading-method-capi_6a8a5d9888e0f0ac"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L121)

  Предоставьте средство SHA1 для шифрования/кодирования пароля в виде открытого текста таким образом, чтобы файл паролей был совместим с теми, которые обычно используются в установках Netscape Web и ldap.

  **Форма вызова [`apr_sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L121):**

  ```lm2
  hash.apr_util\sha1_base64(input_clear input_len input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Поддержка SHA1 полезна для целей миграции, но она менее безопасна, чем format пароля Apache, поскольку format пароля Apache (MD5) использует случайную соль из восьми символов для генерации одного из многих возможных хэшей для одного и того же пароля.  Netscape использует простой SHA1 без соли, поэтому один и тот же пароль всегда будет генерировать один и тот же хэш, что упрощает взлом, поскольку пространство поиска меньше.

  </details>

  **Реализация C:** [apr_sha1.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-348)

  Источник: [apr_sha1.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-67) · [LMX adapter: hash.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-111) · [apr_sha1.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-82) · [LMX adapter: hash.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2aaf8354e842b63b).

  <a id="reading-method-capi_2aaf8354e842b63b"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`hash.siphash`](../../docs/core_catalog/bindings/hash.lm2#L189)

  Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хэш сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash`](../../docs/core_catalog/bindings/hash.lm2#L189):**

  ```lm2
  hash.apr_util\siphash(input_src input_len input_key input_c input_d)
  ```

  **Реализация C:** [apr_siphash.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-98)

  Источник: [apr_siphash.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-60) · [LMX adapter: hash.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-174) · [apr_siphash.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-70) · [LMX adapter: hash.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f68c5b92d62ea62e).

  <a id="reading-method-capi_f68c5b92d62ea62e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.siphash24`](../../docs/core_catalog/bindings/hash.lm2#L159)

  Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash24`](../../docs/core_catalog/bindings/hash.lm2#L159):**

  ```lm2
  hash.apr_util\siphash24(input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-131)

  Источник: [apr_siphash.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-92) · [LMX adapter: hash.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-147) · [apr_siphash.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-100) · [LMX adapter: hash.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8188a964af2c756b).

  <a id="reading-method-capi_8188a964af2c756b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L364)

  Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L364):**

  ```lm2
  hash.apr_util\siphash24_auth(input_out input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-152)

  Источник: [apr_siphash.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-103) · [LMX adapter: hash.lm2:350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-350) · [apr_siphash.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-114) · [LMX adapter: hash.lm2:350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-350)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f7bcfdebf05b8cca).

  <a id="reading-method-capi_f7bcfdebf05b8cca"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.siphash48`](../../docs/core_catalog/bindings/hash.lm2#L169)

  Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash48`](../../docs/core_catalog/bindings/hash.lm2#L169):**

  ```lm2
  hash.apr_util\siphash48(input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-161)

  Источник: [apr_siphash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-118) · [LMX adapter: hash.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-147) · [apr_siphash.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-126) · [LMX adapter: hash.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5a5eeb223edae854).

  <a id="reading-method-capi_5a5eeb223edae854"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L376)

  Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L376):**

  ```lm2
  hash.apr_util\siphash48_auth(input_out input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-188)

  Источник: [apr_siphash.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-129) · [LMX adapter: hash.lm2:350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-350) · [apr_siphash.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-140) · [LMX adapter: hash.lm2:350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-350)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_806be4195b2a6f08).

  <a id="reading-method-capi_806be4195b2a6f08"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L398)

  Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный (APR_SIPHASH_KSIZE) secret key в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L398):**

  ```lm2
  hash.apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
  ```

  **Реализация C:** [apr_siphash.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-121)

  Источник: [apr_siphash.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-74) · [LMX adapter: hash.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-381) · [apr_siphash.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-87) · [LMX adapter: hash.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e9ac09439bcd11b0).

  <a id="reading-method-capi_e9ac09439bcd11b0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.adler32`](../../docs/core_catalog/bindings/hash.lm2#L491)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_adler32`](../../docs/core_catalog/bindings/hash.lm2#L491):**

  ```lm2
  hash.gb\adler32(input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function хеширования и контрольной суммы

  </details>

  **Реализация в заголовке:** [gb.h:7052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7052) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  Источник: [gb.h:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1750) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483) · [gb.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1756) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dc9af2074fe5918f).

  <a id="reading-method-capi_dc9af2074fe5918f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.crc32`](../../docs/core_catalog/bindings/hash.lm2#L497)

  **Форма вызова [`gb_crc32`](../../docs/core_catalog/bindings/hash.lm2#L497):**

  ```lm2
  hash.gb\crc32(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7220) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  Источник: [gb.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1758) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_291ed1376352032b).

  <a id="reading-method-capi_291ed1376352032b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.crc64`](../../docs/core_catalog/bindings/hash.lm2#L527)

  **Форма вызова [`gb_crc64`](../../docs/core_catalog/bindings/hash.lm2#L527):**

  ```lm2
  hash.gb\crc64(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7230) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  Источник: [gb.h:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1759) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b4cb6090b5de4c12).

  <a id="reading-method-capi_b4cb6090b5de4c12"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.fnv32`](../../docs/core_catalog/bindings/hash.lm2#L503)

  **Форма вызова [`gb_fnv32`](../../docs/core_catalog/bindings/hash.lm2#L503):**

  ```lm2
  hash.gb\fnv32(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7240) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  Источник: [gb.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1761) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cd6818a6f3f6d087).

  <a id="reading-method-capi_cd6818a6f3f6d087"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L509)

  **Форма вызова [`gb_fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L509):**

  ```lm2
  hash.gb\fnv32a(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7264) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  Источник: [gb.h:1763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1763) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_93e8ba0de736fdd8).

  <a id="reading-method-capi_93e8ba0de736fdd8"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.fnv64`](../../docs/core_catalog/bindings/hash.lm2#L533)

  **Форма вызова [`gb_fnv64`](../../docs/core_catalog/bindings/hash.lm2#L533):**

  ```lm2
  hash.gb\fnv64(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7252) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  Источник: [gb.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1762) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe81db9404371a7f).

  <a id="reading-method-capi_fe81db9404371a7f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L539)

  **Форма вызова [`gb_fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L539):**

  ```lm2
  hash.gb\fnv64a(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7276) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  Источник: [gb.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1764) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d219db477de9dadc).

  <a id="reading-method-capi_d219db477de9dadc"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.murmur32`](../../docs/core_catalog/bindings/hash.lm2#L516)

  Начальное значение по умолчанию 0x9747b28c. Примечание (счет): я предпочитаю использовать murmur64 для большинства хэшей.

  **Форма вызова [`gb_murmur32`](../../docs/core_catalog/bindings/hash.lm2#L516):**

  ```lm2
  hash.gb\murmur32(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7288) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  Источник: [gb.h:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1766) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483) · [gb.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1768) · [LMX adapter: hash.lm2:483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-483)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ea445baed02fcc86).

  <a id="reading-method-capi_ea445baed02fcc86"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L559)

  **Форма вызова [`gb_murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L559):**

  ```lm2
  hash.gb\murmur32_seed(input_data input_len input_seed)
  ```

  **Реализация в заголовке:** [gb.h:7291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7291) · [LMX adapter: hash.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-550)

  Источник: [gb.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1771) · [LMX adapter: hash.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-550)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ffec062d3029a113).

  <a id="reading-method-capi_ffec062d3029a113"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.murmur64`](../../docs/core_catalog/bindings/hash.lm2#L545)

  **Форма вызова [`gb_murmur64`](../../docs/core_catalog/bindings/hash.lm2#L545):**

  ```lm2
  hash.gb\murmur64(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7289) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  Источник: [gb.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1769) · [LMX adapter: hash.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_64d25dae16efa046).

  <a id="reading-method-capi_64d25dae16efa046"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L573)

  **Форма вызова [`gb_murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L573):**

  ```lm2
  hash.gb\murmur64_seed(input_data input_len input_seed)
  ```

  **Реализация в заголовке:** [gb.h:7338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7338) · [LMX adapter: hash.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-564)

  Источник: [gb.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1772) · [LMX adapter: hash.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-564)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_02a24b418363c8e0).

  <a id="reading-method-capi_02a24b418363c8e0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`hash.md4`](../../docs/core_catalog/bindings/hash.lm2#L292)

  Вычисление дайджеста MD4

  **Форма вызова [`apr_md4`](../../docs/core_catalog/bindings/hash.lm2#L292):**

  ```lm2
  hash.apr_util\md4(input_digest input_input input_inputLen)
  ```

  **Реализация C:** [apr_md4.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-280)

  Источник: [apr_md4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-120) · [LMX adapter: hash.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-282) · [apr_md4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-126) · [LMX adapter: hash.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2e62a922beaef536).

  <a id="reading-method-capi_2e62a922beaef536"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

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

- [`hash.XXH128`](../../docs/core_catalog/bindings/hash.lm2#L1888)

  Вычисляет битовый хеш 128 для `data` с помощью XXH3.

  **Результат:** Вычисленное значение 128-bit XXH3.

  **Форма вызова [`XXH128`](../../docs/core_catalog/bindings/hash.lm2#L1888):**

  ```lm2
  hash.xxhash_modern\XXH128(input_data input_len input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `data` и `data` + `len`  должна быть допустимой, читаемой и непрерывной. Однако если `len` — это `0`, `data` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:7328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7328) · [LMX adapter: hash.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1877)

  Источник: [xxhash.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1815) · [LMX adapter: hash.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1877) · [xxhash.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1831) · [LMX adapter: hash.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1877)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7da40c924800d3bd).

  <a id="reading-method-capi_7da40c924800d3bd"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1859)

  Вычисляет 128-битовый вариант без начального значения XXH3 из `data.`.

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  Битовый вариант 128 XXH3 имеет большую надежность, но имеет некоторые накладные расходы для более коротких входных данных.

  Это эквивалентно `XXH3_128bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

  **Форма вызова [`XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1859):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits(input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_128bits_withSeed(), XXH3_128bits_withSecret(): Другие варианты посева
  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:7292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7292) · [LMX adapter: hash.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1848)

  Источник: [xxhash.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1380) · [LMX adapter: hash.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1848) · [xxhash.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1398) · [LMX adapter: hash.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1848)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_43c05cb1f434a727).

  <a id="reading-method-capi_43c05cb1f434a727"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2700)

  Возвращает вычисленное хеш-значение XXH3 128-bit из `XXH3_state_t`.

  **Результат:** Вычисленное хэш-значение XXH3 128-bit для этого состояния.

  **Форма вызова [`XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2700):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_digest(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Вызов XXH3_128bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

  </details>

  **Реализация в заголовке:** [xxhash.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7377) · [LMX adapter: hash.lm2:2693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2693)

  Источник: [xxhash.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1549) · [LMX adapter: hash.lm2:2693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2693) · [xxhash.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1564) · [LMX adapter: hash.lm2:2693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2693)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9cd0c73b7a01d08f).

  <a id="reading-method-capi_9cd0c73b7a01d08f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1948)

  Вычисляет 128-битный вариант XXH3 с помощью специального "secret".

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  Для генерации хеша можно предоставить любой блок byte в виде "secret". Это затрудняет подготовку преднамеренного столкновения внешнему субъекту. Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).

  Однако качество секрета влияет на дисперсию алгоритма хеширования. Поэтому секрет _must_ выглядит как набор случайных byte. Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.

  Всякий раз, когда у вас есть сомнения относительно "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже). Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte. Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.

  Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

  **Форма вызова [`XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1948):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:7301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7301) · [LMX adapter: hash.lm2:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1926)

  Источник: [xxhash.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1419) · [LMX adapter: hash.lm2:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1926) · [xxhash.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1446) · [LMX adapter: hash.lm2:1926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1926)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4795460fc2bc5511).

  <a id="reading-method-capi_4795460fc2bc5511"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2016)

  Вычисляет 128-битовый вариант хэша XXH3 `data.`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2016):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_64bits_withSecretandSeed(): контракт тот же.

  </details>

  **Реализация в заголовке:** [xxhash.h:7319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7319) · [LMX adapter: hash.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2001)

  Источник: [xxhash.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1981) · [LMX adapter: hash.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2001) · [xxhash.h:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1996) · [LMX adapter: hash.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2001)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_25f409cf9aed049c).

  <a id="reading-method-capi_25f409cf9aed049c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1897)

  Вычисляет 128-битовый вариант хэша XXH3 `data.`.

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  **Форма вызова [`XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1897):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание:
  семя == 0 дает те же результаты, что и `XXH3_64bits`().

  Этот вариант генерирует пользовательский секрет «на лету» на основе секрета по умолчанию, измененного с использованием значения `seed`.

  Хотя эта операция выполняется достаточно быстро, учтите, что она не совсем бесплатна.

  см.: XXH3_128bits(), XXH3_128bits_withSecret(): Другие варианты посева
  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:7310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7310) · [LMX adapter: hash.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1877)

  Источник: [xxhash.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1399) · [LMX adapter: hash.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1877) · [xxhash.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1418) · [LMX adapter: hash.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1877)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c6ef21c21ae38a99).

  <a id="reading-method-capi_c6ef21c21ae38a99"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L1872)

  Вычисляет 64-битный вариант без начального значения XXH3 хэша `input.`.

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L1872):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits(input_input input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  примечание:
  Это эквивалентно `XXH3_64bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

  см.:
  XXH3_64bits_withSeed(), XXH3_64bits_withSecret(): Другие варианты посева
  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:6469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6469) · [LMX adapter: hash.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1863)

  Источник: [xxhash.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1127) · [LMX adapter: hash.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1863) · [xxhash.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1149) · [LMX adapter: hash.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1863)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ef396c0b182c0973).

  <a id="reading-method-capi_ef396c0b182c0973"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2711)

  Возвращает вычисленное хеш-значение XXH3 64-bit из `XXH3_state_t`.

  **Результат:** Вычисленное хеш-значение XXH3 64-bit для этого состояния.

  **Форма вызова [`XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2711):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_digest(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Вызов XXH3_64bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6877) · [LMX adapter: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

  Источник: [xxhash.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1342) · [LMX adapter: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704) · [xxhash.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1358) · [LMX adapter: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_51e31110af40536b).

  <a id="reading-method-capi_51e31110af40536b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1965)

  Вычисляет 64-битовый вариант XXH3 с помощью специального "secret".

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1965):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `data` и `data` + `len`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `data` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  Для генерации хеша можно предоставить любой блок byte в виде "secret". Это затрудняет подготовку преднамеренного столкновения внешнему субъекту. Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).

  Однако качество секрета влияет на дисперсию алгоритма хеширования. Поэтому секрет _must_ выглядит как набор случайных byte. Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.

  Если у вас есть сомнения по поводу "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже). Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte. Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.

  Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:6476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6476) · [LMX adapter: hash.lm2:1952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1952)

  Источник: [xxhash.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1186) · [LMX adapter: hash.lm2:1952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1952) · [xxhash.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1218) · [LMX adapter: hash.lm2:1952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1952)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_31b006cbd328e87a).

  <a id="reading-method-capi_31b006cbd328e87a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1997)

  Вычисляет 64/128-битовый вариант хэша XXH3 `data.`.

  **Форма вызова [`XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1997):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:6489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6489) · [LMX adapter: hash.lm2:1970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1970)

  Источник: [xxhash.h:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1942) · [LMX adapter: hash.lm2:1970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1970) · [xxhash.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1977) · [LMX adapter: hash.lm2:1970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1970)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_310372fd73f87f1f).

  <a id="reading-method-capi_310372fd73f87f1f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1912)

  Вычисляет 64-битовый вариант хеша XXH3 `input.`.

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1912):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако, если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  примечание:
  семя == 0 дает те же результаты, что и `XXH3_64bits`().

  Этот вариант генерирует пользовательский секрет «на лету» на основе секрета по умолчанию, измененного с использованием значения `seed`.

  Хотя эта операция выполняется достаточно быстро, учтите, что она не совсем бесплатна.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:6483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6483) · [LMX adapter: hash.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1901)

  Источник: [xxhash.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1151) · [LMX adapter: hash.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1901) · [xxhash.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1175) · [LMX adapter: hash.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1901)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_01157d8d3937b2a3).

  <a id="reading-method-capi_01157d8d3937b2a3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2064)

  **Форма вызова [`XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2064):**

  ```lm2
  hash.xxhash_modern\XXH3_combine16(input_dst input_h128)
  ```

  **Реализация в заголовке:** [xxhash.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [LMX adapter: hash.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2058)

  Источник: [xxhash.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [LMX adapter: hash.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2058)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_27070425e19cfa8f).

  <a id="reading-method-capi_27070425e19cfa8f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1647)

  **Форма вызова [`XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1647):**

  ```lm2
  hash.xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [LMX adapter: hash.lm2:1637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1637)

  Источник: [xxhash.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [LMX adapter: hash.lm2:1637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1637)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3a591be4f0b84629).

  <a id="reading-method-capi_3a591be4f0b84629"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2053)

  Получите секрет с высокой энтропией из любого пользовательского контента с именем customSeed.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  Сгенерированный секрет можно использовать в сочетании с function `*_withSecret()`.
  Варианты `_withSecret()` полезны для обеспечения более высокого уровня защиты, чем битовое начальное число 64, поскольку внешнему субъекту становится намного сложнее угадать, как повлиять на логику вычислений.

  function принимает на вход пользовательское начальное число любой длины и любого содержания и извлекает из него высокоэнтропийный секрет длиной `secretSize` в уже выделенный buffer `secretBuffer.`.

  Сгенерированный секрет затем можно использовать с любым вариантом `*_withSecret()`.
  function `XXH3_128bits_withSecret`(), `XXH3_64bits_withSecret`(),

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

  **Форма вызова [`XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2053):**

  ```lm2
  hash.xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
  ```

  <a id="worked-capi_8cc758caf46133f6"></a>
  **Пример на LMX · `XXH3_generateSecret`**

  Соберём входные данные для `XXH3_generateSecret` в одном описании метода.

  ```lm2
  ReadXXH3GenerateSecret:
      secretBuffer :@hash.xxhash_modern\XXH_NOESCAPE_void
      secretSize :size_t
      customSeed :@hash.xxhash_modern\XXH_NOESCAPE_const_void
      customSeedSize :size_t
      return: hash.xxhash_modern\XXH_errorcode
      run:
          return: hash.xxhash_modern\XXH3_generateSecret(secretBuffer secretSize customSeed customSeedSize)
  ```

  При вызове `run` получим значение типа `XXH_errorcode`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  XXH3_128bits_reset_withSecret() и `XXH3_64bits_reset_withSecret`() являются частью этого списка. Все они принимают parameter `secret`, который должен быть достаточно большим по соображениям реализации (>= `XXH3_SECRET_SIZE_MIN`)
  _and_  имеет очень высокую энтропию (состоит из byte случайного вида).
  Эти условия могут быть высокой планкой, поэтому для обеспечения надлежащего качества можно использовать `XXH3_generateSecret`().

  customSeed может быть чем угодно. Он может иметь любой размер, даже маленький, а его содержимое может быть каким угодно, даже исходниками "poor entropy" типа связки нулей. Тем не менее, полученный `secret` будет обладать всеми необходимыми качествами.

  предварительно:
  - `secretSize` должно быть >= `XXH3_SECRET_SIZE_MIN`
  - Когда `customSeedSize` > 0,  подает NULL как customSeed, это неопределенное поведение.

  Пример кода:

  </details>

  **Реализация в заголовке:** [xxhash.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7459) · [LMX adapter: hash.lm2:2034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2034)

  Источник: [xxhash.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1837) · [LMX adapter: hash.lm2:2034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2034) · [xxhash.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1895) · [LMX adapter: hash.lm2:2034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2034)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_8cc758caf46133f6).

  <a id="reading-method-capi_8cc758caf46133f6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2029)

  Создайте тот же секрет, что и варианты _withSeed().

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

  **Форма вызова [`XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2029):**

  ```lm2
  hash.xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7504) · [LMX adapter: hash.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2021)

  Источник: [xxhash.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1897) · [LMX adapter: hash.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2021) · [xxhash.h:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1935) · [LMX adapter: hash.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2021)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5022c866a9fdd82d).

  <a id="reading-method-capi_5022c866a9fdd82d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2398)

  Скалярный раунд для `XXH3_accumulate_512_scalar`().

  **Форма вызова [`XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2398):**

  ```lm2
  hash.xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это извлекается в отдельную function, поскольку путь NEON использует комбинацию NEON и скаляра.

  </details>

  **Реализация в заголовке:** [xxhash.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6050) · [LMX adapter: hash.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2386)

  Источник: [xxhash.h:6042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6042) · [LMX adapter: hash.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2386) · [xxhash.h:5359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5359) · [LMX adapter: hash.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2386)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6448734258aaab42).

  <a id="reading-method-capi_6448734258aaab42"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2381)

  **Форма вызова [`XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2381):**

  ```lm2
  hash.xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
  ```

  **Реализация в заголовке:** [xxhash.h:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6099) · [LMX adapter: hash.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2371)

  Источник: [xxhash.h:5363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5363) · [LMX adapter: hash.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2371)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_98ac6c434c155476).

  <a id="reading-method-capi_98ac6c434c155476"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2442)

  **Форма вызова [`XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2442):**

  ```lm2
  hash.xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [LMX adapter: hash.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2436)

  Источник: [xxhash.h:5969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [LMX adapter: hash.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_77b97ff98d564099).

  <a id="reading-method-capi_77b97ff98d564099"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2448)

  **Форма вызова [`XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2448):**

  ```lm2
  hash.xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [LMX adapter: hash.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2436)

  Источник: [xxhash.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [LMX adapter: hash.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_44822593dd8f2a21).

  <a id="reading-method-capi_44822593dd8f2a21"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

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

- [`hash.XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1177)

  Немного медленнее, чем XXH3_mix16B, но лучше обрабатывает умножение на ноль.

  **Форма вызова [`XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1177):**

  ```lm2
  hash.xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [LMX adapter: hash.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1165)

  Источник: [xxhash.h:7060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7060) · [LMX adapter: hash.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1165) · [xxhash.h:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [LMX adapter: hash.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1165)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_53d980204113a47b).

  <a id="reading-method-capi_53d980204113a47b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1469)

  **Форма вызова [`XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1469):**

  ```lm2
  hash.xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
  ```

  **Реализация в заголовке:** [xxhash.h:7268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [LMX adapter: hash.lm2:1453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1453)

  Источник: [xxhash.h:7268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [LMX adapter: hash.lm2:1453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1453)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_20769341237e24ab).

  <a id="reading-method-capi_20769341237e24ab"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1280)

  **Форма вызова [`XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1280):**

  ```lm2
  hash.xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
  ```

  **Реализация в заголовке:** [xxhash.h:6444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [LMX adapter: hash.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1264)

  Источник: [xxhash.h:6444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [LMX adapter: hash.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1264)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e9ee42fa35beceed).

  <a id="reading-method-capi_e9ee42fa35beceed"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2269)

  **Форма вызова [`XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2269):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [LMX adapter: hash.lm2:2259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2259)

  Источник: [xxhash.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [LMX adapter: hash.lm2:2259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2259)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_009908897a03fa16).

  <a id="reading-method-capi_009908897a03fa16"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2283)

  **Форма вызова [`XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2283):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [LMX adapter: hash.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2273)

  Источник: [xxhash.h:5039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [LMX adapter: hash.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2273)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ff23e62f65cba257).

  <a id="reading-method-capi_ff23e62f65cba257"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2310)

  **Форма вызова [`XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2310):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  Источник: [xxhash.h:5822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_84074c1a3f10fcbd).

  <a id="reading-method-capi_84074c1a3f10fcbd"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2319)

  **Форма вызова [`XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2319):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  Источник: [xxhash.h:5758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b3990102f9dfc80d).

  <a id="reading-method-capi_b3990102f9dfc80d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2329)

  Цикл массовой обработки для NEON и WASM SIMD128..

  **Форма вызова [`XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2329):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Путь кода NEON на самом деле частично скалярен при работе на AArch64. Это сделано для оптимизации конвейерной обработки и может обеспечить ускорение до 15% в зависимости от CPU, а также устраняет некоторые проблемы с генерацией кода GCC.

  см.: XXH3_NEON_LANES для настройки и подробностей об этой оптимизации.

  Длинное умножение 32 на 64-bit NEON использует половину вектора целых чисел 32 вместо других платформ, которые маскируют полные векторы 64-bit, поэтому настройка более сложна, чем просто сдвиг вправо.

  Дополнительно есть оптимизация для полос 4, сразу отмеченная ниже.

  Поскольку, как уже говорилось, наиболее оптимальное количество дорожек для Cortex — это 6, должны быть *три* версии операции накопления, используемые для оставшихся полос 2.

  SIMD128 из WASM использует полифил arm_neon.h от SIMDe, поскольку внутренние функции почти идеально перекрываются.

  </details>

  **Реализация в заголовке:** [xxhash.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  Источник: [xxhash.h:5366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5366) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301) · [xxhash.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b90b02e689959003).

  <a id="reading-method-capi_b90b02e689959003"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2338)

  **Форма вызова [`XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2338):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  Источник: [xxhash.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_16f86657219c14ca).

  <a id="reading-method-capi_16f86657219c14ca"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2348)

  Обрабатывает блок byte данных 64, используя скалярный путь.

  **Форма вызова [`XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2348):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  Источник: [xxhash.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6068) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301) · [xxhash.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_69c5d7cbfa131357).

  <a id="reading-method-capi_69c5d7cbfa131357"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2297)

  **Форма вызова [`XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2297):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [LMX adapter: hash.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2287)

  Источник: [xxhash.h:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [LMX adapter: hash.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2287)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ee446b46233021e8).

  <a id="reading-method-capi_ee446b46233021e8"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2357)

  **Форма вызова [`XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2357):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  Источник: [xxhash.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_486603fd17bff0c3).

  <a id="reading-method-capi_486603fd17bff0c3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2366)

  **Форма вызова [`XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2366):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  Источник: [xxhash.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [LMX adapter: hash.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3316b566f7ea1fc2).

  <a id="reading-method-capi_3316b566f7ea1fc2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2496)

  **Форма вызова [`XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2496):**

  ```lm2
  hash.xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
  ```

  **Реализация в заголовке:** [xxhash.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [LMX adapter: hash.lm2:2485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2485)

  Источник: [xxhash.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [LMX adapter: hash.lm2:2485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2485)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fdb288837f209c2b).

  <a id="reading-method-capi_fdb288837f209c2b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2547)

  Обрабатывает большой ввод для XXH3_update() и XXH3_digest_long().

  **Результат:** pointer за концом `input` после обработки

  **Форма вызова [`XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2547):**

  ```lm2
  hash.xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от XXH3_hashLong_internal_loop(), он может обрабатывать данные, перекрывающие блок.

  </details>

  **Реализация в заголовке:** [xxhash.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [LMX adapter: hash.lm2:2524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2524)

  Источник: [xxhash.h:6679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6679) · [LMX adapter: hash.lm2:2524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2524) · [xxhash.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [LMX adapter: hash.lm2:2524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2524)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e7984b148d43d0c5).

  <a id="reading-method-capi_e7984b148d43d0c5"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1259)

  Для производительности важно, чтобы XXH3_hashLong() не был встроенным.

  **Форма вызова [`XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1259):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [LMX adapter: hash.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1244)

  Источник: [xxhash.h:7204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7204) · [LMX adapter: hash.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1244) · [xxhash.h:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [LMX adapter: hash.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1244)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_02d8281e49532d2b).

  <a id="reading-method-capi_02d8281e49532d2b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1385)

  **Форма вызова [`XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1385):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:7189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [LMX adapter: hash.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1369)

  Источник: [xxhash.h:7189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [LMX adapter: hash.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1369)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fcd11e7c70ed856a).

  <a id="reading-method-capi_fcd11e7c70ed856a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1240)

  Для производительности важно передать compiler `secretLen` (когда он статический), чтобы он мог правильно оптимизировать векторизованный цикл.

  **Форма вызова [`XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1240):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда размер секрета неизвестен или на GCC 12 , где смесь NO_INLINE и FORCE_INLINE ломается -Ог, это XXH_NO_INLINE.

  </details>

  **Реализация в заголовке:** [xxhash.h:7225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [LMX adapter: hash.lm2:1224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1224)

  Источник: [xxhash.h:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7217) · [LMX adapter: hash.lm2:1224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1224) · [xxhash.h:7225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [LMX adapter: hash.lm2:1224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1224)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7f263453e6c959d1).

  <a id="reading-method-capi_7f263453e6c959d1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1489)

  Для производительности важно, чтобы XXH3_hashLong не был встроенным.

  **Форма вызова [`XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1489):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:7256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [LMX adapter: hash.lm2:1474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1474)

  Источник: [xxhash.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7252) · [LMX adapter: hash.lm2:1474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1474) · [xxhash.h:7256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [LMX adapter: hash.lm2:1474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1474)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3fb5303517e81f0f).

  <a id="reading-method-capi_3fb5303517e81f0f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1219)

  **Форма вызова [`XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1219):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
  ```

  **Реализация в заголовке:** [xxhash.h:7235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [LMX adapter: hash.lm2:1204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1204)

  Источник: [xxhash.h:7235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [LMX adapter: hash.lm2:1204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1204)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4ea75fb72662fd0d).

  <a id="reading-method-capi_4ea75fb72662fd0d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1324)

  С точки зрения производительности предпочтительно, чтобы XXH3_hashLong не был встроенным, поскольку это приводит к уменьшению размера function для небольших данных и упрощению кэширования инструкций. Обратите внимание, что внутри этой function no_inline мы встраиваем внутренний цикл и предоставляем статически определенный секретный размер, позволяющий оптимизировать векторный цикл.

  **Форма вызова [`XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1324):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:6389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [LMX adapter: hash.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1307)

  Источник: [xxhash.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6382) · [LMX adapter: hash.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1307) · [xxhash.h:6389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [LMX adapter: hash.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1307)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0846ae7fdf1b4dcf).

  <a id="reading-method-capi_0846ae7fdf1b4dcf"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1364)

  **Форма вызова [`XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1364):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [LMX adapter: hash.lm2:1348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1348)

  Источник: [xxhash.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [LMX adapter: hash.lm2:1348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1348)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_19518f19c39acde7).

  <a id="reading-method-capi_19518f19c39acde7"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1303)

  Для производительности важно передавать размер секрета (когда он статический), чтобы compiler мог правильно оптимизировать векторизованный цикл. Это существенно влияет на производительность ключей "medium" (<1 KB)  при использовании набора инструкций AVX. Когда размер секрета неизвестен или на GCC 12 , где сочетание NO_INLINE и FORCE_INLINE нарушается - да, это XXH_NO_INLINE.

  **Форма вызова [`XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1303):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [LMX adapter: hash.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1285)

  Источник: [xxhash.h:6367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6367) · [LMX adapter: hash.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1285) · [xxhash.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [LMX adapter: hash.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1285)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_76e4fd68840a20c2).

  <a id="reading-method-capi_76e4fd68840a20c2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1343)

  Для производительности важно, чтобы XXH3_hashLong не был встроенным.

  **Форма вызова [`XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1343):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:6431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [LMX adapter: hash.lm2:1328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1328)

  Источник: [xxhash.h:6427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6427) · [LMX adapter: hash.lm2:1328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1328) · [xxhash.h:6431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [LMX adapter: hash.lm2:1328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1328)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4dde472568b38433).

  <a id="reading-method-capi_4dde472568b38433"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1448)

  Создайте собственный ключ на основе изменения XXH3_kSecret по умолчанию с начальным значением, а затем используйте этот ключ для хеширования в длинном режиме.

  **Форма вызова [`XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1448):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта операция выполняется достаточно быстро, но, тем не менее, требует немного времени.
  Старайтесь избегать этого, когда это возможно (обычно, когда семя == 0).

  Для производительности важно, чтобы XXH3_hashLong не был встроенным. Не знаю почему (может быть, cache-память?), но разница большая и легко измеримая.

  </details>

  **Реализация в заголовке:** [xxhash.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [LMX adapter: hash.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1431)

  Источник: [xxhash.h:6396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6396) · [LMX adapter: hash.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1431) · [xxhash.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [LMX adapter: hash.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1431)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7f1d4dd4cfe24ed5).

  <a id="reading-method-capi_7f1d4dd4cfe24ed5"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2519)

  **Форма вызова [`XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2519):**

  ```lm2
  hash.xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [LMX adapter: hash.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2501)

  Источник: [xxhash.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [LMX adapter: hash.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2501)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_524586ba69016a24).

  <a id="reading-method-capi_524586ba69016a24"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2092)

  Допущение: размер `secret` >= XXH3_SECRET_SIZE_MIN.

  **Форма вызова [`XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2092):**

  ```lm2
  hash.xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  Источник: [xxhash.h:7041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7041) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080) · [xxhash.h:7045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7dd0123d5a75a41e).

  <a id="reading-method-capi_7dd0123d5a75a41e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2134)

  **Форма вызова [`XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2134):**

  ```lm2
  hash.xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  Источник: [xxhash.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1bb641face33291c).

  <a id="reading-method-capi_1bb641face33291c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1539)

  **Форма вызова [`XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1539):**

  ```lm2
  hash.xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [LMX adapter: hash.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1525)

  Источник: [xxhash.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [LMX adapter: hash.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1525)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ee8fec7c4c35458e).

  <a id="reading-method-capi_ee8fec7c4c35458e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1567)

  **Форма вызова [`XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1567):**

  ```lm2
  hash.xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [LMX adapter: hash.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1553)

  Источник: [xxhash.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [LMX adapter: hash.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1553)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_83f58f6ceabf9915).

  <a id="reading-method-capi_83f58f6ceabf9915"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1549)

  **Форма вызова [`XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1549):**

  ```lm2
  hash.xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [LMX adapter: hash.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1525)

  Источник: [xxhash.h:7076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [LMX adapter: hash.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1525)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_14073a38494508fb).

  <a id="reading-method-capi_14073a38494508fb"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1578)

  Для ключей среднего диапазона XXH3 использует вариант Mum-hash.

  **Форма вызова [`XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1578):**

  ```lm2
  hash.xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [LMX adapter: hash.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1553)

  Источник: [xxhash.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4838) · [LMX adapter: hash.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1553) · [xxhash.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [LMX adapter: hash.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1553)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_678646b6106d5e10).

  <a id="reading-method-capi_678646b6106d5e10"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2103)

  ======================================= XXH3 128 bits (также известный как вариант XXH128) ========================================== XXH3 с bit 128 имеет лучшее смешивание и прочность, чем вариант с bit 64, даже не считая значительно большего размер вывода.

  **Форма вызова [`XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2103):**

  ```lm2
  hash.xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например, предпринимаются дополнительные шаги для уменьшения коллизий, зависящих от начального числа, во входных данных 17-240 byte (см. XXH3_mix16B и XXH128_mix32B). Обратите внимание, что эти шаги только смягчают, но не устраняют проблему: см. DISCLAIMER над XXH3_mix16B(), чтобы узнать о случаях, когда проблема решается.

  Эта сила, естественно, достигается за счет некоторой скорости, особенно на коротких дистанциях. Обратите внимание, что более длинные хэши работают примерно так же быстро, как битовая версия 64, поскольку в ней используется лишь небольшая модификация битового цикла 64.

  XXH128 также больше ориентирован на битовые машины 64. Для хэша _128-bit_ на bit 32 это по-прежнему очень быстро (обычно он очищает XXH64).

  </details>

  **Реализация в заголовке:** [xxhash.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  Источник: [xxhash.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6894) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080) · [xxhash.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_88193e53ee1f0912).

  <a id="reading-method-capi_88193e53ee1f0912"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2143)

  При очень коротких длинах входных данных недостаточно, чтобы полностью скрыть секреты или использовать весь секрет.

  **Форма вызова [`XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2143):**

  ```lm2
  hash.xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кроме того, мы можем выполнить лишь ограниченное количество микширований, прежде чем это существенно повлияет на производительность.

  Поэтому мы используем разные разделы секрета и всегда смешиваем два секретных образца с XOR. Это не должно влиять на производительность вариантов без семян или withSeed, поскольку все _should_ постоянно сворачивается современными compiler.

  Смешение XOR скрывает отдельные части секрета и увеличивает энтропию.

  Это добавляет дополнительный уровень прочности для пользовательских секретов.

  </details>

  **Реализация в заголовке:** [xxhash.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  Источник: [xxhash.h:4669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4669) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123) · [xxhash.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_cde1f4dee991ba72).

  <a id="reading-method-capi_cde1f4dee991ba72"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2111)

  **Форма вызова [`XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2111):**

  ```lm2
  hash.xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  Источник: [xxhash.h:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_437281d0da59dca0).

  <a id="reading-method-capi_437281d0da59dca0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2151)

  **Форма вызова [`XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2151):**

  ```lm2
  hash.xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  Источник: [xxhash.h:4708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_561892d5a185d67b).

  <a id="reading-method-capi_561892d5a185d67b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2119)

  **Форма вызова [`XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2119):**

  ```lm2
  hash.xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  Источник: [xxhash.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [LMX adapter: hash.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2080)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_70ecacebdba8189f).

  <a id="reading-method-capi_70ecacebdba8189f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2159)

  **Форма вызова [`XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2159):**

  ```lm2
  hash.xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  Источник: [xxhash.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [LMX adapter: hash.lm2:2123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2123)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5c48a76a328d1805).

  <a id="reading-method-capi_5c48a76a328d1805"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1520)

  DISCLAIMER: путь кода среднего размера, построенный на XXH3_mix16B() (длины от 17 до 240), имеет известные проблемы с коллизиями. XXH3 — это некриптографический хеш: устойчивость к коллизиям не является одной из его гарантий, а начальное число (или пользовательский секрет) только делает преднамеренные коллизии *усложняющими*, но не является границей безопасности. Тем не менее, эти недостатки документированы здесь, чтобы пользователи, полагающиеся на начальное значение низкой вероятности столкновения для каждой пары, знали, чего ожидать.

  **Форма вызова [`XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1520):**

  ```lm2
  hash.xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1) XXH3_mul128_fold64()  не разделяет дополняемые множимые.
  По модулю 2^128 и с s = a + b + 1 :
  (~a) * (~b) == a*b + s - (s + 1) * 2^64, поэтому младшая половина произведения получает `s`, а старшая половина теряет `s`.
  Поскольку цепочки переноса короткие, обе половины довольно часто меняют одни и те же bit, оставляя их xor ("fold") неизменным с вероятностью ~2^-27 вместо идеального 2^-64. Дополнение к одному множимому ведет себя таким же образом.

  Следствие для XXH3_64bits(): для любой длины в [32, 240], два сообщения, отличающиеся только дополнением своих первых 8 (или первых 16) byte, конфликтуют с вероятностью ~2^-27 по равномерно случайному секрету. Вариант _withSeed также затрагивается, но вероятность его коллизии зависит от выбранной пары, поскольку битовое начальное число 64 создает структурированный секрет.
  Было измерено, что фиксированная пара сталкивается с вероятностью ~ 2^-21 из-за случайных начальных чисел. Это наблюдаемый результат, а не известная верхняя граница.

  Последствие для XXH128(): XXH128_mix32B()  смешивает каждый фрагмент byte 16 во второй раз как необработанную сумму bit 64, что обычно нарушает приведенный выше шаблон.
  Но эта сумма *также* инвариантна относительно дополнения, когда w0 + w1 == 2^64 - 1, , и при этом дополнительном ограничении обе выходные половины сталкиваются одновременно, опять же с вероятностью ~2^-27 по равномерно случайному секрету. Это также влияет на посеянный вариант, и его точная вероятность также может зависеть от выбранной пары.
  Таким образом, битовый вариант 128 невосприимчив к _not_, вопреки тому, что считалось ранее, и его эффективный запас здесь (2^-27 против идеального 2^-128) даже тоньше, чем у битового 64.

  Подробный анализ и измерения в
  Мультиколлизии, зависящие от https://github.com/Cyan4973/xxHash/issues/1127 .

  2) *seed*, из-за умножения на ноль: когда одно из двух множимых ниже равно нулю, весь фрагмент byte 16 перестает участвовать в хеше, поэтому все фрагменты, имеющие это свойство, сталкиваются.
  Для случайных входных данных это 1 в 2^63 вероятность отмены последовательных byte 8 в function, вызываемой не более 16 раз за хэш, следовательно, по существу недостижимой случайно. Но он легко доступен злоумышленнику, знающему секрет (т. е. незаданные варианты). Для сравнения, классический UMAC принимает 1 в 2^31, вероятность того, что последовательные byte 4 отменят секрет произвольное количество раз (адресуется для длинных входных данных в XXH3_accumulate_512).

  Ничто из вышеперечисленного не может быть исправлено без изменения XXH3_mix16B(), которое изменит каждое значение хеш-function в диапазоне [17, 240] range], а выходные значения XXH3 теперь заморожены. Поэтому, если для вашего варианта использования важна устойчивость к состязательным столкновениям, используйте вместо этого криптографический хэш или MAC.

  </details>

  **Реализация в заголовке:** [xxhash.h:4806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [LMX adapter: hash.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1507)

  Источник: [xxhash.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4751) · [LMX adapter: hash.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1507) · [xxhash.h:4806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [LMX adapter: hash.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1507)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0c5cf4aec90544bc).

  <a id="reading-method-capi_0c5cf4aec90544bc"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1502)

  **Форма вызова [`XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1502):**

  ```lm2
  hash.xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [LMX adapter: hash.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1494)

  Источник: [xxhash.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [LMX adapter: hash.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1494)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c77c83efa63e8677).

  <a id="reading-method-capi_c77c83efa63e8677"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_de4f1a92b1b8b1e1)

  **Форма вызова `XXH3_scrambleAcc_avx2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)

  Источник: [xxhash.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_de4f1a92b1b8b1e1).

  <a id="reading-method-capi_de4f1a92b1b8b1e1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b727f5634931d72b)

  XXH3_scrambleAcc: шифрует аккумуляторы для улучшения смешивания.

  **Форма вызова `XXH3_scrambleAcc_avx512`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Умножение не идеально, как объяснил Google в HighwayHash:

  // Умножение смешивает/перемешивает byte 0-7  результата bit 64 в // различной степени. В порядке убывания качества byte // 3 4 2 5 1 6 0 7  имеют качество 228 224 164 160 100 96 36 32.
  // Как и ожидалось, верхние и нижние byte намного хуже.

  Источник: https://github.com/google/highwayhash/blob/0aaf66b/highwayhash/hh_avx2.h#L291

  Поскольку наш алгоритм использует псевдослучайный секрет для добавления некоторой дисперсии в смесь, нам не нужно (или мы не хотим) смешивать так часто или так часто, как это делает HighwayHash.

  Это не так сложно, как XXH3_accumulate, но все равно написано в SIMD, чтобы избежать извлечения.

  Эту подпрограмму используют как XXH3_64bits, так и XXH3_128bits.

  </details>

  **Реализация в заголовке:** [xxhash.h:5089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5089) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211)

  Источник: [xxhash.h:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5067) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211) · [xxhash.h:5089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5089) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b727f5634931d72b).

  <a id="reading-method-capi_b727f5634931d72b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e30849b89f0144a5)

  **Форма вызова `XXH3_scrambleAcc_lasx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)

  Источник: [xxhash.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e30849b89f0144a5).

  <a id="reading-method-capi_e30849b89f0144a5"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1680c2be9980631b)

  **Форма вызова `XXH3_scrambleAcc_lsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)

  Источник: [xxhash.h:5792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1680c2be9980631b).

  <a id="reading-method-capi_1680c2be9980631b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b880b90303149929)

  **Форма вызова `XXH3_scrambleAcc_neon`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)

  Источник: [xxhash.h:5519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b880b90303149929).

  <a id="reading-method-capi_b880b90303149929"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_97f4f147cc069c63)

  **Форма вызова `XXH3_scrambleAcc_rvv`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)

  Источник: [xxhash.h:5939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_97f4f147cc069c63).

  <a id="reading-method-capi_97f4f147cc069c63"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2254)

  Перемешивает аккумуляторы после прочтения большого фрагмента.

  **Форма вызова [`XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2254):**

  ```lm2
  hash.xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [LMX adapter: hash.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2245)

  Источник: [xxhash.h:6117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6117) · [LMX adapter: hash.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2245) · [xxhash.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [LMX adapter: hash.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2245)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_31f0167e709bb7ef).

  <a id="reading-method-capi_31f0167e709bb7ef"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d523b2b61a48315e)

  **Форма вызова `XXH3_scrambleAcc_sse2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)

  Источник: [xxhash.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d523b2b61a48315e).

  <a id="reading-method-capi_d523b2b61a48315e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6cebb4ceafdbe727)

  **Форма вызова `XXH3_scrambleAcc_vsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)

  Источник: [xxhash.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6cebb4ceafdbe727).

  <a id="reading-method-capi_6cebb4ceafdbe727"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L2838)

  Вычисляет длинное умножение 32 на 64-bit.

  **Результат:** 64-битовое произведение младших bit 32 `x` и `y.`

  **Форма вызова [`XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L2838):**

  ```lm2
  hash.xxhash_modern\XXH_mult32to64(input_x input_y)
  ```

  <a id="worked-capi_fc3a42549028395c"></a>
  **Пример на LMX · `XXH_mult32to64`**

  Соберём входные данные для `XXH_mult32to64` в одном описании метода.

  ```lm2
  ReadXXHMult32to64:
      x :hash.xxhash_modern\xxh_u64
      y :hash.xxhash_modern\xxh_u64
      return: hash.xxhash_modern\xxh_u64
      run:
          return: hash.xxhash_modern\XXH_mult32to64(x y)
  ```

  При вызове `run` получим значение типа `xxh_u64`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализовано в виде макроса.

  Обертывает `__emulu` на MSVC x86, потому что он имеет тенденцию вызывать `__allmul`, когда в этом нет необходимости (но в любом случае это не обязательно, речь идет об инструкциях 7 для выполнения умножения 64x64...). Поскольку мы знаем, что _always_ выдаст `MULL`, мы используем его вместо обычного method.

  Если вы компилируете для таких платформ, как Thumb-1, и у вас нет лучшего варианта, вы также можете написать здесь свою собственную длинную процедуру умножения.

  </details>

  **Реализация в заголовке:** [xxhash.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [LMX adapter: hash.lm2:2830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2830)

  Источник: [xxhash.h:4433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4433) · [LMX adapter: hash.lm2:2830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2830) · [xxhash.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [LMX adapter: hash.lm2:2830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2830)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fc3a42549028395c).

  <a id="reading-method-capi_fc3a42549028395c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L2826)

  В XXH3_scalarRound(), GCC  и Clang есть аналогичная проблема с кодогенерацией, когда они выдают лишнюю mask и полное умножение-сложение 64-bit (MADD X-форма).

  **Форма вызова [`XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L2826):**

  ```lm2
  hash.xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хотя это может показаться не таким уж большим, поскольку AArch64 представляет собой 64-битную архитектуру, только большие проекты Cortex имеют полный 64-битный множитель.

  На маленьких ядрах используется меньший множитель 32, а полные множители 64 расширяются до 2-3  в микрокоде. Это имеет серьезный штраф в виде циклов задержки до 4 и циклов остановки 2 в конвейере умножения.

  К счастью, AArch64 по-прежнему предоставляет длинное сложение умножения 32 (UMADDL), которое не имеет этого недостатка и автоматически выполняет mask.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [LMX adapter: hash.lm2:2817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2817) · [xxhash.h:6036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6036) · [LMX adapter: hash.lm2:2817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2817)

  Источник: [xxhash.h:6012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6012) · [LMX adapter: hash.lm2:2817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2817) · [xxhash.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [LMX adapter: hash.lm2:2817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2817)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_afa73e02fa14ab14).

  <a id="reading-method-capi_afa73e02fa14ab14"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1119)

  **Форма вызова [`XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1119):**

  ```lm2
  hash.xxhash_modern\XXH_readBE32(input_memPtr)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [LMX adapter: hash.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1114) · [xxhash.h:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2886) · [LMX adapter: hash.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1114)

  Источник: [xxhash.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [LMX adapter: hash.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1114)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_07fa92b2f3cf2af4).

  <a id="reading-method-capi_07fa92b2f3cf2af4"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1134)

  **Форма вызова [`XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1134):**

  ```lm2
  hash.xxhash_modern\XXH_readBE64(input_memPtr)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [LMX adapter: hash.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1129) · [xxhash.h:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3455) · [LMX adapter: hash.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1129)

  Источник: [xxhash.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [LMX adapter: hash.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1129)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2f5aee7c7a1cd1de).

  <a id="reading-method-capi_2f5aee7c7a1cd1de"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1125)

  XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

  **Форма вызова [`XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1125):**

  ```lm2
  hash.xxhash_modern\XXH_readLE32(input_memPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это идеально подходит для старых compiler, которые не встраивают memcpy.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [LMX adapter: hash.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1114) · [xxhash.h:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2881) · [LMX adapter: hash.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1114)

  Источник: [xxhash.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2855) · [LMX adapter: hash.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1114) · [xxhash.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [LMX adapter: hash.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1114)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5e1ac1ea1e2590ef).

  <a id="reading-method-capi_5e1ac1ea1e2590ef"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1398)

  **Форма вызова [`XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1398):**

  ```lm2
  hash.xxhash_modern\XXH_readLE32_align(input_ptr input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [LMX adapter: hash.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1390)

  Источник: [xxhash.h:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [LMX adapter: hash.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1390)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_804afe076de25b07).

  <a id="reading-method-capi_804afe076de25b07"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1140)

  XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

  **Форма вызова [`XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1140):**

  ```lm2
  hash.xxhash_modern\XXH_readLE64(input_memPtr)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [LMX adapter: hash.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1129) · [xxhash.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3450) · [LMX adapter: hash.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1129)

  Источник: [xxhash.h:3420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3420) · [LMX adapter: hash.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1129) · [xxhash.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [LMX adapter: hash.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1129)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fe72815877933aa8).

  <a id="reading-method-capi_fe72815877933aa8"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1410)

  **Форма вызова [`XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1410):**

  ```lm2
  hash.xxhash_modern\XXH_readLE64_align(input_ptr input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [LMX adapter: hash.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1402)

  Источник: [xxhash.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [LMX adapter: hash.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1402)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2f93d7b29162ead5).

  <a id="reading-method-capi_2f93d7b29162ead5"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2075)

  **Форма вызова [`XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2075):**

  ```lm2
  hash.xxhash_modern\XXH_writeLE64(input_dst input_v64)
  ```

  **Реализация в заголовке:** [xxhash.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [LMX adapter: hash.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)

  Источник: [xxhash.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [LMX adapter: hash.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ae623d17919ef79c).

  <a id="reading-method-capi_ae623d17919ef79c"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2410)

  **Форма вызова [`XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2410):**

  ```lm2
  hash.xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [LMX adapter: hash.lm2:2403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2403)

  Источник: [xxhash.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [LMX adapter: hash.lm2:2403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2403)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2c812dbc84f99651).

  <a id="reading-method-capi_2c812dbc84f99651"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2421)

  **Форма вызова [`XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2421):**

  ```lm2
  hash.xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [LMX adapter: hash.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2414)

  Источник: [xxhash.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [LMX adapter: hash.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2414)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1033cd4bc5d1d922).

  <a id="reading-method-capi_1033cd4bc5d1d922"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2432)

  **Форма вызова [`XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2432):**

  ```lm2
  hash.xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [LMX adapter: hash.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2425)

  Источник: [xxhash.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [LMX adapter: hash.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2425)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ff8234e5a59128ac).

  <a id="reading-method-capi_ff8234e5a59128ac"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 32-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 32-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash.XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1426)

  Вычисляет битовый хэш 32 для `input` с помощью xxHash32.

  **Результат:** Вычисленное значение 32-bit xxHash32.

  **Форма вызова [`XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1426):**

  ```lm2
  hash.xxhash_modern\XXH32(input_input input_length input_seed)
  ```

  <a id="worked-capi_327485432ae5d732"></a>
  **Пример на LMX · `XXH32`**

  data содержит ровно три bytes abc. Seed, начальное значение выбранного hash algorithm, здесь равен нулю.

  ```lm2
  data :[]uchar [97 98 99]
  hash.xxhash_modern\XXH32(@data[0] 3 0)
  ```

  XXH32 выдаёт 32-bit hash. Совпавший hash помогает найти кандидата, но после него keys всё равно сравнивают полностью.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3207) · [LMX adapter: hash.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1415)

  Источник: [xxhash.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-628) · [LMX adapter: hash.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1415) · [xxhash.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-644) · [LMX adapter: hash.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1415)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_327485432ae5d732).

  <a id="reading-method-capi_327485432ae5d732"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

  <a id="scenario-xxhash-binary-length"></a>
  **Хешировать байты после нулевого значения**

  Возьмём четыре байта: a, b, 0 и c. Передадим XXH32 явную длину, чтобы нулевой байт не обрезал сообщение как строковый терминатор.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"

  XxhashBinaryLength:
      return: int
      run:
          known :[]char "abc"
          bytes :[]uchar [97 98 0 99]
          hash.xxhash_modern\XXH32_hash_t:
              whole := hash.XXH32(@bytes[0] 4 0)
              prefix := hash.XXH32(@bytes[0] 2 0)
          if: whole = prefix || hash.XXH32(@known[0] 3 0) != 0x32d153ff
              return: 1
          if: hash.XXH32(@bytes[0] 4 42) = whole
              return: 1
          standard.puts("xxhash-binary-length: ok")
          return: 0
  ```

  Хеш четырёх байтов отличается от хеша первых двух. Дополнительный известный вектор «abc» даёт 0x32D153FF при seed=0.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.lm3&lang=ru&ref=main#line-1)

- [`hash.XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2467)

  Потребляет блок данных для XXH32().

  **Результат:** конечный pointer ввода.

  **Форма вызова [`XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2467):**

  ```lm2
  hash.xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [LMX adapter: hash.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2453)

  Источник: [xxhash.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3030) · [LMX adapter: hash.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2453) · [xxhash.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [LMX adapter: hash.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2453)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5218d1d4ff9231ce).

  <a id="reading-method-capi_5218d1d4ff9231ce"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2772)

  Возвращает рассчитанное значение хеш-функции из `XXH32_state_t`.

  **Результат:** Вычисленное значение 32-bit xxHash32 из этого состояния.

  **Форма вызова [`XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2772):**

  ```lm2
  hash.xxhash_modern\XXH32_digest(input_statePtr)
  ```

  <a id="worked-capi_b75898e006e14d91"></a>
  **Пример на LMX · `XXH32_digest`**

  state успешно сброшен с seed 0; first содержит a, second — bc.

  ```lm2
  state :@hash.xxhash_modern\XXH32_state_t hash.xxhash_modern\XXH32_createState()
  hash.xxhash_modern\XXH32_reset(state 0)
  first :[]uchar [97]
  second :[]uchar [98 99]
  hash.xxhash_modern\XXH32_update(state @first[0] 1)
  hash.xxhash_modern\XXH32_update(state @second[0] 2)
  hash.xxhash_modern\XXH32_digest(state)
  ```

  После успешных updates итог равен one-shot hash bytes abc. Границы кусков не меняют сообщение; другой порядок bytes меняет его.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Вызов XXH32_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3305) · [LMX adapter: hash.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2765)

  Источник: [xxhash.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-731) · [LMX adapter: hash.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2765) · [xxhash.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-747) · [LMX adapter: hash.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2765)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b75898e006e14d91).

  <a id="reading-method-capi_b75898e006e14d91"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2176)

  **Форма вызова [`XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2176):**

  ```lm2
  hash.xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [LMX adapter: hash.lm2:2164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2164)

  Источник: [xxhash.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [LMX adapter: hash.lm2:2164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2164)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4857118e968f6b43).

  <a id="reading-method-capi_4857118e968f6b43"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2783)

  Объединяет дорожки аккумулятора для XXH32().

  **Форма вызова [`XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2783):**

  ```lm2
  hash.xxhash_modern\XXH32_mergeAccs(input_acc)
  ```

  **Реализация в заголовке:** [xxhash.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [LMX adapter: hash.lm2:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2777)

  Источник: [xxhash.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3059) · [LMX adapter: hash.lm2:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2777) · [xxhash.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [LMX adapter: hash.lm2:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2777)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e6443bdf92ae6edc).

  <a id="reading-method-capi_e6443bdf92ae6edc"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

<a id="example-capi_327485432ae5d732"></a>
#### Пример на LMX · `XXH32`

Вычислим 32-битный хеш трёх байтов ASCII `abc` с начальным значением 0.

```lm2
TextHash:
    const: bytes :@
    return: hash.xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        length :size_t 3
        seed :hash.xxhash_modern\XXH32_hash_t 0
        return: hash.xxhash_modern\XXH32(bytes length seed)
```

Получим 852579327. Для воспроизводимого сравнения нужны те же байты, длина и начальное значение.

[`XXH32`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_327485432ae5d732) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L72)

**Практические примеры**

- [Хешировать байты после нулевого значения](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#scenario-xxhash-binary-length)
- [Сохранить 128-битный хеш в переносимом виде](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#scenario-xxhash-canonical-128)
- [Снять промежуточный хеш и продолжить поток](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#scenario-xxhash-stream-snapshot)

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 64-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 64-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash.XXH64`](../../docs/core_catalog/bindings/hash.lm2#L1921)

  Вычисляет битовый хэш 64 для `input` с помощью xxHash64.

  **Результат:** Вычисленное значение 64-bit xxHash64.

  **Форма вызова [`XXH64`](../../docs/core_catalog/bindings/hash.lm2#L1921):**

  ```lm2
  hash.xxhash_modern\XXH64(input_input input_length input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:3705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3705) · [LMX adapter: hash.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1901)

  Источник: [xxhash.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-893) · [LMX adapter: hash.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1901) · [xxhash.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-909) · [LMX adapter: hash.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1901)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9414e22b0fb42608).

  <a id="reading-method-capi_9414e22b0fb42608"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2566)

  Потребляет блок данных для XXH64().

  **Результат:** конечный pointer ввода.

  **Форма вызова [`XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2566):**

  ```lm2
  hash.xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [LMX adapter: hash.lm2:2552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2552)

  Источник: [xxhash.h:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3557) · [LMX adapter: hash.lm2:2552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2552) · [xxhash.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [LMX adapter: hash.lm2:2552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2552)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6eb37a2d22285302).

  <a id="reading-method-capi_6eb37a2d22285302"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2735)

  Возвращает вычисленное значение хеш-функции из `XXH64_state_t`.

  **Результат:** Вычисленное значение 64-bit xxHash64 из этого состояния.

  **Форма вызова [`XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2735):**

  ```lm2
  hash.xxhash_modern\XXH64_digest(input_statePtr)
  ```

  <a id="worked-capi_0dc543cb77af2d6b"></a>
  **Пример на LMX · `XXH64_digest`**

  Соберём входные данные для `XXH64_digest` в одном описании метода.

  ```lm2
  ReadXXH64Digest:
      statePtr :@hash.xxhash_modern\XXH_NOESCAPE_const_XXH64_state_t
      return: hash.xxhash_modern\XXH_PUREF_XXH64_hash_t
      run:
          return: hash.xxhash_modern\XXH64_digest(statePtr)
  ```

  При вызове `run` получим значение типа `XXH_PUREF_XXH64_hash_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Вызов XXH64_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3800) · [LMX adapter: hash.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2728)

  Источник: [xxhash.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-997) · [LMX adapter: hash.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2728) · [xxhash.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1013) · [LMX adapter: hash.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2728)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0dc543cb77af2d6b).

  <a id="reading-method-capi_0dc543cb77af2d6b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

  <a id="scenario-xxhash-stream-snapshot"></a>
  **Снять промежуточный хеш и продолжить поток**

  Подадим в XXH64 сначала «first-», снимем промежуточный хеш и добавим «second». Состояние создаётся один раз, seed равен 42.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"

  XxhashStreamSnapshot:
      return: int
      run:
          []char:
              first := "first-"
              second := "second"
              whole := "first-second"
          state :@hash.xxhash_modern\XXH64_state_t hash.XXH64_createState()
          if: state = 0
              return: 1
          failed :int (hash.XXH64_reset(state 42) != 0)
          if: failed = 0
              failed := hash.XXH64_update(state @first[0] 6) != 0
          if: failed = 0
              failed := hash.XXH64_digest(state) != hash.XXH64(@first[0] 6 42)
          if: failed = 0
              failed := hash.XXH64_update(state @second[0] 6) != 0
          if: failed = 0
              failed := hash.XXH64_digest(state) != hash.XXH64(@whole[0] 12 42)
          if: hash.XXH64_freeState(state) != 0 || failed != 0
              return: 1
          standard.puts("xxhash-stream-snapshot: ok")
          return: 0
  ```

  Промежуточный хеш соответствует префиксу, а окончательный — всему сообщению. Операция digest не сбрасывает накопленное состояние.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.lm3&lang=ru&ref=main#line-1)

- [`hash.XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2194)

  Реализация `XXH64`().

  **Результат:** Рассчитанный хэш.

  **Форма вызова [`XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2194):**

  ```lm2
  hash.xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [LMX adapter: hash.lm2:2181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2181)

  Источник: [xxhash.h:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3673) · [LMX adapter: hash.lm2:2181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2181) · [xxhash.h:3682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [LMX adapter: hash.lm2:2181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2181)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d215c06bd00a4190).

  <a id="reading-method-capi_d215c06bd00a4190"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2794)

  Объединяет дорожки аккумулятора для XXH64().

  **Форма вызова [`XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2794):**

  ```lm2
  hash.xxhash_modern\XXH64_mergeAccs(input_acc)
  ```

  **Реализация в заголовке:** [xxhash.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [LMX adapter: hash.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2788)

  Источник: [xxhash.h:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3595) · [LMX adapter: hash.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2788) · [xxhash.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [LMX adapter: hash.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2788)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b2d79ba51ae27877).

  <a id="reading-method-capi_b2d79ba51ae27877"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

<a id="purpose-representation"></a>
## Представление и сравнение

Готовый хеш преобразуется в устойчивую байтовую запись или сравнивается с другим результатом того же формата.

| Аргументы | Назначение и применение |
| --- | --- |
| `hash`, `dst`, `src` | Числовой хеш и каноническое big-endian представление размером 4/8/16 байт для XXH32/64/128. `canonicalFromHash` записывает `dst`, `hashFromCanonical` читает `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Два 128-битных хеша: `cmp` получает адреса и возвращает порядок, `isEqual` получает значения и проверяет равенство. |

- [`hash.XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1659)

  Преобразует `XXH128_hash_t` в `XXH128_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1659):**

  ```lm2
  hash.xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7422) · [LMX adapter: hash.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1652)

  Источник: [xxhash.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1601) · [LMX adapter: hash.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1652) · [xxhash.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1611) · [LMX adapter: hash.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1652)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_a977de4c77947022).

  <a id="reading-method-capi_a977de4c77947022"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

  <a id="scenario-xxhash-canonical-128"></a>
  **Сохранить 128-битный хеш в переносимом виде**

  Вычислим XXH3 для имени asset/texture.png и преобразуем 128-битный результат в канонические 16 байтов.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"
  include: "../bindings/extensions/xxhash_modern.lm2"

  XxhashCanonical128:
      return: int
      run:
          name :[]char "asset/texture.png"
          value :hash.xxhash_modern\XXH128_hash_t hash.XXH3_128bits(@name[0] 17)
          xxhash_modern.Canonical128: bytes
          hash.XXH128_canonicalFromHash(@bytes value)
          restored :hash.xxhash_modern\XXH128_hash_t hash.XXH128_hashFromCanonical(@bytes)
          if: restored\low64 != value\low64 || restored\high64 != value\high64
              return: 1
          if: bytes\digest[0] != ((value\high64 >> 56) & 255)
              return: 1
          if: bytes\digest[15] != (value\low64 & 255)
              return: 1
          standard.puts("xxhash-canonical-128: ok")
          return: 0
  ```

  Обратное преобразование восстанавливает обе 64-битные половины. Первым записан старший байт старшей половины, поэтому сохранённое представление не зависит от порядка байтов процессора.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.lm3&lang=ru&ref=main#line-1)

- [`hash.XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2748)

  Сравнивает два `XXH128_hash_t`

  **Результат:** >0, если `h128_1`  > `h128_2`
  =0 if `h128_1` == `h128_2`
  <0 if `h128_1`  < `h128_2`

  **Форма вызова [`XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2748):**

  ```lm2
  hash.xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот компаратор совместим с `qsort()`/`bsearch()`. стандартной библиотеки stdlib.

  </details>

  **Реализация в заголовке:** [xxhash.h:7408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7408) · [LMX adapter: hash.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2740)

  Источник: [xxhash.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1582) · [LMX adapter: hash.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2740) · [xxhash.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1594) · [LMX adapter: hash.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2740)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_82050e4386a73973).

  <a id="reading-method-capi_82050e4386a73973"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2688)

  Преобразует `XXH128_canonical_t` в собственный `XXH128_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2688):**

  ```lm2
  hash.xxhash_modern\XXH128_hashFromCanonical(input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7435) · [LMX adapter: hash.lm2:2681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2681)

  Источник: [xxhash.h:1613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1613) · [LMX adapter: hash.lm2:2681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2681) · [xxhash.h:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1624) · [LMX adapter: hash.lm2:2681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2681)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f83924b708b24616).

  <a id="reading-method-capi_f83924b708b24616"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L1109)

  Проверьте равенство двух значений XXH128_hash_t.

  **Результат:** `1`, если `h1` и `h2` равны.
  `0`, если это не так.

  **Форма вызова [`XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L1109):**

  ```lm2
  hash.xxhash_modern\XXH128_isEqual(input_h1 input_h2)
  ```

  **Реализация в заголовке:** [xxhash.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7397) · [LMX adapter: hash.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1101)

  Источник: [xxhash.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1571) · [LMX adapter: hash.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1101) · [xxhash.h:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1580) · [LMX adapter: hash.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b00a50d9054b3b6e).

  <a id="reading-method-capi_b00a50d9054b3b6e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1590)

  Преобразует `XXH32_hash_t` в `XXH32_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1590):**

  ```lm2
  hash.xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3324) · [LMX adapter: hash.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1583)

  Источник: [xxhash.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-759) · [LMX adapter: hash.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1583) · [xxhash.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-770) · [LMX adapter: hash.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1583)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f930caf481ee0e13).

  <a id="reading-method-capi_f930caf481ee0e13"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2760)

  Преобразует `XXH32_canonical_t` в собственный `XXH32_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2760):**

  ```lm2
  hash.xxhash_modern\XXH32_hashFromCanonical(input_src)
  ```

  <a id="worked-capi_1a816a8a97e669ae"></a>
  **Пример на LMX · `XXH32_hashFromCanonical`**

  Соберём входные данные для `XXH32_hashFromCanonical` в одном описании метода.

  ```lm2
  ReadXXH32HashFromCanonical:
      const: src :@hash.xxhash_modern\XXH32_canonical_t
      return: hash.xxhash_modern\XXH_PUREF_XXH32_hash_t
      run:
          return: hash.xxhash_modern\XXH32_hashFromCanonical(src)
  ```

  При вызове `run` получим значение типа `XXH_PUREF_XXH32_hash_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3331) · [LMX adapter: hash.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2753)

  Источник: [xxhash.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-772) · [LMX adapter: hash.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2753) · [xxhash.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-784) · [LMX adapter: hash.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2753)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1a816a8a97e669ae).

  <a id="reading-method-capi_1a816a8a97e669ae"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1801)

  Преобразует `XXH64_hash_t` в `XXH64_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1801):**

  ```lm2
  hash.xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3819) · [LMX adapter: hash.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1794)

  Источник: [xxhash.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1022) · [LMX adapter: hash.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1794) · [xxhash.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1033) · [LMX adapter: hash.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1794)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_500862020779b3c2).

  <a id="reading-method-capi_500862020779b3c2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`hash.XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2723)

  Преобразует `XXH64_canonical_t` в собственный `XXH64_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2723):**

  ```lm2
  hash.xxhash_modern\XXH64_hashFromCanonical(input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3827) · [LMX adapter: hash.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2716)

  Источник: [xxhash.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1035) · [LMX adapter: hash.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2716) · [xxhash.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1047) · [LMX adapter: hash.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2716)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_bb994af40cae9290).

  <a id="reading-method-capi_bb994af40cae9290"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
