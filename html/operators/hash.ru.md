# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `hash`.

Хеш удобно использовать как короткий ключ для поиска и сравнения данных. Однократная форма обрабатывает готовый массив; потоковая инициализирует состояние, принимает части через update и выдаёт итог через final или digest. Варианты с seed включают это начальное значение в вычисление.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L483) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L624) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| xxHash | [Справка](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L699) | Быстрые некриптографические контрольные суммы для воспроизводимого хеширования явных диапазонов байтов. |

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

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1667)

  Копирует один `XXH32_state_t` в другой.

  **Форма вызова [`XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1667):**

  ```lm2
  hash\xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

  предварительно:

  </details>

  **Реализация в заголовке:** [xxhash.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3242) · [Адаптер LMX: hash.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660)

  Источник: [xxhash.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-680) · [Адаптер LMX: hash.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660) · [xxhash.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-688) · [Адаптер LMX: hash.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f0ff099a1bef78b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:688 (xxhash_modern: XXH32_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-688) · [Адаптер LMX: hash.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660)

- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2647)

  Выделяет `XXH32_state_t`.

  **Результат:** Выделенный pointer `XXH32_state_t` в случае успеха.
  `NULL` при сбое.

  **Форма вызова [`XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2647):**

  ```lm2
  hash\xxhash_modern\XXH32_createState()
  ```

  <a id="worked-capi_5f5baa759e6ce78c"></a>
  **Пример на LMX · `XXH32_createState`**

  Сохраним адрес, возвращённый `XXH32_createState`, и проверим его перед обращением к данным.

  ```lm2
  @hash\xxhash_modern\XXH_MALLOCF_XXH32_state_t: address := hash\xxhash_modern\XXH32_createState()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: необходимо освободить с помощью XXH32_freeState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3230) · [Адаптер LMX: hash.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)

  Источник: [xxhash.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-656) · [Адаптер LMX: hash.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640) · [xxhash.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-666) · [Адаптер LMX: hash.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5f5baa759e6ce78c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:666 (xxhash_modern: XXH32_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-666) · [Адаптер LMX: hash.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)

- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2677)

  Освобождает `XXH32_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова [`XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2677):**

  ```lm2
  hash\xxhash_modern\XXH32_freeState(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: `statePtr` должен быть выделен с помощью XXH32_createState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3235) · [Адаптер LMX: hash.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670)

  Источник: [xxhash.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-667) · [Адаптер LMX: hash.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670) · [xxhash.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-679) · [Адаптер LMX: hash.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_07a17da11114e842).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:679 (xxhash_modern: XXH32_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-679) · [Адаптер LMX: hash.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670)

- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2241)

  Устанавливает начальное состояние аккумулятора для XXH32().

  **Форма вызова [`XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2241):**

  ```lm2
  hash\xxhash_modern\XXH32_initAccs(input_acc input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [Адаптер LMX: hash.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234)

  Источник: [xxhash.h:3016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3016) · [Адаптер LMX: hash.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234) · [xxhash.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [Адаптер LMX: hash.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2ee85297ab4566e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3021 (xxhash_modern: XXH32_initAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [Адаптер LMX: hash.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234)

- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1639)

  Сбрасывает `XXH32_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1639):**

  ```lm2
  hash\xxhash_modern\XXH32_reset(input_statePtr input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH32_update`().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3248) · [Адаптер LMX: hash.lm2:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630)

  Источник: [xxhash.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-690) · [Адаптер LMX: hash.lm2:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630) · [xxhash.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-706) · [Адаптер LMX: hash.lm2:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7ed9c99e4054dc25).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:706 (xxhash_modern: XXH32_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-706) · [Адаптер LMX: hash.lm2:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630)

- [`hash\XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1655)

  Потребляет блок от `input` до `XXH32_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1655):**

  ```lm2
  hash\xxhash_modern\XXH32_update(input_statePtr input_input input_length)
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

  **Реализация в заголовке:** [xxhash.h:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3259) · [Адаптер LMX: hash.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644)

  Источник: [xxhash.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-708) · [Адаптер LMX: hash.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644) · [xxhash.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-729) · [Адаптер LMX: hash.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_afd807ac54ad629a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:729 (xxhash_modern: XXH32_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-729) · [Адаптер LMX: hash.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644)

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Состояние потокового XXH3; reset начинает вычисление, update добавляет данные, copy читает источник и изменяет назначение. |
| `input`, `length`, `len` | Очередной входной диапазон и длина в байтах. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed` либо входной `secret` длиной не менее `XXH3_SECRET_SIZE_MIN` байт. После reset-with-`secret` его память сохраняют на всё время использования состояния. |
| `f_acc`, `f_scramble` | Функции накопления и перемешивания XXH3, выбирающие вычислительный вариант update. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2711)

  Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2711):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset(input_statePtr)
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

  **Реализация в заголовке:** [xxhash.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7343) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

  Источник: [xxhash.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1462) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704) · [xxhash.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1480) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c295a4eb7bfa9f71).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1480 (xxhash_modern: XXH3_128bits_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1480) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1772)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.
  Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
  Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

  **Форма вызова [`XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1772):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7350) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

  Источник: [xxhash.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1502) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757) · [xxhash.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1524) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_32669b2540cba4e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1524 (xxhash_modern: XXH3_128bits_reset_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1524) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1814)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1814):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

  Примечание. В более ранней версии этой function (<= v0.8.2) была ошибка, из-за которой она генерировала неправильное значение хеш-function, если `seed` == 0  и `length` < XXH3_MIDSIZE_MAX
   и `secret` отличаются от XXH3_generateSecret_fromSeed().
  Как указано в контракте, правильный результат хэширования должен быть таким же, как у XXH3_128bits_withSeed(), если результаты `length` <= XXH3_MIDSIZE_MAX.
  , сгенерированные этой старой версией, неверны и, следовательно, несопоставимы.

  </details>

  **Реализация в заголовке:** [xxhash.h:7364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7364) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

  Источник: [xxhash.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2019) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801) · [xxhash.h:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2041) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_beda811d0ec6b580).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2041 (xxhash_modern: XXH3_128bits_reset_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2041) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1708)

  Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1708):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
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

  **Реализация в заголовке:** [xxhash.h:7357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7357) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

  Источник: [xxhash.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1482) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699) · [xxhash.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1501) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c950430659a45a49).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1501 (xxhash_modern: XXH3_128bits_reset_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1501) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1744)

  Потребляет блок от `input` до `XXH3_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1744):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите это, чтобы постепенно использовать блоки данных.

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  </details>

  **Реализация в заголовке:** [xxhash.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7371) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

  Источник: [xxhash.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1526) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733) · [xxhash.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1547) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4eda636f720c2859).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1547 (xxhash_modern: XXH3_128bits_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1547) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2718)

  Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2718):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset(input_statePtr)
  ```

  <a id="worked-capi_e1a146a1d437ea73"></a>
  **Пример на LMX · `XXH3_64bits_reset`**

  Соберём входные данные для `XXH3_64bits_reset` в одном описании метода.

  ```lm2
  ReadXXH364bitsReset:
      @hash\xxhash_modern\XXH_NOESCAPE_XXH3_state_t: statePtr
      return: hash\xxhash_modern\XXH_errorcode
      run:
          return: hash\xxhash_modern\XXH3_64bits_reset(statePtr)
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

  **Реализация в заголовке:** [xxhash.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6637) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

  Источник: [xxhash.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1250) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704) · [xxhash.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1269) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e1a146a1d437ea73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1269 (xxhash_modern: XXH3_64bits_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1269) · [Адаптер LMX: hash.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1781)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1781):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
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

  **Реализация в заголовке:** [xxhash.h:6646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6646) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

  Источник: [xxhash.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1293) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757) · [xxhash.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1317) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9d193616e3617606).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1317 (xxhash_modern: XXH3_64bits_reset_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1317) · [Адаптер LMX: hash.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1824)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1824):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

  </details>

  **Реализация в заголовке:** [xxhash.h:6669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6669) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

  Источник: [xxhash.h:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2001) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801) · [xxhash.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2015) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9ee0059ba486dbb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2015 (xxhash_modern: XXH3_64bits_reset_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2015) · [Адаптер LMX: hash.lm2:1801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1716)

  Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1716):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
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

  **Реализация в заголовке:** [xxhash.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6657) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

  Источник: [xxhash.h:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1271) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699) · [xxhash.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1291) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7275c9571c507885).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1291 (xxhash_modern: XXH3_64bits_reset_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1291) · [Адаптер LMX: hash.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1753)

  Потребляет блок от `input` до `XXH3_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1753):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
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

  **Реализация в заголовке:** [xxhash.h:6833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6833) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

  Источник: [xxhash.h:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1319) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733) · [xxhash.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1340) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9e4f9a416fc81057).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1340 (xxhash_modern: XXH3_64bits_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1340) · [Адаптер LMX: hash.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1728)

  Копирует один `XXH3_state_t` в другой.

  **Форма вызова [`XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1728):**

  ```lm2
  hash\xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

  предварительно:

  </details>

  **Реализация в заголовке:** [xxhash.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6603) · [Адаптер LMX: hash.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721)

  Источник: [xxhash.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1240) · [Адаптер LMX: hash.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721) · [xxhash.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1248) · [Адаптер LMX: hash.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4653973ef0bd52e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1248 (xxhash_modern: XXH3_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1248) · [Адаптер LMX: hash.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721)

- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2655)

  **Форма вызова [`XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2655):**

  ```lm2
  hash\xxhash_modern\XXH3_createState()
  ```

  **Реализация в заголовке:** [xxhash.h:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6575) · [Адаптер LMX: hash.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)

  Источник: [xxhash.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1237) · [Адаптер LMX: hash.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1a9533d99101ec50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1237 (xxhash_modern: XXH3_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1237) · [Адаптер LMX: hash.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)

- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2687)

  **Форма вызова [`XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2687):**

  ```lm2
  hash\xxhash_modern\XXH3_freeState(input_statePtr)
  ```

  **Реализация в заголовке:** [xxhash.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6595) · [Адаптер LMX: hash.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682)

  Источник: [xxhash.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1238) · [Адаптер LMX: hash.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682) · [xxhash.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6587) · [Адаптер LMX: hash.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_06463f115aee73fc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1238 (xxhash_modern: XXH3_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1238) · [Адаптер LMX: hash.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682)

- [`hash\XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1233)

  Эта function принимает f_acc и f_scramble в качестве function pointer, что позволяет реализовать несколько вариантов с разными этапами ускорения и скремблирования. Это особенно полезно для реализации нескольких вариантов векторов с разными внутренними function.

  **Форма вызова [`XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1233):**

  ```lm2
  hash\xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [Адаптер LMX: hash.lm2:1216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216)

  Источник: [xxhash.h:6737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6737) · [Адаптер LMX: hash.lm2:1216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216) · [xxhash.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [Адаптер LMX: hash.lm2:1216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7e40c7143c800e01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6742 (xxhash_modern: XXH3_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [Адаптер LMX: hash.lm2:1216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216)

- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1796)

  Эту процедуру используют как XXH3_64bits_update, так и XXH3_128bits_update.

  **Форма вызова [`XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1796):**

  ```lm2
  hash\xxhash_modern\XXH3_update_regular(input_state input_input input_len)
  ```

  **Реализация в заголовке:** [xxhash.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [Адаптер LMX: hash.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785)

  Источник: [xxhash.h:6821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6821) · [Адаптер LMX: hash.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785) · [xxhash.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [Адаптер LMX: hash.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_91f925b5ad5e4c93).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6825 (xxhash_modern: XXH3_update_regular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [Адаптер LMX: hash.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785)

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH64; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 64-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |
| `hash`, `ptr`, `len`, `align` | В `finalize` — частичный хеш, хвост входа, его длина в байтах и признак выравнивания памяти. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1878)

  Копирует один `XXH64_state_t` в другой.

  **Форма вызова [`XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1878):**

  ```lm2
  hash\xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

  предварительно:

  </details>

  **Реализация в заголовке:** [xxhash.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3739) · [Адаптер LMX: hash.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871)

  Источник: [xxhash.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-946) · [Адаптер LMX: hash.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871) · [xxhash.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-954) · [Адаптер LMX: hash.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f50f353f7d790d74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:954 (xxhash_modern: XXH64_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-954) · [Адаптер LMX: hash.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871)

- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2665)

  Выделяет `XXH64_state_t`.

  **Результат:** Выделенный pointer `XXH64_state_t` в случае успеха.
  `NULL` при сбое.

  **Форма вызова [`XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2665):**

  ```lm2
  hash\xxhash_modern\XXH64_createState()
  ```

  <a id="worked-capi_ad37dd8a3a733aff"></a>
  **Пример на LMX · `XXH64_createState`**

  Сохраним адрес, возвращённый `XXH64_createState`, и проверим его перед обращением к данным.

  ```lm2
  @hash\xxhash_modern\XXH_MALLOCF_XXH64_state_t: address := hash\xxhash_modern\XXH64_createState()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: необходимо освободить с помощью XXH64_freeState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3727) · [Адаптер LMX: hash.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658)

  Источник: [xxhash.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-921) · [Адаптер LMX: hash.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658) · [xxhash.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-931) · [Адаптер LMX: hash.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ad37dd8a3a733aff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:931 (xxhash_modern: XXH64_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-931) · [Адаптер LMX: hash.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658)

- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2626)

  Обрабатывает последние 0-31 byte `ptr.`.

  **Результат:** Окончательный хеш

  **Форма вызова [`XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2626):**

  ```lm2
  hash\xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На входе может остаться до 31 byte.
  На этом заключительном этапе они будут обработаны, чтобы гарантировать, что все входные byte присутствуют в окончательном миксе.

  см.: XXH32_finalize().

  </details>

  **Реализация в заголовке:** [xxhash.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [Адаптер LMX: hash.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613)

  Источник: [xxhash.h:3622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3622) · [Адаптер LMX: hash.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613) · [xxhash.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [Адаптер LMX: hash.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6466829dba2afc95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3638 (xxhash_modern: XXH64_finalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [Адаптер LMX: hash.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613)

- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2699)

  Освобождает `XXH64_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова [`XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2699):**

  ```lm2
  hash\xxhash_modern\XXH64_freeState(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: `statePtr` должен быть выделен с помощью XXH64_createState().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3732) · [Адаптер LMX: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692)

  Источник: [xxhash.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-933) · [Адаптер LMX: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692) · [xxhash.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-944) · [Адаптер LMX: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c6cd13b317a9dea6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:944 (xxhash_modern: XXH64_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-944) · [Адаптер LMX: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692)

- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2253)

  Устанавливает начальное состояние аккумулятора для XXH64().

  **Форма вызова [`XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2253):**

  ```lm2
  hash\xxhash_modern\XXH64_initAccs(input_acc input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [Адаптер LMX: hash.lm2:2246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246)

  Источник: [xxhash.h:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3543) · [Адаптер LMX: hash.lm2:2246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246) · [xxhash.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [Адаптер LMX: hash.lm2:2246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7ed2d2c8ea97a947).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3548 (xxhash_modern: XXH64_initAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [Адаптер LMX: hash.lm2:2246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246)

- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1850)

  Сбрасывает `XXH64_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1850):**

  ```lm2
  hash\xxhash_modern\XXH64_reset(input_statePtr input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH64_update`().

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3745) · [Адаптер LMX: hash.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841)

  Источник: [xxhash.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-956) · [Адаптер LMX: hash.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841) · [xxhash.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-972) · [Адаптер LMX: hash.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e70bc7022925e138).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:972 (xxhash_modern: XXH64_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-972) · [Адаптер LMX: hash.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841)

- [`hash\XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1866)

  Потребляет блок от `input` до `XXH64_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1866):**

  ```lm2
  hash\xxhash_modern\XXH64_update(input_statePtr input_input input_length)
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

  **Реализация в заголовке:** [xxhash.h:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3755) · [Адаптер LMX: hash.lm2:1855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855)

  Источник: [xxhash.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-974) · [Адаптер LMX: hash.lm2:1855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855) · [xxhash.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-995) · [Адаптер LMX: hash.lm2:1855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_33d0039e2448633a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:995 (xxhash_modern: XXH64_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-995) · [Адаптер LMX: hash.lm2:1855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855)

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | Состояние MD4, MD5 или SHA-1: init подготавливает его, update добавляет очередную порцию, final завершает вычисление. |
| `input`, `inputLen` | Входные байты и их количество; SHA-1 `update_binary` читает их без преобразования кодировки. |
| `digest` | Выход хеша: 16 байт для MD4/MD5, 20 байт для SHA-1. |
| `xlate` | Подготовленное преобразование кодировки, связываемое с контекстом MD4. |

- [`hash\md4_final`](../../docs/core_catalog/bindings/hash.lm2#L308)

  Доработка MD4. Завершает операцию дайджеста сообщения MD4, записывая дайджест сообщения и обнуляя context.

  **Форма вызова [`apr_md4_final`](../../docs/core_catalog/bindings/hash.lm2#L308):**

  ```lm2
  hash\apr_util\md4_final(input_digest input_context)
  ```

  **Реализация C:** [apr_md4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-246)

  Источник: [apr_md4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-110) · [Адаптер LMX: hash.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-300) · [apr_md4.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-116) · [Адаптер LMX: hash.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_14fdb0e8c57c6028).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_init`](../../docs/core_catalog/bindings/hash.lm2#L413)

  MD4 Инициализируйте. Начинает операцию MD4, записывая новый context.

  **Форма вызова [`apr_md4_init`](../../docs/core_catalog/bindings/hash.lm2#L413):**

  ```lm2
  hash\apr_util\md4_init(input_context)
  ```

  <a id="worked-capi_c98dc22cfc652bad"></a>
  **Пример на LMX · `apr_md4_init`**

  Вызовем `md4_init` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  hash\apr_util\apr_status_t: observed := hash\apr_util\md4_init(context)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_md4.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-114)

  Источник: [apr_md4.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-80) · [Адаптер LMX: hash.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-407) · [apr_md4.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-84) · [Адаптер LMX: hash.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c98dc22cfc652bad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_update`](../../docs/core_catalog/bindings/hash.lm2#L208)

  MD4 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD4, обрабатывая другой блок сообщения и обновляя context.

  **Форма вызова [`apr_md4_update`](../../docs/core_catalog/bindings/hash.lm2#L208):**

  ```lm2
  hash\apr_util\md4_update(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_md4.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-160)

  Источник: [apr_md4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-99) · [Адаптер LMX: hash.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-197) · [apr_md4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-106) · [Адаптер LMX: hash.lm2:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_55407dfe1f9da87b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_final`](../../docs/core_catalog/bindings/hash.lm2#L336)

  Доработка MD5. Завершает операцию дайджеста сообщения MD5, записывая дайджест сообщения и обнуляя context.

  **Форма вызова [`apr_md5_final`](../../docs/core_catalog/bindings/hash.lm2#L336):**

  ```lm2
  hash\apr_util\md5_final(input_digest input_context)
  ```

  **Реализация C:** [apr_md5.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-288)

  Источник: [apr_md5.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-113) · [Адаптер LMX: hash.lm2:328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-328) · [apr_md5.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-119) · [Адаптер LMX: hash.lm2:328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-328)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a44d7ef737ab2cb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_init`](../../docs/core_catalog/bindings/hash.lm2#L424)

  MD5 Инициализируйте. Начинает операцию MD5, записывая новый context.

  **Форма вызова [`apr_md5_init`](../../docs/core_catalog/bindings/hash.lm2#L424):**

  ```lm2
  hash\apr_util\md5_init(input_context)
  ```

  **Реализация C:** [apr_md5.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-145)

  Источник: [apr_md5.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-87) · [Адаптер LMX: hash.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-418) · [apr_md5.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-91) · [Адаптер LMX: hash.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-418)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cb9b413e34888401).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_update`](../../docs/core_catalog/bindings/hash.lm2#L238)

  MD5 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD5, обрабатывая другой блок сообщения и обновляя context.

  **Форма вызова [`apr_md5_update`](../../docs/core_catalog/bindings/hash.lm2#L238):**

  ```lm2
  hash\apr_util\md5_update(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_md5.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-278)

  Источник: [apr_md5.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-102) · [Адаптер LMX: hash.lm2:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-227) · [apr_md5.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-109) · [Адаптер LMX: hash.lm2:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f3ad172afc5d1165).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L348)

  Завершить расчет дайджеста SHA.

  **Форма вызова [`apr_sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L348):**

  ```lm2
  hash\apr_util\sha1_final(input_digest input_context)
  ```

  **Реализация C:** [apr_sha1.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-313)

  Источник: [apr_sha1.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-109) · [Адаптер LMX: hash.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-341) · [apr_sha1.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-114) · [Адаптер LMX: hash.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-341)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b728ed9a844c0ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L434)

  Инициализируйте дайджест SHA.

  **Форма вызова [`apr_sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L434):**

  ```lm2
  hash\apr_util\sha1_init(input_context)
  ```

  **Реализация C:** [apr_sha1.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-206)

  Источник: [apr_sha1.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-84) · [Адаптер LMX: hash.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-429) · [apr_sha1.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-88) · [Адаптер LMX: hash.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9c1da02650e06b80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L266)

  Обновите дайджест SHA.

  **Форма вызова [`apr_sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L266):**

  ```lm2
  hash\apr_util\sha1_update(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_sha1.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-259)

  Источник: [apr_sha1.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-90) · [Адаптер LMX: hash.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-257) · [apr_sha1.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-96) · [Адаптер LMX: hash.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-257)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f2de77e29514fb87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L280)

  Обновите дайджест SHA двоичными данными.

  **Форма вызова [`apr_sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L280):**

  ```lm2
  hash\apr_util\sha1_update_binary(input_context input_input input_inputLen)
  ```

  **Реализация C:** [apr_sha1.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-220)

  Источник: [apr_sha1.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-99) · [Адаптер LMX: hash.lm2:271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-271) · [apr_sha1.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-105) · [Адаптер LMX: hash.lm2:271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f73327a5e4540cbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L222)

  Настройка перевода MDr4. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

  **Форма вызова [`apr_md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L222):**

  ```lm2
  hash\apr_util\md4_set_xlate(input_context input_xlate)
  ```

  **Реализация C:** [apr_md4.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-136)

  Источник: [apr_md4.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-87) · [Адаптер LMX: hash.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-213) · [apr_md4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-93) · [Адаптер LMX: hash.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3b3cf4cec83b1962).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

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

- [`hash\crc16`](../../docs/core_catalog/bindings/hash.lm2#L658)

  Вычислите значение CRC-16 .

  **Результат:** значение контрольной суммы CRC-16  всех блоков в dataset.

  **Форма вызова [`SDL_crc16`](../../docs/core_catalog/bindings/hash.lm2#L658):**

  ```lm2
  hash\sdl\crc16(input_crc input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://en.wikipedia.org/wiki/Cyclic_redundancy_check

  Эту function можно вызывать несколько раз для потоковой передачи данных для суммирования контрольной суммы в блоках. Каждый вызов должен предоставлять предыдущее return value CRC-16 , которое будет обновлено в следующем блоке. Первый вызов этой function для набора блоков должен передать нулевое значение CRC.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_crc16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc16.c&lang=ru#line-44)

  Источник: [SDL_stdinc.h:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2419) · [Адаптер LMX: hash.lm2:647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-647) · [SDL_stdinc.h:2438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2438) · [Адаптер LMX: hash.lm2:647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-647)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e67165b01fdd7123).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_crc16](https://wiki.libsdl.org/SDL3/SDL_crc16) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\sdl\crc32`](../../docs/core_catalog/bindings/hash.lm2#L674)

  Вычислите значение CRC-32 .

  **Результат:** значение контрольной суммы CRC-32  всех блоков в dataset.

  **Форма вызова [`SDL_crc32`](../../docs/core_catalog/bindings/hash.lm2#L674):**

  ```lm2
  hash\sdl\crc32(input_crc input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://en.wikipedia.org/wiki/Cyclic_redundancy_check

  Эту function можно вызывать несколько раз для потоковой передачи данных для суммирования контрольной суммы в блоках. Каждый вызов должен предоставлять предыдущее return value CRC-32 , которое будет обновлено в следующем блоке. Первый вызов этой function для набора блоков должен передать нулевое значение CRC.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_crc32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc32.c&lang=ru#line-42)

  Источник: [SDL_stdinc.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2440) · [Адаптер LMX: hash.lm2:663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-663) · [SDL_stdinc.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2459) · [Адаптер LMX: hash.lm2:663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c67f571e9728a59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_crc32](https://wiki.libsdl.org/SDL3/SDL_crc32) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L690)

  Вычислите 32-битное значение MurmurHash3 для блока данных.

  **Результат:** битовое хэш-значение Murmur3 32.

  **Форма вызова [`SDL_murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L690):**

  ```lm2
  hash\sdl\murmur3_32(input_data input_len input_seed)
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

  Источник: [SDL_stdinc.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2461) · [Адаптер LMX: hash.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-679) · [SDL_stdinc.h:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2485) · [Адаптер LMX: hash.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-679)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43cd7e28c7b3963c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_murmur3_32](https://wiki.libsdl.org/SDL3/SDL_murmur3_32) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1162)

  Выполняет невыровненную векторную загрузку и меняет местами ее byte с прямым порядком byte.

  **Форма вызова [`XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1162):**

  ```lm2
  hash\xxhash_modern\XXH_vec_loadu(input_ptr)
  ```

  **Реализация в заголовке:** [xxhash.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [Адаптер LMX: hash.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156)

  Источник: [xxhash.h:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4318) · [Адаптер LMX: hash.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156) · [xxhash.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [Адаптер LMX: hash.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_15cbd2784a41bcd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4321 (xxhash_modern: XXH_vec_loadu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [Адаптер LMX: hash.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156)

- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L2929)

  **Форма вызова [`XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L2929):**

  ```lm2
  hash\xxhash_modern\XXH_vec_mule(input_a input_b)
  ```

  **Реализация в заголовке:** [xxhash.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [Адаптер LMX: hash.lm2:2922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

  Источник: [xxhash.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [Адаптер LMX: hash.lm2:2922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_cc39d506f9a17030).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4355 (xxhash_modern: XXH_vec_mule)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [Адаптер LMX: hash.lm2:2922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L2936)

  Адаптировано из https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

  **Форма вызова [`XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L2936):**

  ```lm2
  hash\xxhash_modern\XXH_vec_mulo(input_a input_b)
  ```

  **Реализация в заголовке:** [xxhash.h:4349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [Адаптер LMX: hash.lm2:2922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

  Источник: [xxhash.h:4348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4348) · [Адаптер LMX: hash.lm2:2922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922) · [xxhash.h:4349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [Адаптер LMX: hash.lm2:2922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_dd9e7909556c6d06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4349 (xxhash_modern: XXH_vec_mulo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [Адаптер LMX: hash.lm2:2922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3006)

  Полифилл для POWER9() из vec_revb().

  **Форма вызова [`XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3006):**

  ```lm2
  hash\xxhash_modern\XXH_vec_revb(input_val)
  ```

  **Реализация в заголовке:** [xxhash.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [Адаптер LMX: hash.lm2:3000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000)

  Источник: [xxhash.h:4306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4306) · [Адаптер LMX: hash.lm2:3000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000) · [xxhash.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [Адаптер LMX: hash.lm2:3000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_707a0b2461c70f17).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4309 (xxhash_modern: XXH_vec_revb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [Адаптер LMX: hash.lm2:3000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000)

- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2637)

  Получает версию xxHash.

  **Результат:** `XXH_VERSION_NUMBER` вызываемой библиотеки.

  **Форма вызова [`XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2637):**

  ```lm2
  hash\xxhash_modern\XXH_versionNumber()
  ```

  <a id="worked-capi_040781edb2982009"></a>
  **Пример на LMX · `XXH_versionNumber`**

  Соберём входные данные для `XXH_versionNumber` в одном описании метода.

  ```lm2
  ReadXXHVersionNumber:
      return: hash\xxhash_modern\XXH_CONSTF_unsigned
      run:
          return: hash\xxhash_modern\XXH_versionNumber()
  ```

  При вызове `run` получим значение типа `XXH_CONSTF_unsigned`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это особенно полезно, когда xxHash компилируется как общая библиотека, поскольку возвращаемое значение поступает из библиотеки, а не из файла заголовка.

  </details>

  **Реализация в заголовке:** [xxhash.h:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2907) · [Адаптер LMX: hash.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630)

  Источник: [xxhash.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-555) · [Адаптер LMX: hash.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630) · [xxhash.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-563) · [Адаптер LMX: hash.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_040781edb2982009).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:563 (xxhash_modern: XXH_versionNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-563) · [Адаптер LMX: hash.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630)

- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1152)

  `vld1q_u64`, но быстрее и безопаснее для alignment.

  **Форма вызова [`XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1152):**

  ```lm2
  hash\xxhash_modern\XXH_vld1q_u64(input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В AArch64 невыровненный доступ всегда безопасен, но в ARMv7-a это только
  *условно* безопасно (`vld1` имеет bit alignment, такой как `movdq[ua]` в x86).

  GCC для AArch64 рассматривает `vld1q_u8` как встроенную функцию, а не как загрузку, поэтому запрещает оптимизацию загрузки и хранения. Поэтому используется прямое разыменование.

  В противном случае `vld1q_u8` используется с `vreinterpretq_u8_u64` для безопасной невыровненной нагрузки.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [Адаптер LMX: hash.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146) · [xxhash.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4153) · [Адаптер LMX: hash.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146)

  Источник: [xxhash.h:4134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4134) · [Адаптер LMX: hash.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146) · [xxhash.h:4148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [Адаптер LMX: hash.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6dd2b3652beba0d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4148 (xxhash_modern: XXH_vld1q_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [Адаптер LMX: hash.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146)

- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2268)

  XXH_vmlal_low_u32 Предположим, что compiler преобразует это в vmlal_high_u32 на aarch64.

  **Форма вызова [`XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2268):**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4191) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

  Источник: [xxhash.h:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4188) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0c78c5dff01fe1c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4176 (xxhash_modern: XXH_vmlal_high_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2276)

  `vmlal_u32` на нижней и старшей половинах вектора.

  **Форма вызова [`XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2276):**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это обходной путь для AArch64 GCC < 11 , который реализовал arm_neon.h с помощью встроенной сборки и поэтому не мог объединить `vget_{low, high}_u32` с `vmlal_u32`.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4184) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

  Источник: [xxhash.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4159) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d326d9fed76989a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4169 (xxhash_modern: XXH_vmlal_low_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [Адаптер LMX: hash.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2521)

  Кажется, по какой-то причине код на GCC получается немного лучше.

  **Форма вызова [`XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2521):**

  ```lm2
  hash\xxhash_modern\XXH_xorshift64(input_v64 input_shift)
  ```

  **Реализация в заголовке:** [xxhash.h:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [Адаптер LMX: hash.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513)

  Источник: [xxhash.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4617) · [Адаптер LMX: hash.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513) · [xxhash.h:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [Адаптер LMX: hash.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_158afc6641faedb2).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4618 (xxhash_modern: XXH_xorshift64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [Адаптер LMX: hash.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513)

- [`hash\bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L144)

  Зашифруйте пароль с помощью алгоритма bcrypt

  **Форма вызова [`apr_bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L144):**

  ```lm2
  hash\apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
  ```

  **Реализация C:** [apr_passwd.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-302)

  Источник: [apr_md5.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-142) · [Адаптер LMX: hash.lm2:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-128) · [apr_md5.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-151) · [Адаптер LMX: hash.lm2:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5046a88d088390b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5`](../../docs/core_catalog/bindings/hash.lm2#L323)

  MD5 за один шаг

  **Форма вызова [`apr_md5`](../../docs/core_catalog/bindings/hash.lm2#L323):**

  ```lm2
  hash\apr_util\md5(input_digest input_input input_inputLen)
  ```

  **Реализация C:** [apr_md5.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-321)

  Источник: [apr_md5.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-122) · [Адаптер LMX: hash.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-313) · [apr_md5.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-128) · [Адаптер LMX: hash.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1ab1e4ac11333a53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L108)

  Зашифруйте пароль, используя алгоритм MD5.

  **Форма вызова [`apr_md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L108):**

  ```lm2
  hash\apr_util\md5_encode(input_password input_salt input_result input_nbytes)
  ```

  **Реализация C:** [apr_md5.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-504)

  Источник: [apr_md5.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-132) · [Адаптер LMX: hash.lm2:96](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-96) · [apr_md5.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-139) · [Адаптер LMX: hash.lm2:96](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1675876de42f295f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L252)

  Настройка перевода MD5. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

  **Форма вызова [`apr_md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L252):**

  ```lm2
  hash\apr_util\md5_set_xlate(input_context input_xlate)
  ```

  **Реализация C:** [apr_md5.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-163)

  Источник: [apr_md5.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-93) · [Адаптер LMX: hash.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-243) · [apr_md5.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-99) · [Адаптер LMX: hash.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_234d00a809100534).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\password_validate`](../../docs/core_catalog/bindings/hash.lm2#L91)

  Проверка хешей, созданных алгоритмами, поддерживаемыми APR: md5, bcrypt и sha1. хеши, созданные с помощью crypt, поддерживаются только на платформах, поддерживающих crypt(3), поэтому не полагайтесь на эту function, если вы не уверены, что ваше приложение будет запускаться только на платформах, которые ее поддерживают. На платформах, которые не поддерживают crypt(3), это возвращается к сравнению string открытого текста.

  **Форма вызова [`apr_password_validate`](../../docs/core_catalog/bindings/hash.lm2#L91):**

  ```lm2
  hash\apr_util\password_validate(input_passwd input_hash)
  ```

  **Реализация C:** [apr_passwd.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-192)

  Источник: [apr_md5.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-157) · [Адаптер LMX: hash.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-80) · [apr_md5.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-167) · [Адаптер LMX: hash.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6a8a5d9888e0f0ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L123)

  Предоставьте средство SHA1 для шифрования/кодирования пароля в виде открытого текста таким образом, чтобы файл паролей был совместим с теми, которые обычно используются в установках Netscape Web и ldap.

  **Форма вызова [`apr_sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L123):**

  ```lm2
  hash\apr_util\sha1_base64(input_clear input_len input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Поддержка SHA1 полезна для целей миграции, но она менее безопасна, чем format пароля Apache, поскольку format пароля Apache (MD5) использует случайную соль из восьми символов для генерации одного из многих возможных хэшей для одного и того же пароля.  Netscape использует простой SHA1 без соли, поэтому один и тот же пароль всегда будет генерировать один и тот же хэш, что упрощает взлом, поскольку пространство поиска меньше.

  </details>

  **Реализация C:** [apr_sha1.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-348)

  Источник: [apr_sha1.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-67) · [Адаптер LMX: hash.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-113) · [apr_sha1.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-82) · [Адаптер LMX: hash.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2aaf8354e842b63b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash`](../../docs/core_catalog/bindings/hash.lm2#L192)

  Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хэш сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash`](../../docs/core_catalog/bindings/hash.lm2#L192):**

  ```lm2
  hash\apr_util\siphash(input_src input_len input_key input_c input_d)
  ```

  **Реализация C:** [apr_siphash.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-98)

  Источник: [apr_siphash.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-60) · [Адаптер LMX: hash.lm2:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-176) · [apr_siphash.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-70) · [Адаптер LMX: hash.lm2:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f68c5b92d62ea62e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash24`](../../docs/core_catalog/bindings/hash.lm2#L161)

  Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash24`](../../docs/core_catalog/bindings/hash.lm2#L161):**

  ```lm2
  hash\apr_util\siphash24(input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-131)

  Источник: [apr_siphash.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-92) · [Адаптер LMX: hash.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149) · [apr_siphash.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-100) · [Адаптер LMX: hash.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8188a964af2c756b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L367)

  Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L367):**

  ```lm2
  hash\apr_util\siphash24_auth(input_out input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-152)

  Источник: [apr_siphash.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-103) · [Адаптер LMX: hash.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353) · [apr_siphash.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-114) · [Адаптер LMX: hash.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f7bcfdebf05b8cca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash48`](../../docs/core_catalog/bindings/hash.lm2#L171)

  Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash48`](../../docs/core_catalog/bindings/hash.lm2#L171):**

  ```lm2
  hash\apr_util\siphash48(input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-161)

  Источник: [apr_siphash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-118) · [Адаптер LMX: hash.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149) · [apr_siphash.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-126) · [Адаптер LMX: hash.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5a5eeb223edae854).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L379)

  Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L379):**

  ```lm2
  hash\apr_util\siphash48_auth(input_out input_src input_len input_key)
  ```

  **Реализация C:** [apr_siphash.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-188)

  Источник: [apr_siphash.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-129) · [Адаптер LMX: hash.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353) · [apr_siphash.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-140) · [Адаптер LMX: hash.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_806be4195b2a6f08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L402)

  Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный (APR_SIPHASH_KSIZE) secret key в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L402):**

  ```lm2
  hash\apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
  ```

  **Реализация C:** [apr_siphash.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-121)

  Источник: [apr_siphash.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-74) · [Адаптер LMX: hash.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-384) · [apr_siphash.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-87) · [Адаптер LMX: hash.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-384)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e9ac09439bcd11b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\adler32`](../../docs/core_catalog/bindings/hash.lm2#L504)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_adler32`](../../docs/core_catalog/bindings/hash.lm2#L504):**

  ```lm2
  hash\gb\adler32(input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function хеширования и контрольной суммы

  </details>

  **Реализация в заголовке:** [gb.h:7052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7052) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  Источник: [gb.h:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1750) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496) · [gb.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1756) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dc9af2074fe5918f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1756 (gb: gb_adler32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1756) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

- [`hash\crc32`](../../docs/core_catalog/bindings/hash.lm2#L510)

  **Форма вызова [`gb_crc32`](../../docs/core_catalog/bindings/hash.lm2#L510):**

  ```lm2
  hash\gb\crc32(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7220) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  Источник: [gb.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1758) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_291ed1376352032b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1758 (gb: gb_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1758) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

- [`hash\crc64`](../../docs/core_catalog/bindings/hash.lm2#L540)

  **Форма вызова [`gb_crc64`](../../docs/core_catalog/bindings/hash.lm2#L540):**

  ```lm2
  hash\gb\crc64(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7230) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  Источник: [gb.h:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1759) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b4cb6090b5de4c12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1759 (gb: gb_crc64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1759) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

- [`hash\fnv32`](../../docs/core_catalog/bindings/hash.lm2#L516)

  **Форма вызова [`gb_fnv32`](../../docs/core_catalog/bindings/hash.lm2#L516):**

  ```lm2
  hash\gb\fnv32(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7240) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  Источник: [gb.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1761) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cd6818a6f3f6d087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1761 (gb: gb_fnv32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1761) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

- [`hash\fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L522)

  **Форма вызова [`gb_fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L522):**

  ```lm2
  hash\gb\fnv32a(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7264) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  Источник: [gb.h:1763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1763) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_93e8ba0de736fdd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1763 (gb: gb_fnv32a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1763) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

- [`hash\fnv64`](../../docs/core_catalog/bindings/hash.lm2#L546)

  **Форма вызова [`gb_fnv64`](../../docs/core_catalog/bindings/hash.lm2#L546):**

  ```lm2
  hash\gb\fnv64(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7252) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  Источник: [gb.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1762) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe81db9404371a7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1762 (gb: gb_fnv64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1762) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

- [`hash\fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L552)

  **Форма вызова [`gb_fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L552):**

  ```lm2
  hash\gb\fnv64a(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7276) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  Источник: [gb.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1764) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d219db477de9dadc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1764 (gb: gb_fnv64a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1764) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

- [`hash\murmur32`](../../docs/core_catalog/bindings/hash.lm2#L529)

  Начальное значение по умолчанию 0x9747b28c. Примечание (счет): я предпочитаю использовать murmur64 для большинства хэшей.

  **Форма вызова [`gb_murmur32`](../../docs/core_catalog/bindings/hash.lm2#L529):**

  ```lm2
  hash\gb\murmur32(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7288) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  Источник: [gb.h:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1766) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496) · [gb.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1768) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ea445baed02fcc86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1768 (gb: gb_murmur32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1768) · [Адаптер LMX: hash.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-496)

- [`hash\murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L572)

  **Форма вызова [`gb_murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L572):**

  ```lm2
  hash\gb\murmur32_seed(input_data input_len input_seed)
  ```

  **Реализация в заголовке:** [gb.h:7291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7291) · [Адаптер LMX: hash.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-563)

  Источник: [gb.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1771) · [Адаптер LMX: hash.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ffec062d3029a113).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1771 (gb: gb_murmur32_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1771) · [Адаптер LMX: hash.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-563)

- [`hash\murmur64`](../../docs/core_catalog/bindings/hash.lm2#L558)

  **Форма вызова [`gb_murmur64`](../../docs/core_catalog/bindings/hash.lm2#L558):**

  ```lm2
  hash\gb\murmur64(input_data input_len)
  ```

  **Реализация в заголовке:** [gb.h:7289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7289) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  Источник: [gb.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1769) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_64d25dae16efa046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1769 (gb: gb_murmur64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1769) · [Адаптер LMX: hash.lm2:533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-533)

- [`hash\murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L586)

  **Форма вызова [`gb_murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L586):**

  ```lm2
  hash\gb\murmur64_seed(input_data input_len input_seed)
  ```

  **Реализация в заголовке:** [gb.h:7338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7338) · [Адаптер LMX: hash.lm2:577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-577)

  Источник: [gb.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1772) · [Адаптер LMX: hash.lm2:577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-577)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_02a24b418363c8e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1772 (gb: gb_murmur64_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1772) · [Адаптер LMX: hash.lm2:577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-577)

- [`hash\md4`](../../docs/core_catalog/bindings/hash.lm2#L295)

  Вычисление дайджеста MD4

  **Форма вызова [`apr_md4`](../../docs/core_catalog/bindings/hash.lm2#L295):**

  ```lm2
  hash\apr_util\md4(input_digest input_input input_inputLen)
  ```

  **Реализация C:** [apr_md4.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-280)

  Источник: [apr_md4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-120) · [Адаптер LMX: hash.lm2:285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-285) · [apr_md4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-126) · [Адаптер LMX: hash.lm2:285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2e62a922beaef536).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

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

- [`hash\XXH128`](../../docs/core_catalog/bindings/hash.lm2#L1923)

  Вычисляет битовый хеш 128 для `data` с помощью XXH3.

  **Результат:** Вычисленное значение 128-bit XXH3.

  **Форма вызова [`XXH128`](../../docs/core_catalog/bindings/hash.lm2#L1923):**

  ```lm2
  hash\xxhash_modern\XXH128(input_data input_len input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `data` и `data` + `len`  должна быть допустимой, читаемой и непрерывной. Однако если `len` — это `0`, `data` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:7328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7328) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

  Источник: [xxhash.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1815) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912) · [xxhash.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1831) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7da40c924800d3bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1831 (xxhash_modern: XXH128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1831) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1894)

  Вычисляет 128-битовый вариант без начального значения XXH3 из `data.`.

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  Битовый вариант 128 XXH3 имеет большую надежность, но имеет некоторые накладные расходы для более коротких входных данных.

  Это эквивалентно `XXH3_128bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

  **Форма вызова [`XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1894):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits(input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_128bits_withSeed(), XXH3_128bits_withSecret(): Другие варианты посева
  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:7292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7292) · [Адаптер LMX: hash.lm2:1883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883)

  Источник: [xxhash.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1380) · [Адаптер LMX: hash.lm2:1883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883) · [xxhash.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1398) · [Адаптер LMX: hash.lm2:1883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_43c05cb1f434a727).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1398 (xxhash_modern: XXH3_128bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1398) · [Адаптер LMX: hash.lm2:1883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883)

- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2742)

  Возвращает вычисленное хеш-значение XXH3 128-bit из `XXH3_state_t`.

  **Результат:** Вычисленное хэш-значение XXH3 128-bit для этого состояния.

  **Форма вызова [`XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2742):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_digest(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Вызов XXH3_128bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

  </details>

  **Реализация в заголовке:** [xxhash.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7377) · [Адаптер LMX: hash.lm2:2735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735)

  Источник: [xxhash.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1549) · [Адаптер LMX: hash.lm2:2735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735) · [xxhash.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1564) · [Адаптер LMX: hash.lm2:2735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9cd0c73b7a01d08f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1564 (xxhash_modern: XXH3_128bits_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1564) · [Адаптер LMX: hash.lm2:2735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735)

- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1983)

  Вычисляет 128-битный вариант XXH3 с помощью специального "secret".

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  Для генерации хеша можно предоставить любой блок byte в виде "secret". Это затрудняет подготовку преднамеренного столкновения внешнему субъекту. Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).

  Однако качество секрета влияет на дисперсию алгоритма хеширования. Поэтому секрет _must_ выглядит как набор случайных byte. Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.

  Всякий раз, когда у вас есть сомнения относительно "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже). Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte. Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.

  Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

  **Форма вызова [`XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1983):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:7301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7301) · [Адаптер LMX: hash.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961)

  Источник: [xxhash.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1419) · [Адаптер LMX: hash.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961) · [xxhash.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1446) · [Адаптер LMX: hash.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4795460fc2bc5511).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1446 (xxhash_modern: XXH3_128bits_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1446) · [Адаптер LMX: hash.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961)

- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2051)

  Вычисляет 128-битовый вариант хэша XXH3 `data.`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2051):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: XXH3_64bits_withSecretandSeed(): контракт тот же.

  </details>

  **Реализация в заголовке:** [xxhash.h:7319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7319) · [Адаптер LMX: hash.lm2:2036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036)

  Источник: [xxhash.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1981) · [Адаптер LMX: hash.lm2:2036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036) · [xxhash.h:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1996) · [Адаптер LMX: hash.lm2:2036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_25f409cf9aed049c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1996 (xxhash_modern: XXH3_128bits_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1996) · [Адаптер LMX: hash.lm2:2036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036)

- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1932)

  Вычисляет 128-битовый вариант хэша XXH3 `data.`.

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  **Форма вызова [`XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1932):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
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

  **Реализация в заголовке:** [xxhash.h:7310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7310) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

  Источник: [xxhash.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1399) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912) · [xxhash.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1418) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c6ef21c21ae38a99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1418 (xxhash_modern: XXH3_128bits_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1418) · [Адаптер LMX: hash.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L1907)

  Вычисляет 64-битный вариант без начального значения XXH3 хэша `input.`.

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L1907):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits(input_input input_length)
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

  **Реализация в заголовке:** [xxhash.h:6469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6469) · [Адаптер LMX: hash.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898)

  Источник: [xxhash.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1127) · [Адаптер LMX: hash.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898) · [xxhash.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1149) · [Адаптер LMX: hash.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ef396c0b182c0973).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1149 (xxhash_modern: XXH3_64bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1149) · [Адаптер LMX: hash.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898)

- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2753)

  Возвращает вычисленное хеш-значение XXH3 64-bit из `XXH3_state_t`.

  **Результат:** Вычисленное хеш-значение XXH3 64-bit для этого состояния.

  **Форма вызова [`XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2753):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_digest(input_statePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Вызов XXH3_64bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6877) · [Адаптер LMX: hash.lm2:2746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746)

  Источник: [xxhash.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1342) · [Адаптер LMX: hash.lm2:2746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746) · [xxhash.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1358) · [Адаптер LMX: hash.lm2:2746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_51e31110af40536b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1358 (xxhash_modern: XXH3_64bits_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1358) · [Адаптер LMX: hash.lm2:2746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746)

- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2000)

  Вычисляет 64-битовый вариант XXH3 с помощью специального "secret".

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2000):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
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

  **Реализация в заголовке:** [xxhash.h:6476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6476) · [Адаптер LMX: hash.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987)

  Источник: [xxhash.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1186) · [Адаптер LMX: hash.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987) · [xxhash.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1218) · [Адаптер LMX: hash.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_31b006cbd328e87a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1218 (xxhash_modern: XXH3_64bits_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1218) · [Адаптер LMX: hash.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987)

- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2032)

  Вычисляет 64/128-битовый вариант хэша XXH3 `data.`.

  **Форма вызова [`XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2032):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:6489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6489) · [Адаптер LMX: hash.lm2:2005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005)

  Источник: [xxhash.h:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1942) · [Адаптер LMX: hash.lm2:2005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005) · [xxhash.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1977) · [Адаптер LMX: hash.lm2:2005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_310372fd73f87f1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1977 (xxhash_modern: XXH3_64bits_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1977) · [Адаптер LMX: hash.lm2:2005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005)

- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1947)

  Вычисляет 64-битовый вариант хеша XXH3 `input.`.

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1947):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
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

  **Реализация в заголовке:** [xxhash.h:6483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6483) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

  Источник: [xxhash.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1151) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936) · [xxhash.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1175) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_01157d8d3937b2a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1175 (xxhash_modern: XXH3_64bits_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1175) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2099)

  **Форма вызова [`XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2099):**

  ```lm2
  hash\xxhash_modern\XXH3_combine16(input_dst input_h128)
  ```

  **Реализация в заголовке:** [xxhash.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [Адаптер LMX: hash.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2093)

  Источник: [xxhash.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [Адаптер LMX: hash.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2093)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_27070425e19cfa8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7451 (xxhash_modern: XXH3_combine16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [Адаптер LMX: hash.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2093)

- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1682)

  **Форма вызова [`XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1682):**

  ```lm2
  hash\xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [Адаптер LMX: hash.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1672)

  Источник: [xxhash.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [Адаптер LMX: hash.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1672)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3a591be4f0b84629).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6840 (xxhash_modern: XXH3_digest_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [Адаптер LMX: hash.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1672)

- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2088)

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

  **Форма вызова [`XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2088):**

  ```lm2
  hash\xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
  ```

  <a id="worked-capi_8cc758caf46133f6"></a>
  **Пример на LMX · `XXH3_generateSecret`**

  Соберём входные данные для `XXH3_generateSecret` в одном описании метода.

  ```lm2
  ReadXXH3GenerateSecret:
      @hash\xxhash_modern\XXH_NOESCAPE_void: secretBuffer
      size_t: secretSize
      @hash\xxhash_modern\XXH_NOESCAPE_const_void: customSeed
      size_t: customSeedSize
      return: hash\xxhash_modern\XXH_errorcode
      run:
          return: hash\xxhash_modern\XXH3_generateSecret(secretBuffer secretSize customSeed customSeedSize)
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

  **Реализация в заголовке:** [xxhash.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7459) · [Адаптер LMX: hash.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)

  Источник: [xxhash.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1837) · [Адаптер LMX: hash.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069) · [xxhash.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1895) · [Адаптер LMX: hash.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_8cc758caf46133f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1895 (xxhash_modern: XXH3_generateSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1895) · [Адаптер LMX: hash.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)

- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2064)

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

  **Форма вызова [`XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2064):**

  ```lm2
  hash\xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7504) · [Адаптер LMX: hash.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056)

  Источник: [xxhash.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1897) · [Адаптер LMX: hash.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056) · [xxhash.h:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1935) · [Адаптер LMX: hash.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5022c866a9fdd82d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1935 (xxhash_modern: XXH3_generateSecret_fromSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1935) · [Адаптер LMX: hash.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056)

- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2439)

  Скалярный раунд для `XXH3_accumulate_512_scalar`().

  **Форма вызова [`XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2439):**

  ```lm2
  hash\xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это извлекается в отдельную function, поскольку путь NEON использует комбинацию NEON и скаляра.

  </details>

  **Реализация в заголовке:** [xxhash.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6050) · [Адаптер LMX: hash.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426)

  Источник: [xxhash.h:6042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6042) · [Адаптер LMX: hash.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426) · [xxhash.h:5359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5359) · [Адаптер LMX: hash.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6448734258aaab42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5359 (xxhash_modern: XXH3_scalarRound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5359) · [Адаптер LMX: hash.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426)

- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2421)

  **Форма вызова [`XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2421):**

  ```lm2
  hash\xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
  ```

  **Реализация в заголовке:** [xxhash.h:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6099) · [Адаптер LMX: hash.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2411)

  Источник: [xxhash.h:5363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5363) · [Адаптер LMX: hash.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2411)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_98ac6c434c155476).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5363 (xxhash_modern: XXH3_scalarScrambleRound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5363) · [Адаптер LMX: hash.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2411)

- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2483)

  **Форма вызова [`XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2483):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [Адаптер LMX: hash.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

  Источник: [xxhash.h:5969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [Адаптер LMX: hash.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_77b97ff98d564099).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5969 (xxhash_modern: XXH3_initCustomSecret_rvv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [Адаптер LMX: hash.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2489)

  **Форма вызова [`XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2489):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [Адаптер LMX: hash.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

  Источник: [xxhash.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [Адаптер LMX: hash.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_44822593dd8f2a21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6131 (xxhash_modern: XXH3_initCustomSecret_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [Адаптер LMX: hash.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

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

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1211)

  Немного медленнее, чем XXH3_mix16B, но лучше обрабатывает умножение на ноль.

  **Форма вызова [`XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1211):**

  ```lm2
  hash\xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [Адаптер LMX: hash.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197)

  Источник: [xxhash.h:7060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7060) · [Адаптер LMX: hash.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197) · [xxhash.h:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [Адаптер LMX: hash.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_53d980204113a47b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7064 (xxhash_modern: XXH128_mix32B)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [Адаптер LMX: hash.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197)

- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1503)

  **Форма вызова [`XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1503):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
  ```

  **Реализация в заголовке:** [xxhash.h:7268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [Адаптер LMX: hash.lm2:1487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1487)

  Источник: [xxhash.h:7268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [Адаптер LMX: hash.lm2:1487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1487)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_20769341237e24ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7268 (xxhash_modern: XXH3_128bits_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [Адаптер LMX: hash.lm2:1487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1487)

- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1314)

  **Форма вызова [`XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1314):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
  ```

  **Реализация в заголовке:** [xxhash.h:6444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [Адаптер LMX: hash.lm2:1298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1298)

  Источник: [xxhash.h:6444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [Адаптер LMX: hash.lm2:1298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1298)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e9ee42fa35beceed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6444 (xxhash_modern: XXH3_64bits_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [Адаптер LMX: hash.lm2:1298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1298)

- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2306)

  **Форма вызова [`XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2306):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [Адаптер LMX: hash.lm2:2295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2295)

  Источник: [xxhash.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [Адаптер LMX: hash.lm2:2295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2295)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_009908897a03fa16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5142 (xxhash_modern: XXH3_accumulate_512_avx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [Адаптер LMX: hash.lm2:2295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2295)

- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2321)

  **Форма вызова [`XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2321):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [Адаптер LMX: hash.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2310)

  Источник: [xxhash.h:5039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [Адаптер LMX: hash.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2310)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ff23e62f65cba257).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5039 (xxhash_modern: XXH3_accumulate_512_avx512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [Адаптер LMX: hash.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2310)

- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2350)

  **Форма вызова [`XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2350):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  Источник: [xxhash.h:5822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_84074c1a3f10fcbd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5822 (xxhash_modern: XXH3_accumulate_512_lasx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2359)

  **Форма вызова [`XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2359):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  Источник: [xxhash.h:5758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b3990102f9dfc80d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5758 (xxhash_modern: XXH3_accumulate_512_lsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2369)

  Цикл массовой обработки для NEON и WASM SIMD128..

  **Форма вызова [`XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2369):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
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

  **Реализация в заголовке:** [xxhash.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  Источник: [xxhash.h:5366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5366) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340) · [xxhash.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b90b02e689959003).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5391 (xxhash_modern: XXH3_accumulate_512_neon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2378)

  **Форма вызова [`XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2378):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  Источник: [xxhash.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_16f86657219c14ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5894 (xxhash_modern: XXH3_accumulate_512_rvv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2388)

  Обрабатывает блок byte данных 64, используя скалярный путь.

  **Форма вызова [`XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2388):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  Источник: [xxhash.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6068) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340) · [xxhash.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_69c5d7cbfa131357).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6073 (xxhash_modern: XXH3_accumulate_512_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2336)

  **Форма вызова [`XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2336):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [Адаптер LMX: hash.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2325)

  Источник: [xxhash.h:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [Адаптер LMX: hash.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2325)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ee446b46233021e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5248 (xxhash_modern: XXH3_accumulate_512_sse2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [Адаптер LMX: hash.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2325)

- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2397)

  **Форма вызова [`XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2397):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  Источник: [xxhash.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_486603fd17bff0c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5648 (xxhash_modern: XXH3_accumulate_512_sve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2406)

  **Форма вызова [`XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2406):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  Источник: [xxhash.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3316b566f7ea1fc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5578 (xxhash_modern: XXH3_accumulate_512_vsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [Адаптер LMX: hash.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2538)

  **Форма вызова [`XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2538):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
  ```

  **Реализация в заголовке:** [xxhash.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [Адаптер LMX: hash.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2526)

  Источник: [xxhash.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [Адаптер LMX: hash.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2526)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fdb288837f209c2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5688 (xxhash_modern: XXH3_accumulate_sve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [Адаптер LMX: hash.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2526)

- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2589)

  Обрабатывает большой ввод для XXH3_update() и XXH3_digest_long().

  **Результат:** pointer за концом `input` после обработки

  **Форма вызова [`XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2589):**

  ```lm2
  hash\xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от XXH3_hashLong_internal_loop(), он может обрабатывать данные, перекрывающие блок.

  </details>

  **Реализация в заголовке:** [xxhash.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [Адаптер LMX: hash.lm2:2566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566)

  Источник: [xxhash.h:6679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6679) · [Адаптер LMX: hash.lm2:2566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566) · [xxhash.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [Адаптер LMX: hash.lm2:2566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e7984b148d43d0c5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6697 (xxhash_modern: XXH3_consumeStripes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [Адаптер LMX: hash.lm2:2566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566)

- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1293)

  Для производительности важно, чтобы XXH3_hashLong() не был встроенным.

  **Форма вызова [`XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1293):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [Адаптер LMX: hash.lm2:1278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278)

  Источник: [xxhash.h:7204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7204) · [Адаптер LMX: hash.lm2:1278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278) · [xxhash.h:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [Адаптер LMX: hash.lm2:1278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_02d8281e49532d2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7208 (xxhash_modern: XXH3_hashLong_128b_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [Адаптер LMX: hash.lm2:1278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278)

- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1419)

  **Форма вызова [`XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1419):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:7189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [Адаптер LMX: hash.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1403)

  Источник: [xxhash.h:7189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [Адаптер LMX: hash.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1403)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fcd11e7c70ed856a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7189 (xxhash_modern: XXH3_hashLong_128b_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [Адаптер LMX: hash.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1403)

- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1274)

  Для производительности важно передать compiler `secretLen` (когда он статический), чтобы он мог правильно оптимизировать векторизованный цикл.

  **Форма вызова [`XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1274):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда размер секрета неизвестен или на GCC 12 , где смесь NO_INLINE и FORCE_INLINE ломается -Ог, это XXH_NO_INLINE.

  </details>

  **Реализация в заголовке:** [xxhash.h:7225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [Адаптер LMX: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258)

  Источник: [xxhash.h:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7217) · [Адаптер LMX: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258) · [xxhash.h:7225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [Адаптер LMX: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7f263453e6c959d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7225 (xxhash_modern: XXH3_hashLong_128b_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [Адаптер LMX: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258)

- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1523)

  Для производительности важно, чтобы XXH3_hashLong не был встроенным.

  **Форма вызова [`XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1523):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:7256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [Адаптер LMX: hash.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508)

  Источник: [xxhash.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7252) · [Адаптер LMX: hash.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508) · [xxhash.h:7256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [Адаптер LMX: hash.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3fb5303517e81f0f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7256 (xxhash_modern: XXH3_hashLong_128b_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [Адаптер LMX: hash.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508)

- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1253)

  **Форма вызова [`XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1253):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
  ```

  **Реализация в заголовке:** [xxhash.h:7235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [Адаптер LMX: hash.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1238)

  Источник: [xxhash.h:7235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [Адаптер LMX: hash.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1238)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4ea75fb72662fd0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7235 (xxhash_modern: XXH3_hashLong_128b_withSeed_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [Адаптер LMX: hash.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1238)

- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1358)

  С точки зрения производительности предпочтительно, чтобы XXH3_hashLong не был встроенным, поскольку это приводит к уменьшению размера function для небольших данных и упрощению кэширования инструкций. Обратите внимание, что внутри этой function no_inline мы встраиваем внутренний цикл и предоставляем статически определенный секретный размер, позволяющий оптимизировать векторный цикл.

  **Форма вызова [`XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1358):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:6389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [Адаптер LMX: hash.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341)

  Источник: [xxhash.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6382) · [Адаптер LMX: hash.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341) · [xxhash.h:6389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [Адаптер LMX: hash.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0846ae7fdf1b4dcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6389 (xxhash_modern: XXH3_hashLong_64b_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [Адаптер LMX: hash.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341)

- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1398)

  **Форма вызова [`XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1398):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [Адаптер LMX: hash.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1382)

  Источник: [xxhash.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [Адаптер LMX: hash.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1382)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_19518f19c39acde7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6352 (xxhash_modern: XXH3_hashLong_64b_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [Адаптер LMX: hash.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1382)

- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1337)

  Для производительности важно передавать размер секрета (когда он статический), чтобы compiler мог правильно оптимизировать векторизованный цикл. Это существенно влияет на производительность ключей "medium" (<1 KB)  при использовании набора инструкций AVX. Когда размер секрета неизвестен или на GCC 12 , где сочетание NO_INLINE и FORCE_INLINE нарушается - да, это XXH_NO_INLINE.

  **Форма вызова [`XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1337):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [Адаптер LMX: hash.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319)

  Источник: [xxhash.h:6367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6367) · [Адаптер LMX: hash.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319) · [xxhash.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [Адаптер LMX: hash.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_76e4fd68840a20c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6375 (xxhash_modern: XXH3_hashLong_64b_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [Адаптер LMX: hash.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319)

- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1377)

  Для производительности важно, чтобы XXH3_hashLong не был встроенным.

  **Форма вызова [`XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1377):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
  ```

  **Реализация в заголовке:** [xxhash.h:6431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [Адаптер LMX: hash.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362)

  Источник: [xxhash.h:6427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6427) · [Адаптер LMX: hash.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362) · [xxhash.h:6431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [Адаптер LMX: hash.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4dde472568b38433).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6431 (xxhash_modern: XXH3_hashLong_64b_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [Адаптер LMX: hash.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362)

- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1482)

  Создайте собственный ключ на основе изменения XXH3_kSecret по умолчанию с начальным значением, а затем используйте этот ключ для хеширования в длинном режиме.

  **Форма вызова [`XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1482):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта операция выполняется достаточно быстро, но, тем не менее, требует немного времени.
  Старайтесь избегать этого, когда это возможно (обычно, когда семя == 0).

  Для производительности важно, чтобы XXH3_hashLong не был встроенным. Не знаю почему (может быть, cache-память?), но разница большая и легко измеримая.

  </details>

  **Реализация в заголовке:** [xxhash.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [Адаптер LMX: hash.lm2:1465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465)

  Источник: [xxhash.h:6396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6396) · [Адаптер LMX: hash.lm2:1465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465) · [xxhash.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [Адаптер LMX: hash.lm2:1465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7f1d4dd4cfe24ed5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6408 (xxhash_modern: XXH3_hashLong_64b_withSeed_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [Адаптер LMX: hash.lm2:1465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465)

- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2561)

  **Форма вызова [`XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2561):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Реализация в заголовке:** [xxhash.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [Адаптер LMX: hash.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2543)

  Источник: [xxhash.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [Адаптер LMX: hash.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2543)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_524586ba69016a24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6272 (xxhash_modern: XXH3_hashLong_internal_loop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [Адаптер LMX: hash.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2543)

- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2127)

  Допущение: размер `secret` >= XXH3_SECRET_SIZE_MIN.

  **Форма вызова [`XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2127):**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  Источник: [xxhash.h:7041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7041) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115) · [xxhash.h:7045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7dd0123d5a75a41e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7045 (xxhash_modern: XXH3_len_0to16_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2169)

  **Форма вызова [`XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2169):**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  Источник: [xxhash.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1bb641face33291c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4741 (xxhash_modern: XXH3_len_0to16_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1574)

  **Форма вызова [`XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1574):**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [Адаптер LMX: hash.lm2:1560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

  Источник: [xxhash.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [Адаптер LMX: hash.lm2:1560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ee8fec7c4c35458e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7120 (xxhash_modern: XXH3_len_129to240_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [Адаптер LMX: hash.lm2:1560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1602)

  **Форма вызова [`XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1602):**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [Адаптер LMX: hash.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

  Источник: [xxhash.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [Адаптер LMX: hash.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_83f58f6ceabf9915).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4876 (xxhash_modern: XXH3_len_129to240_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [Адаптер LMX: hash.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1584)

  **Форма вызова [`XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1584):**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:7076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [Адаптер LMX: hash.lm2:1560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

  Источник: [xxhash.h:7076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [Адаптер LMX: hash.lm2:1560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_14073a38494508fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7076 (xxhash_modern: XXH3_len_17to128_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [Адаптер LMX: hash.lm2:1560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1613)

  Для ключей среднего диапазона XXH3 использует вариант Mum-hash.

  **Форма вызова [`XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1613):**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [Адаптер LMX: hash.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

  Источник: [xxhash.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4838) · [Адаптер LMX: hash.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588) · [xxhash.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [Адаптер LMX: hash.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_678646b6106d5e10).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4840 (xxhash_modern: XXH3_len_17to128_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [Адаптер LMX: hash.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2138)

  ======================================= XXH3 128 bits (также известный как вариант XXH128) ========================================== XXH3 с bit 128 имеет лучшее смешивание и прочность, чем вариант с bit 64, даже не считая значительно большего размер вывода.

  **Форма вызова [`XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2138):**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например, предпринимаются дополнительные шаги для уменьшения коллизий, зависящих от начального числа, во входных данных 17-240 byte (см. XXH3_mix16B и XXH128_mix32B). Обратите внимание, что эти шаги только смягчают, но не устраняют проблему: см. DISCLAIMER над XXH3_mix16B(), чтобы узнать о случаях, когда проблема решается.

  Эта сила, естественно, достигается за счет некоторой скорости, особенно на коротких дистанциях. Обратите внимание, что более длинные хэши работают примерно так же быстро, как битовая версия 64, поскольку в ней используется лишь небольшая модификация битового цикла 64.

  XXH128 также больше ориентирован на битовые машины 64. Для хэша _128-bit_ на bit 32 это по-прежнему очень быстро (обычно он очищает XXH64).

  </details>

  **Реализация в заголовке:** [xxhash.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  Источник: [xxhash.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6894) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115) · [xxhash.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_88193e53ee1f0912).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6914 (xxhash_modern: XXH3_len_1to3_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2178)

  При очень коротких длинах входных данных недостаточно, чтобы полностью скрыть секреты или использовать весь секрет.

  **Форма вызова [`XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2178):**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кроме того, мы можем выполнить лишь ограниченное количество микширований, прежде чем это существенно повлияет на производительность.

  Поэтому мы используем разные разделы секрета и всегда смешиваем два секретных образца с XOR. Это не должно влиять на производительность вариантов без семян или withSeed, поскольку все _should_ постоянно сворачивается современными compiler.

  Смешение XOR скрывает отдельные части секрета и увеличивает энтропию.

  Это добавляет дополнительный уровень прочности для пользовательских секретов.

  </details>

  **Реализация в заголовке:** [xxhash.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  Источник: [xxhash.h:4669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4669) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158) · [xxhash.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_cde1f4dee991ba72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4686 (xxhash_modern: XXH3_len_1to3_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2146)

  **Форма вызова [`XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2146):**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  Источник: [xxhash.h:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_437281d0da59dca0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6943 (xxhash_modern: XXH3_len_4to8_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2186)

  **Форма вызова [`XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2186):**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  Источник: [xxhash.h:4708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_561892d5a185d67b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4708 (xxhash_modern: XXH3_len_4to8_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2154)

  **Форма вызова [`XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2154):**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  Источник: [xxhash.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_70ecacebdba8189f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6970 (xxhash_modern: XXH3_len_9to16_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [Адаптер LMX: hash.lm2:2115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2194)

  **Форма вызова [`XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2194):**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
  ```

  **Реализация в заголовке:** [xxhash.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  Источник: [xxhash.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5c48a76a328d1805).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4724 (xxhash_modern: XXH3_len_9to16_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [Адаптер LMX: hash.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1555)

  DISCLAIMER: путь кода среднего размера, построенный на XXH3_mix16B() (длины от 17 до 240), имеет известные проблемы с коллизиями. XXH3 — это некриптографический хеш: устойчивость к коллизиям не является одной из его гарантий, а начальное число (или пользовательский секрет) только делает преднамеренные коллизии *усложняющими*, но не является границей безопасности. Тем не менее, эти недостатки документированы здесь, чтобы пользователи, полагающиеся на начальное значение низкой вероятности столкновения для каждой пары, знали, чего ожидать.

  **Форма вызова [`XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1555):**

  ```lm2
  hash\xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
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

  **Реализация в заголовке:** [xxhash.h:4806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [Адаптер LMX: hash.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541)

  Источник: [xxhash.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4751) · [Адаптер LMX: hash.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541) · [xxhash.h:4806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [Адаптер LMX: hash.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0c5cf4aec90544bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4806 (xxhash_modern: XXH3_mix16B)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [Адаптер LMX: hash.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541)

- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1536)

  **Форма вызова [`XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1536):**

  ```lm2
  hash\xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [Адаптер LMX: hash.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1528)

  Источник: [xxhash.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [Адаптер LMX: hash.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1528)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c77c83efa63e8677).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6305 (xxhash_modern: XXH3_mix2Accs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [Адаптер LMX: hash.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1528)

- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_de4f1a92b1b8b1e1)

  **Форма вызова `XXH3_scrambleAcc_avx2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)

  Источник: [xxhash.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_de4f1a92b1b8b1e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5177 (xxhash_modern: XXH3_scrambleAcc_avx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)

- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b727f5634931d72b)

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

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5089 (xxhash_modern: XXH3_scrambleAcc_avx512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5089) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211)

- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e30849b89f0144a5)

  **Форма вызова `XXH3_scrambleAcc_lasx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)

  Источник: [xxhash.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e30849b89f0144a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5856 (xxhash_modern: XXH3_scrambleAcc_lasx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)

- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1680c2be9980631b)

  **Форма вызова `XXH3_scrambleAcc_lsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)

  Источник: [xxhash.h:5792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1680c2be9980631b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5792 (xxhash_modern: XXH3_scrambleAcc_lsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)

- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b880b90303149929)

  **Форма вызова `XXH3_scrambleAcc_neon`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)

  Источник: [xxhash.h:5519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b880b90303149929).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5519 (xxhash_modern: XXH3_scrambleAcc_neon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)

- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_97f4f147cc069c63)

  **Форма вызова `XXH3_scrambleAcc_rvv`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)

  Источник: [xxhash.h:5939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_97f4f147cc069c63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5939 (xxhash_modern: XXH3_scrambleAcc_rvv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)

- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2290)

  Перемешивает аккумуляторы после прочтения большого фрагмента.

  **Форма вызова [`XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2290):**

  ```lm2
  hash\xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
  ```

  **Реализация в заголовке:** [xxhash.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [Адаптер LMX: hash.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281)

  Источник: [xxhash.h:6117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6117) · [Адаптер LMX: hash.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281) · [xxhash.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [Адаптер LMX: hash.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_31f0167e709bb7ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6122 (xxhash_modern: XXH3_scrambleAcc_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [Адаптер LMX: hash.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281)

- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d523b2b61a48315e)

  **Форма вызова `XXH3_scrambleAcc_sse2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)

  Источник: [xxhash.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d523b2b61a48315e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5284 (xxhash_modern: XXH3_scrambleAcc_sse2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)

- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6cebb4ceafdbe727)

  **Форма вызова `XXH3_scrambleAcc_vsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)

  Источник: [xxhash.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6cebb4ceafdbe727).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5614 (xxhash_modern: XXH3_scrambleAcc_vsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)

- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L2975)

  Вычисляет длинное умножение 32 на 64-bit.

  **Результат:** 64-битовое произведение младших bit 32 `x` и `y.`

  **Форма вызова [`XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L2975):**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64(input_x input_y)
  ```

  <a id="worked-capi_fc3a42549028395c"></a>
  **Пример на LMX · `XXH_mult32to64`**

  Соберём входные данные для `XXH_mult32to64` в одном описании метода.

  ```lm2
  ReadXXHMult32to64:
      hash\xxhash_modern\xxh_u64: x
      hash\xxhash_modern\xxh_u64: y
      return: hash\xxhash_modern\xxh_u64
      run:
          return: hash\xxhash_modern\XXH_mult32to64(x y)
  ```

  При вызове `run` получим значение типа `xxh_u64`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализовано в виде макроса.

  Обертывает `__emulu` на MSVC x86, потому что он имеет тенденцию вызывать `__allmul`, когда в этом нет необходимости (но в любом случае это не обязательно, речь идет об инструкциях 7 для выполнения умножения 64x64...). Поскольку мы знаем, что _always_ выдаст `MULL`, мы используем его вместо обычного method.

  Если вы компилируете для таких платформ, как Thumb-1, и у вас нет лучшего варианта, вы также можете написать здесь свою собственную длинную процедуру умножения.

  </details>

  **Реализация в заголовке:** [xxhash.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [Адаптер LMX: hash.lm2:2966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966)

  Источник: [xxhash.h:4433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4433) · [Адаптер LMX: hash.lm2:2966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966) · [xxhash.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [Адаптер LMX: hash.lm2:2966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fc3a42549028395c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4450 (xxhash_modern: XXH_mult32to64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [Адаптер LMX: hash.lm2:2966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966)

- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L2962)

  В XXH3_scalarRound(), GCC  и Clang есть аналогичная проблема с кодогенерацией, когда они выдают лишнюю mask и полное умножение-сложение 64-bit (MADD X-форма).

  **Форма вызова [`XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L2962):**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хотя это может показаться не таким уж большим, поскольку AArch64 представляет собой 64-битную архитектуру, только большие проекты Cortex имеют полный 64-битный множитель.

  На маленьких ядрах используется меньший множитель 32, а полные множители 64 расширяются до 2-3  в микрокоде. Это имеет серьезный штраф в виде циклов задержки до 4 и циклов остановки 2 в конвейере умножения.

  К счастью, AArch64 по-прежнему предоставляет длинное сложение умножения 32 (UMADDL), которое не имеет этого недостатка и автоматически выполняет mask.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [Адаптер LMX: hash.lm2:2951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951) · [xxhash.h:6036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6036) · [Адаптер LMX: hash.lm2:2951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951)

  Источник: [xxhash.h:6012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6012) · [Адаптер LMX: hash.lm2:2951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951) · [xxhash.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [Адаптер LMX: hash.lm2:2951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_afa73e02fa14ab14).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6027 (xxhash_modern: XXH_mult32to64_add64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [Адаптер LMX: hash.lm2:2951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951)

- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1121)

  **Форма вызова [`XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1121):**

  ```lm2
  hash\xxhash_modern\XXH_readBE32(input_memPtr)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116) · [xxhash.h:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2886) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

  Источник: [xxhash.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_07fa92b2f3cf2af4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2871 (xxhash_modern: XXH_readBE32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1136)

  **Форма вызова [`XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1136):**

  ```lm2
  hash\xxhash_modern\XXH_readBE64(input_memPtr)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131) · [xxhash.h:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3455) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

  Источник: [xxhash.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2f5aee7c7a1cd1de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3436 (xxhash_modern: XXH_readBE64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1127)

  XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

  **Форма вызова [`XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1127):**

  ```lm2
  hash\xxhash_modern\XXH_readLE32(input_memPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это идеально подходит для старых compiler, которые не встраивают memcpy.

  </details>

  **Реализация в заголовке — варианты исходников:** [xxhash.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116) · [xxhash.h:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2881) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

  Источник: [xxhash.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2855) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116) · [xxhash.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5e1ac1ea1e2590ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2862 (xxhash_modern: XXH_readLE32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [Адаптер LMX: hash.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1432)

  **Форма вызова [`XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1432):**

  ```lm2
  hash\xxhash_modern\XXH_readLE32_align(input_ptr input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [Адаптер LMX: hash.lm2:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1424)

  Источник: [xxhash.h:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [Адаптер LMX: hash.lm2:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1424)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_804afe076de25b07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2893 (xxhash_modern: XXH_readLE32_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [Адаптер LMX: hash.lm2:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1424)

- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1142)

  XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

  **Форма вызова [`XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1142):**

  ```lm2
  hash\xxhash_modern\XXH_readLE64(input_memPtr)
  ```

  **Реализация в заголовке — варианты исходников:** [xxhash.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131) · [xxhash.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3450) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

  Источник: [xxhash.h:3420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3420) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131) · [xxhash.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fe72815877933aa8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3423 (xxhash_modern: XXH_readLE64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [Адаптер LMX: hash.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1444)

  **Форма вызова [`XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1444):**

  ```lm2
  hash\xxhash_modern\XXH_readLE64_align(input_ptr input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [Адаптер LMX: hash.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1436)

  Источник: [xxhash.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [Адаптер LMX: hash.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1436)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2f93d7b29162ead5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3462 (xxhash_modern: XXH_readLE64_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [Адаптер LMX: hash.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1436)

- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2110)

  **Форма вызова [`XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2110):**

  ```lm2
  hash\xxhash_modern\XXH_writeLE64(input_dst input_v64)
  ```

  **Реализация в заголовке:** [xxhash.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [Адаптер LMX: hash.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2104)

  Источник: [xxhash.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [Адаптер LMX: hash.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2104)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ae623d17919ef79c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4987 (xxhash_modern: XXH_writeLE64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [Адаптер LMX: hash.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2104)

- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2451)

  **Форма вызова [`XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2451):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [Адаптер LMX: hash.lm2:2444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2444)

  Источник: [xxhash.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [Адаптер LMX: hash.lm2:2444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2444)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2c812dbc84f99651).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5205 (xxhash_modern: XXH3_initCustomSecret_avx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [Адаптер LMX: hash.lm2:2444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2444)

- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2462)

  **Форма вызова [`XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2462):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [Адаптер LMX: hash.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2455)

  Источник: [xxhash.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [Адаптер LMX: hash.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2455)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1033cd4bc5d1d922).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5112 (xxhash_modern: XXH3_initCustomSecret_avx512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [Адаптер LMX: hash.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2455)

- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2473)

  **Форма вызова [`XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2473):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
  ```

  **Реализация в заголовке:** [xxhash.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [Адаптер LMX: hash.lm2:2466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2466)

  Источник: [xxhash.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [Адаптер LMX: hash.lm2:2466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2466)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ff8234e5a59128ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5312 (xxhash_modern: XXH3_initCustomSecret_sse2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [Адаптер LMX: hash.lm2:2466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2466)

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 32-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 32-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1460)

  Вычисляет битовый хэш 32 для `input` с помощью xxHash32.

  **Результат:** Вычисленное значение 32-bit xxHash32.

  **Форма вызова [`XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1460):**

  ```lm2
  hash\xxhash_modern\XXH32(input_input input_length input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3207) · [Адаптер LMX: hash.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449)

  Источник: [xxhash.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-628) · [Адаптер LMX: hash.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449) · [xxhash.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-644) · [Адаптер LMX: hash.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_327485432ae5d732).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:644 (xxhash_modern: XXH32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-644) · [Адаптер LMX: hash.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449)

  <a id="scenario-xxhash-binary-length"></a>
  **Хешировать байты после нулевого значения**

  Возьмём четыре байта: a, b, 0 и c. Передадим XXH32 явную длину, чтобы нулевой байт не обрезал сообщение как строковый терминатор.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"

  XxhashBinaryLength:
      return: int
      run:
          []char: known := "abc"
          []uchar: bytes := [97 98 0 99]
          hash\xxhash_modern\XXH32_hash_t: whole := hash\XXH32(@bytes[0] 4 0)
          hash\xxhash_modern\XXH32_hash_t: prefix := hash\XXH32(@bytes[0] 2 0)
          if: whole = prefix || hash\XXH32(@known[0] 3 0) != 0x32d153ff
              return: 1
          if: hash\XXH32(@bytes[0] 4 42) = whole
              return: 1
          Standard\puts("xxhash-binary-length: ok")
          return: 0
  ```

  Хеш четырёх байтов отличается от хеша первых двух. Дополнительный известный вектор «abc» даёт 0x32D153FF при seed=0.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.lm3&lang=ru&ref=main#line-1)

- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2508)

  Потребляет блок данных для XXH32().

  **Результат:** конечный pointer ввода.

  **Форма вызова [`XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2508):**

  ```lm2
  hash\xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [Адаптер LMX: hash.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494)

  Источник: [xxhash.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3030) · [Адаптер LMX: hash.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494) · [xxhash.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [Адаптер LMX: hash.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5218d1d4ff9231ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3037 (xxhash_modern: XXH32_consumeLong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [Адаптер LMX: hash.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494)

- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2815)

  Возвращает рассчитанное значение хеш-функции из `XXH32_state_t`.

  **Результат:** Вычисленное значение 32-bit xxHash32 из этого состояния.

  **Форма вызова [`XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2815):**

  ```lm2
  hash\xxhash_modern\XXH32_digest(input_statePtr)
  ```

  <a id="worked-capi_b75898e006e14d91"></a>
  **Пример на LMX · `XXH32_digest`**

  Соберём входные данные для `XXH32_digest` в одном описании метода.

  ```lm2
  ReadXXH32Digest:
      const: @hash\xxhash_modern\XXH32_state_t: statePtr
      return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
      run:
          return: hash\xxhash_modern\XXH32_digest(statePtr)
  ```

  При вызове `run` получим значение типа `XXH_PUREF_XXH32_hash_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  statePtr не должен быть `NULL`.

  предварительно:
  примечание:
  Вызов XXH32_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

  см.: `streaming_example` "Streaming Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3305) · [Адаптер LMX: hash.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808)

  Источник: [xxhash.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-731) · [Адаптер LMX: hash.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808) · [xxhash.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-747) · [Адаптер LMX: hash.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b75898e006e14d91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:747 (xxhash_modern: XXH32_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-747) · [Адаптер LMX: hash.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808)

- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2211)

  **Форма вызова [`XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2211):**

  ```lm2
  hash\xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [Адаптер LMX: hash.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)

  Источник: [xxhash.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [Адаптер LMX: hash.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4857118e968f6b43).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3181 (xxhash_modern: XXH32_endian_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [Адаптер LMX: hash.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)

- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2826)

  Объединяет дорожки аккумулятора для XXH32().

  **Форма вызова [`XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2826):**

  ```lm2
  hash\xxhash_modern\XXH32_mergeAccs(input_acc)
  ```

  **Реализация в заголовке:** [xxhash.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [Адаптер LMX: hash.lm2:2820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820)

  Источник: [xxhash.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3059) · [Адаптер LMX: hash.lm2:2820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820) · [xxhash.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [Адаптер LMX: hash.lm2:2820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e6443bdf92ae6edc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3064 (xxhash_modern: XXH32_mergeAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [Адаптер LMX: hash.lm2:2820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820)

<a id="example-capi_327485432ae5d732"></a>
#### Пример на LMX · `XXH32`

Вычислим 32-битный хеш трёх байтов ASCII `abc` с начальным значением 0.

```lm2
TextHash:
    const: @: bytes
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        size_t: length := 3
        hash\xxhash_modern\XXH32_hash_t: seed := 0
        return: hash\xxhash_modern\XXH32(bytes length seed)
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

- [`hash\XXH64`](../../docs/core_catalog/bindings/hash.lm2#L1956)

  Вычисляет битовый хэш 64 для `input` с помощью xxHash64.

  **Результат:** Вычисленное значение 64-bit xxHash64.

  **Форма вызова [`XXH64`](../../docs/core_catalog/bindings/hash.lm2#L1956):**

  ```lm2
  hash\xxhash_modern\XXH64(input_input input_length input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно:
  memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

  см. пример: `single_shot_example` "Single Shot Example" .

  </details>

  **Реализация в заголовке:** [xxhash.h:3705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3705) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

  Источник: [xxhash.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-893) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936) · [xxhash.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-909) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9414e22b0fb42608).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:909 (xxhash_modern: XXH64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-909) · [Адаптер LMX: hash.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2608)

  Потребляет блок данных для XXH64().

  **Результат:** конечный pointer ввода.

  **Форма вызова [`XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2608):**

  ```lm2
  hash\xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [Адаптер LMX: hash.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594)

  Источник: [xxhash.h:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3557) · [Адаптер LMX: hash.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594) · [xxhash.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [Адаптер LMX: hash.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6eb37a2d22285302).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3564 (xxhash_modern: XXH64_consumeLong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [Адаптер LMX: hash.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594)

- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2777)

  Возвращает вычисленное значение хеш-функции из `XXH64_state_t`.

  **Результат:** Вычисленное значение 64-bit xxHash64 из этого состояния.

  **Форма вызова [`XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2777):**

  ```lm2
  hash\xxhash_modern\XXH64_digest(input_statePtr)
  ```

  <a id="worked-capi_0dc543cb77af2d6b"></a>
  **Пример на LMX · `XXH64_digest`**

  Соберём входные данные для `XXH64_digest` в одном описании метода.

  ```lm2
  ReadXXH64Digest:
      @hash\xxhash_modern\XXH_NOESCAPE_const_XXH64_state_t: statePtr
      return: hash\xxhash_modern\XXH_PUREF_XXH64_hash_t
      run:
          return: hash\xxhash_modern\XXH64_digest(statePtr)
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

  **Реализация в заголовке:** [xxhash.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3800) · [Адаптер LMX: hash.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770)

  Источник: [xxhash.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-997) · [Адаптер LMX: hash.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770) · [xxhash.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1013) · [Адаптер LMX: hash.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0dc543cb77af2d6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1013 (xxhash_modern: XXH64_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1013) · [Адаптер LMX: hash.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770)

  <a id="scenario-xxhash-stream-snapshot"></a>
  **Снять промежуточный хеш и продолжить поток**

  Подадим в XXH64 сначала «first-», снимем промежуточный хеш и добавим «second». Состояние создаётся один раз, seed равен 42.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"

  XxhashStreamSnapshot:
      return: int
      run:
          []char: first := "first-"
          []char: second := "second"
          []char: whole := "first-second"
          @hash\xxhash_modern\XXH64_state_t: state := hash\XXH64_createState()
          if: state = 0
              return: 1
          int: failed := hash\XXH64_reset(state 42) != 0
          if: failed = 0
              failed := hash\XXH64_update(state @first[0] 6) != 0
          if: failed = 0
              failed := hash\XXH64_digest(state) != hash\XXH64(@first[0] 6 42)
          if: failed = 0
              failed := hash\XXH64_update(state @second[0] 6) != 0
          if: failed = 0
              failed := hash\XXH64_digest(state) != hash\XXH64(@whole[0] 12 42)
          if: hash\XXH64_freeState(state) != 0 || failed != 0
              return: 1
          Standard\puts("xxhash-stream-snapshot: ok")
          return: 0
  ```

  Промежуточный хеш соответствует префиксу, а окончательный — всему сообщению. Операция digest не сбрасывает накопленное состояние.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.lm3&lang=ru&ref=main#line-1)

- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2229)

  Реализация `XXH64`().

  **Результат:** Рассчитанный хэш.

  **Форма вызова [`XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2229):**

  ```lm2
  hash\xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
  ```

  **Реализация в заголовке:** [xxhash.h:3682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [Адаптер LMX: hash.lm2:2216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216)

  Источник: [xxhash.h:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3673) · [Адаптер LMX: hash.lm2:2216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216) · [xxhash.h:3682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [Адаптер LMX: hash.lm2:2216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d215c06bd00a4190).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3682 (xxhash_modern: XXH64_endian_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [Адаптер LMX: hash.lm2:2216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216)

- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2837)

  Объединяет дорожки аккумулятора для XXH64().

  **Форма вызова [`XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2837):**

  ```lm2
  hash\xxhash_modern\XXH64_mergeAccs(input_acc)
  ```

  **Реализация в заголовке:** [xxhash.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [Адаптер LMX: hash.lm2:2831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831)

  Источник: [xxhash.h:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3595) · [Адаптер LMX: hash.lm2:2831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831) · [xxhash.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [Адаптер LMX: hash.lm2:2831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b2d79ba51ae27877).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3600 (xxhash_modern: XXH64_mergeAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [Адаптер LMX: hash.lm2:2831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831)

<a id="purpose-representation"></a>
## Представление и сравнение

Готовый хеш преобразуется в устойчивую байтовую запись или сравнивается с другим результатом того же формата.

| Аргументы | Назначение и применение |
| --- | --- |
| `hash`, `dst`, `src` | Числовой хеш и каноническое big-endian представление размером 4/8/16 байт для XXH32/64/128. `canonicalFromHash` записывает `dst`, `hashFromCanonical` читает `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Два 128-битных хеша: `cmp` получает адреса и возвращает порядок, `isEqual` получает значения и проверяет равенство. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1694)

  Преобразует `XXH128_hash_t` в `XXH128_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1694):**

  ```lm2
  hash\xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7422) · [Адаптер LMX: hash.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687)

  Источник: [xxhash.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1601) · [Адаптер LMX: hash.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687) · [xxhash.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1611) · [Адаптер LMX: hash.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_a977de4c77947022).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1611 (xxhash_modern: XXH128_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1611) · [Адаптер LMX: hash.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687)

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
          []char: name := "asset/texture.png"
          hash\xxhash_modern\XXH128_hash_t: value := hash\XXH3_128bits(@name[0] 17)
          XxhashNative\Canonical128: bytes
          hash\XXH128_canonicalFromHash(@bytes value)
          hash\xxhash_modern\XXH128_hash_t: restored := hash\XXH128_hashFromCanonical(@bytes)
          if: restored\low64 != value\low64 || restored\high64 != value\high64
              return: 1
          if: bytes\digest[0] != ((value\high64 >> 56) & 255)
              return: 1
          if: bytes\digest[15] != (value\low64 & 255)
              return: 1
          Standard\puts("xxhash-canonical-128: ok")
          return: 0
  ```

  Обратное преобразование восстанавливает обе 64-битные половины. Первым записан старший байт старшей половины, поэтому сохранённое представление не зависит от порядка байтов процессора.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.lm3&lang=ru&ref=main#line-1)

- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2791)

  Сравнивает два `XXH128_hash_t`

  **Результат:** >0, если `h128_1`  > `h128_2`
  =0 if `h128_1` == `h128_2`
  <0 if `h128_1`  < `h128_2`

  **Форма вызова [`XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2791):**

  ```lm2
  hash\xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот компаратор совместим с `qsort()`/`bsearch()`. стандартной библиотеки stdlib.

  </details>

  **Реализация в заголовке:** [xxhash.h:7408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7408) · [Адаптер LMX: hash.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782)

  Источник: [xxhash.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1582) · [Адаптер LMX: hash.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782) · [xxhash.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1594) · [Адаптер LMX: hash.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_82050e4386a73973).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1594 (xxhash_modern: XXH128_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1594) · [Адаптер LMX: hash.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782)

- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2730)

  Преобразует `XXH128_canonical_t` в собственный `XXH128_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2730):**

  ```lm2
  hash\xxhash_modern\XXH128_hashFromCanonical(input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:7435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7435) · [Адаптер LMX: hash.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723)

  Источник: [xxhash.h:1613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1613) · [Адаптер LMX: hash.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723) · [xxhash.h:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1624) · [Адаптер LMX: hash.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f83924b708b24616).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1624 (xxhash_modern: XXH128_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1624) · [Адаптер LMX: hash.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723)

- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L721)

  Проверьте равенство двух значений XXH128_hash_t.

  **Результат:** `1`, если `h1` и `h2` равны.
  `0`, если это не так.

  **Форма вызова [`XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L721):**

  ```lm2
  hash\xxhash_modern\XXH128_isEqual(input_h1 input_h2)
  ```

  **Реализация в заголовке:** [xxhash.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7397) · [Адаптер LMX: hash.lm2:712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712)

  Источник: [xxhash.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1571) · [Адаптер LMX: hash.lm2:712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712) · [xxhash.h:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1580) · [Адаптер LMX: hash.lm2:712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b00a50d9054b3b6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1580 (xxhash_modern: XXH128_isEqual)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1580) · [Адаптер LMX: hash.lm2:712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712)

- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1625)

  Преобразует `XXH32_hash_t` в `XXH32_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1625):**

  ```lm2
  hash\xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3324) · [Адаптер LMX: hash.lm2:1618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618)

  Источник: [xxhash.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-759) · [Адаптер LMX: hash.lm2:1618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618) · [xxhash.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-770) · [Адаптер LMX: hash.lm2:1618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f930caf481ee0e13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:770 (xxhash_modern: XXH32_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-770) · [Адаптер LMX: hash.lm2:1618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618)

- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2803)

  Преобразует `XXH32_canonical_t` в собственный `XXH32_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2803):**

  ```lm2
  hash\xxhash_modern\XXH32_hashFromCanonical(input_src)
  ```

  <a id="worked-capi_1a816a8a97e669ae"></a>
  **Пример на LMX · `XXH32_hashFromCanonical`**

  Соберём входные данные для `XXH32_hashFromCanonical` в одном описании метода.

  ```lm2
  ReadXXH32HashFromCanonical:
      const: @hash\xxhash_modern\XXH32_canonical_t: src
      return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
      run:
          return: hash\xxhash_modern\XXH32_hashFromCanonical(src)
  ```

  При вызове `run` получим значение типа `XXH_PUREF_XXH32_hash_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3331) · [Адаптер LMX: hash.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796)

  Источник: [xxhash.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-772) · [Адаптер LMX: hash.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796) · [xxhash.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-784) · [Адаптер LMX: hash.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1a816a8a97e669ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:784 (xxhash_modern: XXH32_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-784) · [Адаптер LMX: hash.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796)

- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1836)

  Преобразует `XXH64_hash_t` в `XXH64_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1836):**

  ```lm2
  hash\xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3819) · [Адаптер LMX: hash.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829)

  Источник: [xxhash.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1022) · [Адаптер LMX: hash.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829) · [xxhash.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1033) · [Адаптер LMX: hash.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_500862020779b3c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1033 (xxhash_modern: XXH64_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1033) · [Адаптер LMX: hash.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829)

- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2765)

  Преобразует `XXH64_canonical_t` в собственный `XXH64_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2765):**

  ```lm2
  hash\xxhash_modern\XXH64_hashFromCanonical(input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src не должен быть `NULL`.

  предварительно:
  см.: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Реализация в заголовке:** [xxhash.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3827) · [Адаптер LMX: hash.lm2:2758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758)

  Источник: [xxhash.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1035) · [Адаптер LMX: hash.lm2:2758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758) · [xxhash.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1047) · [Адаптер LMX: hash.lm2:2758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_bb994af40cae9290).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1047 (xxhash_modern: XXH64_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1047) · [Адаптер LMX: hash.lm2:2758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758)

[Все группы операторов](../operators.ru.md)
