# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `hash`.

Хеш удобно использовать как короткий ключ для поиска и сравнения данных. Однократная форма обрабатывает готовый массив; потоковая инициализирует состояние, принимает части через update и выдаёт итог через final или digest. Варианты с seed включают это начальное значение в вычисление.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L533) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L674) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| xxHash | [Справка](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L749) | Быстрые некриптографические контрольные суммы для воспроизводимого хеширования явных диапазонов байтов. |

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

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1768)

  Копирует один `XXH32_state_t` в другой.

  **Форма вызова [`XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1768):**

  ```lm2
  hash\xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3242)

  Источник: [xxhash.h:680](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L680) · [xxhash.h:688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f0ff099a1bef78b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_copyState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L688)

- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2712)

  Выделяет `XXH32_state_t`.

  **Результат:** Выделенный pointer `XXH32_state_t` в случае успеха.
  `NULL` при сбое.

  **Форма вызова [`XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2712):**

  ```lm2
  hash\xxhash_modern\XXH32_createState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [xxhash.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3230)

  Источник: [xxhash.h:656](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L656) · [xxhash.h:666](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5f5baa759e6ce78c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_createState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L666)

- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2742)

  Освобождает `XXH32_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова [`XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2742):**

  ```lm2
  hash\xxhash_modern\XXH32_freeState(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3235)

  Источник: [xxhash.h:667](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L667) · [xxhash.h:679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_07a17da11114e842).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_freeState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L679)

- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2338)

  Устанавливает начальное состояние аккумулятора для XXH32().

  **Форма вызова [`XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2338):**

  ```lm2
  hash\xxhash_modern\XXH32_initAccs(input_acc input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021)

  Источник: [xxhash.h:3016](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3016) · [xxhash.h:3021](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3021)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2ee85297ab4566e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_initAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3021)

- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1740)

  Сбрасывает `XXH32_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1740):**

  ```lm2
  hash\xxhash_modern\XXH32_reset(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3248)

  Источник: [xxhash.h:690](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L690) · [xxhash.h:706](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7ed9c99e4054dc25).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L706)

- [`hash\XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1756)

  Потребляет блок от `input` до `XXH32_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1756):**

  ```lm2
  hash\xxhash_modern\XXH32_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3259)

  Источник: [xxhash.h:708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L708) · [xxhash.h:729](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L729)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_afd807ac54ad629a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L729)

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Состояние потокового XXH3; reset начинает вычисление, update добавляет данные, copy читает источник и изменяет назначение. |
| `input`, `length`, `len` | Очередной входной диапазон и длина в байтах. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed` либо входной `secret` длиной не менее `XXH3_SECRET_SIZE_MIN` байт. После reset-with-`secret` его память сохраняют на всё время использования состояния. |
| `f_acc`, `f_scramble` | Функции накопления и перемешивания XXH3, выбирающие вычислительный вариант update. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2776)

  Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2776):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7343)

  Источник: [xxhash.h:1462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1462) · [xxhash.h:1480](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1480)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c295a4eb7bfa9f71).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1480)

- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1871)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.
  Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
  Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

  **Форма вызова [`XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1871):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7350)

  Источник: [xxhash.h:1502](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1502) · [xxhash.h:1524](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1524)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_32669b2540cba4e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_reset_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1524)

- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1912)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1912):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7364)

  Источник: [xxhash.h:2019](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2019) · [xxhash.h:2041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2041)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_beda811d0ec6b580).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_reset_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2041)

- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1807)

  Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1807):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7357)

  Источник: [xxhash.h:1482](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1482) · [xxhash.h:1501](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1501)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c950430659a45a49).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_reset_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1501)

- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1843)

  Потребляет блок от `input` до `XXH3_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1843):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7371)

  Источник: [xxhash.h:1526](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1526) · [xxhash.h:1547](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1547)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4eda636f720c2859).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1547)

- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2783)

  Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2783):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6637)

  Источник: [xxhash.h:1250](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1250) · [xxhash.h:1269](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1269)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e1a146a1d437ea73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1269)

- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1880)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1880):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6646)

  Источник: [xxhash.h:1293](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1293) · [xxhash.h:1317](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1317)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9d193616e3617606).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_reset_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1317)

- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1922)

  Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1922):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6669)

  Источник: [xxhash.h:2001](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2001) · [xxhash.h:2015](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2015)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9ee0059ba486dbb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_reset_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2015)

- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1815)

  Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1815):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6657)

  Источник: [xxhash.h:1271](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1271) · [xxhash.h:1291](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1291)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7275c9571c507885).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_reset_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1291)

- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1852)

  Потребляет блок от `input` до `XXH3_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1852):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6833)

  Источник: [xxhash.h:1319](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1319) · [xxhash.h:1340](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9e4f9a416fc81057).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1340)

- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1827)

  Копирует один `XXH3_state_t` в другой.

  **Форма вызова [`XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1827):**

  ```lm2
  hash\xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6603)

  Источник: [xxhash.h:1240](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1240) · [xxhash.h:1248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1248)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4653973ef0bd52e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_copyState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1248)

- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2720)

  **Форма вызова [`XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2720):**

  ```lm2
  hash\xxhash_modern\XXH3_createState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [xxhash.h:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6575)

  Источник: [xxhash.h:1237](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1237)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1a9533d99101ec50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_createState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1237)

- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2752)

  **Форма вызова [`XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2752):**

  ```lm2
  hash\xxhash_modern\XXH3_freeState(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6595)

  Источник: [xxhash.h:1238](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1238) · [xxhash.h:6587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6587)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_06463f115aee73fc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_freeState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1238)

- [`hash\XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1352)

  Эта function принимает f_acc и f_scramble в качестве function pointer, что позволяет реализовать несколько вариантов с разными этапами ускорения и скремблирования. Это особенно полезно для реализации нескольких вариантов векторов с разными внутренними function.

  **Форма вызова [`XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1352):**

  ```lm2
  hash\xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742)

  Источник: [xxhash.h:6737](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6737) · [xxhash.h:6742](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6742)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7e40c7143c800e01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6742)

- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1894)

  Эту процедуру используют как XXH3_64bits_update, так и XXH3_128bits_update.

  **Форма вызова [`XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1894):**

  ```lm2
  hash\xxhash_modern\XXH3_update_regular(input_state input_input input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825)

  Источник: [xxhash.h:6821](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6821) · [xxhash.h:6825](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6825)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_91f925b5ad5e4c93).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_update_regular](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6825)

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH64; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 64-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |
| `hash`, `ptr`, `len`, `align` | В `finalize` — частичный хеш, хвост входа, его длина в байтах и признак выравнивания памяти. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1976)

  Копирует один `XXH64_state_t` в другой.

  **Форма вызова [`XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1976):**

  ```lm2
  hash\xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3739)

  Источник: [xxhash.h:946](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L946) · [xxhash.h:954](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f50f353f7d790d74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_copyState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L954)

- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2730)

  Выделяет `XXH64_state_t`.

  **Результат:** Выделенный pointer `XXH64_state_t` в случае успеха.
  `NULL` при сбое.

  **Форма вызова [`XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2730):**

  ```lm2
  hash\xxhash_modern\XXH64_createState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [xxhash.h:3727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3727)

  Источник: [xxhash.h:921](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L921) · [xxhash.h:931](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ad37dd8a3a733aff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_createState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L931)

- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2691)

  Обрабатывает последние 0-31 byte `ptr.`.

  **Результат:** Окончательный хеш

  **Форма вызова [`XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2691):**

  ```lm2
  hash\xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638)

  Источник: [xxhash.h:3622](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3622) · [xxhash.h:3638](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3638)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6466829dba2afc95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_finalize](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3638)

- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2764)

  Освобождает `XXH64_state_t`.

  **Результат:** `XXH_OK`.

  **Форма вызова [`XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2764):**

  ```lm2
  hash\xxhash_modern\XXH64_freeState(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3732)

  Источник: [xxhash.h:933](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L933) · [xxhash.h:944](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L944)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c6cd13b317a9dea6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_freeState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L944)

- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2350)

  Устанавливает начальное состояние аккумулятора для XXH64().

  **Форма вызова [`XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2350):**

  ```lm2
  hash\xxhash_modern\XXH64_initAccs(input_acc input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548)

  Источник: [xxhash.h:3543](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3543) · [xxhash.h:3548](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3548)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7ed2d2c8ea97a947).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_initAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3548)

- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1948)

  Сбрасывает `XXH64_state_t`, чтобы начать новый хэш.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1948):**

  ```lm2
  hash\xxhash_modern\XXH64_reset(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3745)

  Источник: [xxhash.h:956](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L956) · [xxhash.h:972](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L972)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e70bc7022925e138).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L972)

- [`hash\XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1964)

  Потребляет блок от `input` до `XXH64_state_t`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1964):**

  ```lm2
  hash\xxhash_modern\XXH64_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3755)

  Источник: [xxhash.h:974](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L974) · [xxhash.h:995](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_33d0039e2448633a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L995)

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | Состояние MD4, MD5 или SHA-1: init подготавливает его, update добавляет очередную порцию, final завершает вычисление. |
| `input`, `inputLen` | Входные байты и их количество; SHA-1 `update_binary` читает их без преобразования кодировки. |
| `digest` | Выход хеша: 16 байт для MD4/MD5, 20 байт для SHA-1. |
| `xlate` | Подготовленное преобразование кодировки, связываемое с контекстом MD4. |

- [`hash\md4_final`](../../docs/core_catalog/bindings/hash.lm2#L318)

  Доработка MD4. Завершает операцию дайджеста сообщения MD4, записывая дайджест сообщения и обнуляя context.

  **Форма вызова [`apr_md4_final`](../../docs/core_catalog/bindings/hash.lm2#L318):**

  ```lm2
  hash\apr_util\md4_final(input_digest input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-246)

  Источник: [apr_md4.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L110) · [apr_md4.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_14fdb0e8c57c6028).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_init`](../../docs/core_catalog/bindings/hash.lm2#L423)

  MD4 Инициализируйте. Начинает операцию MD4, записывая новый context.

  **Форма вызова [`apr_md4_init`](../../docs/core_catalog/bindings/hash.lm2#L423):**

  ```lm2
  hash\apr_util\md4_init(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md4.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-114)

  Источник: [apr_md4.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L80) · [apr_md4.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c98dc22cfc652bad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_update`](../../docs/core_catalog/bindings/hash.lm2#L218)

  MD4 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD4, обрабатывая другой блок сообщения и обновляя context.

  **Форма вызова [`apr_md4_update`](../../docs/core_catalog/bindings/hash.lm2#L218):**

  ```lm2
  hash\apr_util\md4_update(input_context input_input input_inputLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md4.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-160)

  Источник: [apr_md4.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L99) · [apr_md4.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_55407dfe1f9da87b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_final`](../../docs/core_catalog/bindings/hash.lm2#L346)

  Доработка MD5. Завершает операцию дайджеста сообщения MD5, записывая дайджест сообщения и обнуляя context.

  **Форма вызова [`apr_md5_final`](../../docs/core_catalog/bindings/hash.lm2#L346):**

  ```lm2
  hash\apr_util\md5_final(input_digest input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md5.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-288)

  Источник: [apr_md5.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L113) · [apr_md5.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a44d7ef737ab2cb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_init`](../../docs/core_catalog/bindings/hash.lm2#L434)

  MD5 Инициализируйте. Начинает операцию MD5, записывая новый context.

  **Форма вызова [`apr_md5_init`](../../docs/core_catalog/bindings/hash.lm2#L434):**

  ```lm2
  hash\apr_util\md5_init(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md5.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-145)

  Источник: [apr_md5.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L87) · [apr_md5.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cb9b413e34888401).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_update`](../../docs/core_catalog/bindings/hash.lm2#L248)

  MD5 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD5, обрабатывая другой блок сообщения и обновляя context.

  **Форма вызова [`apr_md5_update`](../../docs/core_catalog/bindings/hash.lm2#L248):**

  ```lm2
  hash\apr_util\md5_update(input_context input_input input_inputLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md5.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-278)

  Источник: [apr_md5.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L102) · [apr_md5.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f3ad172afc5d1165).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L358)

  Завершить расчет дайджеста SHA.

  **Форма вызова [`apr_sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L358):**

  ```lm2
  hash\apr_util\sha1_final(input_digest input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_sha1.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-313)

  Источник: [apr_sha1.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L109) · [apr_sha1.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b728ed9a844c0ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L444)

  Инициализируйте дайджест SHA.

  **Форма вызова [`apr_sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L444):**

  ```lm2
  hash\apr_util\sha1_init(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_sha1.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-206)

  Источник: [apr_sha1.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L84) · [apr_sha1.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9c1da02650e06b80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L276)

  Обновите дайджест SHA.

  **Форма вызова [`apr_sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L276):**

  ```lm2
  hash\apr_util\sha1_update(input_context input_input input_inputLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_sha1.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-259)

  Источник: [apr_sha1.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L90) · [apr_sha1.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f2de77e29514fb87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L290)

  Обновите дайджест SHA двоичными данными.

  **Форма вызова [`apr_sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L290):**

  ```lm2
  hash\apr_util\sha1_update_binary(input_context input_input input_inputLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_sha1.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-220)

  Источник: [apr_sha1.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L99) · [apr_sha1.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f73327a5e4540cbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L232)

  Настройка перевода MDr4. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

  **Форма вызова [`apr_md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L232):**

  ```lm2
  hash\apr_util\md4_set_xlate(input_context input_xlate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md4.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-136)

  Источник: [apr_md4.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L87) · [apr_md4.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L93)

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

- [`hash\crc16`](../../docs/core_catalog/bindings/hash.lm2#L708)

  Вычислите значение CRC-16 .

  **Результат:** значение контрольной суммы CRC-16  всех блоков в dataset.

  **Форма вызова [`SDL_crc16`](../../docs/core_catalog/bindings/hash.lm2#L708):**

  ```lm2
  hash\sdl\crc16(input_crc input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_crc16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc16.c&lang=ru#line-44)

  Источник: [SDL_stdinc.h:2419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2419) · [SDL_stdinc.h:2438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2438)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e67165b01fdd7123).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_crc16](https://wiki.libsdl.org/SDL3/SDL_crc16) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\sdl\crc32`](../../docs/core_catalog/bindings/hash.lm2#L724)

  Вычислите значение CRC-32 .

  **Результат:** значение контрольной суммы CRC-32  всех блоков в dataset.

  **Форма вызова [`SDL_crc32`](../../docs/core_catalog/bindings/hash.lm2#L724):**

  ```lm2
  hash\sdl\crc32(input_crc input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_crc32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc32.c&lang=ru#line-42)

  Источник: [SDL_stdinc.h:2440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2440) · [SDL_stdinc.h:2459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c67f571e9728a59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_crc32](https://wiki.libsdl.org/SDL3/SDL_crc32) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L740)

  Вычислите 32-битное значение MurmurHash3 для блока данных.

  **Результат:** битовое хэш-значение Murmur3 32.

  **Форма вызова [`SDL_murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L740):**

  ```lm2
  hash\sdl\murmur3_32(input_data input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_murmur3.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_murmur3.c&lang=ru#line-35)

  Источник: [SDL_stdinc.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2461) · [SDL_stdinc.h:2485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43cd7e28c7b3963c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_murmur3_32](https://wiki.libsdl.org/SDL3/SDL_murmur3_32) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1252)

  Выполняет невыровненную векторную загрузку и меняет местами ее byte с прямым порядком byte.

  **Форма вызова [`XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1252):**

  ```lm2
  hash\xxhash_modern\XXH_vec_loadu(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321)

  Источник: [xxhash.h:4318](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4318) · [xxhash.h:4321](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4321)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_15cbd2784a41bcd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_vec_loadu](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4321)

- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L2994)

  **Форма вызова [`XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L2994):**

  ```lm2
  hash\xxhash_modern\XXH_vec_mule(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355)

  Источник: [xxhash.h:4355](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4355)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_cc39d506f9a17030).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_vec_mule](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4355)

- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L3001)

  Адаптировано из https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

  **Форма вызова [`XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L3001):**

  ```lm2
  hash\xxhash_modern\XXH_vec_mulo(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349)

  Источник: [xxhash.h:4348](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4348) · [xxhash.h:4349](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4349)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_dd9e7909556c6d06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_vec_mulo](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4349)

- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3071)

  Полифилл для POWER9() из vec_revb().

  **Форма вызова [`XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3071):**

  ```lm2
  hash\xxhash_modern\XXH_vec_revb(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309)

  Источник: [xxhash.h:4306](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4306) · [xxhash.h:4309](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4309)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_707a0b2461c70f17).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_vec_revb](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4309)

- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2702)

  Получает версию xxHash.

  **Результат:** `XXH_VERSION_NUMBER` вызываемой библиотеки.

  **Форма вызова [`XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2702):**

  ```lm2
  hash\xxhash_modern\XXH_versionNumber()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [xxhash.h:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2907)

  Источник: [xxhash.h:555](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L555) · [xxhash.h:563](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_040781edb2982009).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_versionNumber](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L563)

- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1242)

  `vld1q_u64`, но быстрее и безопаснее для alignment.

  **Форма вызова [`XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1242):**

  ```lm2
  hash\xxhash_modern\XXH_vld1q_u64(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [xxhash.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4153)

  Источник: [xxhash.h:4134](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4134) · [xxhash.h:4148](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4148)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6dd2b3652beba0d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_vld1q_u64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4148)

- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2365)

  XXH_vmlal_low_u32 Предположим, что compiler преобразует это в vmlal_high_u32 на aarch64.

  **Форма вызова [`XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2365):**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [xxhash.h:4191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4191)

  Источник: [xxhash.h:4188](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4188) · [xxhash.h:4176](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4176)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0c78c5dff01fe1c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_vmlal_high_u32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4176)

- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2373)

  `vmlal_u32` на нижней и старшей половинах вектора.

  **Форма вызова [`XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2373):**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [xxhash.h:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4184)

  Источник: [xxhash.h:4159](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4159) · [xxhash.h:4169](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4169)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d326d9fed76989a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_vmlal_low_u32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4169)

- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2591)

  Кажется, по какой-то причине код на GCC получается немного лучше.

  **Форма вызова [`XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2591):**

  ```lm2
  hash\xxhash_modern\XXH_xorshift64(input_v64 input_shift)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618)

  Источник: [xxhash.h:4617](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4617) · [xxhash.h:4618](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4618)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_158afc6641faedb2).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_xorshift64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4618)

- [`hash\bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L154)

  Зашифруйте пароль с помощью алгоритма bcrypt

  **Форма вызова [`apr_bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L154):**

  ```lm2
  hash\apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_passwd.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-302)

  Источник: [apr_md5.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L142) · [apr_md5.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5046a88d088390b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5`](../../docs/core_catalog/bindings/hash.lm2#L333)

  MD5 за один шаг

  **Форма вызова [`apr_md5`](../../docs/core_catalog/bindings/hash.lm2#L333):**

  ```lm2
  hash\apr_util\md5(input_digest input_input input_inputLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md5.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-321)

  Источник: [apr_md5.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L122) · [apr_md5.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1ab1e4ac11333a53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L118)

  Зашифруйте пароль, используя алгоритм MD5.

  **Форма вызова [`apr_md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L118):**

  ```lm2
  hash\apr_util\md5_encode(input_password input_salt input_result input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md5.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-504)

  Источник: [apr_md5.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L132) · [apr_md5.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1675876de42f295f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L262)

  Настройка перевода MD5. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

  **Форма вызова [`apr_md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L262):**

  ```lm2
  hash\apr_util\md5_set_xlate(input_context input_xlate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md5.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-163)

  Источник: [apr_md5.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L93) · [apr_md5.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_234d00a809100534).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\password_validate`](../../docs/core_catalog/bindings/hash.lm2#L91)

  Проверка хешей, созданных алгоритмами, поддерживаемыми APR: md5, bcrypt и sha1. хеши, созданные с помощью crypt, поддерживаются только на платформах, поддерживающих crypt(3), поэтому не полагайтесь на эту function, если вы не уверены, что ваше приложение будет запускаться только на платформах, которые ее поддерживают. На платформах, которые не поддерживают crypt(3), это возвращается к сравнению string открытого текста.

  **Форма вызова [`apr_password_validate`](../../docs/core_catalog/bindings/hash.lm2#L91):**

  ```lm2
  hash\apr_util\password_validate(input_passwd input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_passwd.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-192)

  Источник: [apr_md5.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L157) · [apr_md5.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6a8a5d9888e0f0ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L133)

  Предоставьте средство SHA1 для шифрования/кодирования пароля в виде открытого текста таким образом, чтобы файл паролей был совместим с теми, которые обычно используются в установках Netscape Web и ldap.

  **Форма вызова [`apr_sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L133):**

  ```lm2
  hash\apr_util\sha1_base64(input_clear input_len input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_sha1.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-348)

  Источник: [apr_sha1.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L67) · [apr_sha1.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2aaf8354e842b63b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash`](../../docs/core_catalog/bindings/hash.lm2#L202)

  Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хэш сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash`](../../docs/core_catalog/bindings/hash.lm2#L202):**

  ```lm2
  hash\apr_util\siphash(input_src input_len input_key input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_siphash.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-98)

  Источник: [apr_siphash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L60) · [apr_siphash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f68c5b92d62ea62e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash24`](../../docs/core_catalog/bindings/hash.lm2#L171)

  Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash24`](../../docs/core_catalog/bindings/hash.lm2#L171):**

  ```lm2
  hash\apr_util\siphash24(input_src input_len input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_siphash.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-131)

  Источник: [apr_siphash.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L92) · [apr_siphash.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8188a964af2c756b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L377)

  Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L377):**

  ```lm2
  hash\apr_util\siphash24_auth(input_out input_src input_len input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_siphash.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-152)

  Источник: [apr_siphash.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L103) · [apr_siphash.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f7bcfdebf05b8cca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash48`](../../docs/core_catalog/bindings/hash.lm2#L181)

  Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash48`](../../docs/core_catalog/bindings/hash.lm2#L181):**

  ```lm2
  hash\apr_util\siphash48(input_src input_len input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_siphash.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-161)

  Источник: [apr_siphash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L118) · [apr_siphash.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5a5eeb223edae854).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L389)

  Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L389):**

  ```lm2
  hash\apr_util\siphash48_auth(input_out input_src input_len input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_siphash.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-188)

  Источник: [apr_siphash.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L129) · [apr_siphash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_806be4195b2a6f08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L412)

  Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный (APR_SIPHASH_KSIZE) secret key в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

  **Результат:** Хэш-значение в виде 64-битного integer без знака.

  **Форма вызова [`apr_siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L412):**

  ```lm2
  hash\apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_siphash.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-121)

  Источник: [apr_siphash.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L74) · [apr_siphash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e9ac09439bcd11b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\adler32`](../../docs/core_catalog/bindings/hash.lm2#L554)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_adler32`](../../docs/core_catalog/bindings/hash.lm2#L554):**

  ```lm2
  hash\gb\adler32(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7052)

  Источник: [gb.h:1750](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1750) · [gb.h:1756](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dc9af2074fe5918f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_adler32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)

- [`hash\crc32`](../../docs/core_catalog/bindings/hash.lm2#L560)

  **Форма вызова [`gb_crc32`](../../docs/core_catalog/bindings/hash.lm2#L560):**

  ```lm2
  hash\gb\crc32(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7220)

  Источник: [gb.h:1758](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_291ed1376352032b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_crc32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)

- [`hash\crc64`](../../docs/core_catalog/bindings/hash.lm2#L590)

  **Форма вызова [`gb_crc64`](../../docs/core_catalog/bindings/hash.lm2#L590):**

  ```lm2
  hash\gb\crc64(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7230)

  Источник: [gb.h:1759](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b4cb6090b5de4c12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_crc64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)

- [`hash\fnv32`](../../docs/core_catalog/bindings/hash.lm2#L566)

  **Форма вызова [`gb_fnv32`](../../docs/core_catalog/bindings/hash.lm2#L566):**

  ```lm2
  hash\gb\fnv32(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7240)

  Источник: [gb.h:1761](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cd6818a6f3f6d087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)

- [`hash\fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L572)

  **Форма вызова [`gb_fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L572):**

  ```lm2
  hash\gb\fnv32a(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7264)

  Источник: [gb.h:1763](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_93e8ba0de736fdd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv32a](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)

- [`hash\fnv64`](../../docs/core_catalog/bindings/hash.lm2#L596)

  **Форма вызова [`gb_fnv64`](../../docs/core_catalog/bindings/hash.lm2#L596):**

  ```lm2
  hash\gb\fnv64(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7252)

  Источник: [gb.h:1762](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe81db9404371a7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)

- [`hash\fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L602)

  **Форма вызова [`gb_fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L602):**

  ```lm2
  hash\gb\fnv64a(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7276)

  Источник: [gb.h:1764](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d219db477de9dadc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv64a](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)

- [`hash\murmur32`](../../docs/core_catalog/bindings/hash.lm2#L579)

  Начальное значение по умолчанию 0x9747b28c. Примечание (счет): я предпочитаю использовать murmur64 для большинства хэшей.

  **Форма вызова [`gb_murmur32`](../../docs/core_catalog/bindings/hash.lm2#L579):**

  ```lm2
  hash\gb\murmur32(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7288)

  Источник: [gb.h:1766](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1766) · [gb.h:1768](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ea445baed02fcc86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)

- [`hash\murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L622)

  **Форма вызова [`gb_murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L622):**

  ```lm2
  hash\gb\murmur32_seed(input_data input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7291)

  Источник: [gb.h:1771](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ffec062d3029a113).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur32_seed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)

- [`hash\murmur64`](../../docs/core_catalog/bindings/hash.lm2#L608)

  **Форма вызова [`gb_murmur64`](../../docs/core_catalog/bindings/hash.lm2#L608):**

  ```lm2
  hash\gb\murmur64(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7289)

  Источник: [gb.h:1769](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_64d25dae16efa046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)

- [`hash\murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L636)

  **Форма вызова [`gb_murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L636):**

  ```lm2
  hash\gb\murmur64_seed(input_data input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7338)

  Источник: [gb.h:1772](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_02a24b418363c8e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur64_seed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)

- [`hash\md4`](../../docs/core_catalog/bindings/hash.lm2#L305)

  Вычисление дайджеста MD4

  **Форма вызова [`apr_md4`](../../docs/core_catalog/bindings/hash.lm2#L305):**

  ```lm2
  hash\apr_util\md4(input_digest input_input input_inputLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_md4.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-280)

  Источник: [apr_md4.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L120) · [apr_md4.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L126)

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

- [`hash\XXH128`](../../docs/core_catalog/bindings/hash.lm2#L2021)

  Вычисляет битовый хеш 128 для `data` с помощью XXH3.

  **Результат:** Вычисленное значение 128-bit XXH3.

  **Форма вызова [`XXH128`](../../docs/core_catalog/bindings/hash.lm2#L2021):**

  ```lm2
  hash\xxhash_modern\XXH128(input_data input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7328)

  Источник: [xxhash.h:1815](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1815) · [xxhash.h:1831](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1831)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7da40c924800d3bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH128](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1831)

- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1992)

  Вычисляет 128-битовый вариант без начального значения XXH3 из `data.`.

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  Битовый вариант 128 XXH3 имеет большую надежность, но имеет некоторые накладные расходы для более коротких входных данных.

  Это эквивалентно `XXH3_128bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

  **Форма вызова [`XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1992):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits(input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7292)

  Источник: [xxhash.h:1380](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1380) · [xxhash.h:1398](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1398)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_43c05cb1f434a727).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1398)

- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2807)

  Возвращает вычисленное хеш-значение XXH3 128-bit из `XXH3_state_t`.

  **Результат:** Вычисленное хэш-значение XXH3 128-bit для этого состояния.

  **Форма вызова [`XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2807):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7377)

  Источник: [xxhash.h:1549](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1549) · [xxhash.h:1564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1564)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9cd0c73b7a01d08f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1564)

- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2081)

  Вычисляет 128-битный вариант XXH3 с помощью специального "secret".

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  Для генерации хеша можно предоставить любой блок byte в виде "secret".
  Это затрудняет подготовку преднамеренного столкновения внешнему субъекту.
  Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).
  Однако качество секрета влияет на дисперсию алгоритма хеширования.
  Поэтому секрет _must_ выглядит как набор случайных byte.
  Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.
  Всякий раз, когда у вас есть сомнения относительно "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже).
  Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte.
  Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.
  Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

  **Форма вызова [`XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2081):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7301)

  Источник: [xxhash.h:1419](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1419) · [xxhash.h:1446](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1446)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4795460fc2bc5511).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1446)

- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2149)

  Вычисляет 128-битовый вариант хэша XXH3 `data.`.

  **Результат:** `XXH_OK` об успехе.
  `XXH_ERROR` при сбое.

  **Форма вызова [`XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2149):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7319)

  Источник: [xxhash.h:1981](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1981) · [xxhash.h:1996](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1996)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_25f409cf9aed049c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1996)

- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2030)

  Вычисляет 128-битовый вариант хэша XXH3 `data.`.

  **Результат:** Вычисленный битовый вариант 128 значения XXH3.

  **Форма вызова [`XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2030):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7310)

  Источник: [xxhash.h:1399](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1399) · [xxhash.h:1418](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1418)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c6ef21c21ae38a99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1418)

- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L2005)

  Вычисляет 64-битный вариант без начального значения XXH3 хэша `input.`.

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L2005):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits(input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6469)

  Источник: [xxhash.h:1127](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1127) · [xxhash.h:1149](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ef396c0b182c0973).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1149)

- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2818)

  Возвращает вычисленное хеш-значение XXH3 64-bit из `XXH3_state_t`.

  **Результат:** Вычисленное хеш-значение XXH3 64-bit для этого состояния.

  **Форма вызова [`XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2818):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6877)

  Источник: [xxhash.h:1342](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1342) · [xxhash.h:1358](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1358)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_51e31110af40536b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1358)

- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2098)

  Вычисляет 64-битовый вариант XXH3 с помощью специального "secret".

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2098):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6476)

  Источник: [xxhash.h:1186](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1186) · [xxhash.h:1218](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1218)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_31b006cbd328e87a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1218)

- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2130)

  Вычисляет 64/128-битовый вариант хэша XXH3 `data.`.

  **Форма вызова [`XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2130):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6489)

  Источник: [xxhash.h:1942](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1942) · [xxhash.h:1977](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1977)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_310372fd73f87f1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1977)

- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2045)

  Вычисляет 64-битовый вариант хеша XXH3 `input.`.

  **Результат:** Вычисленное 64-битное хеш-значение XXH3.

  **Форма вызова [`XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2045):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6483)

  Источник: [xxhash.h:1151](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1151) · [xxhash.h:1175](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1175)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_01157d8d3937b2a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1175)

- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2197)

  **Форма вызова [`XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2197):**

  ```lm2
  hash\xxhash_modern\XXH3_combine16(input_dst input_h128)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451)

  Источник: [xxhash.h:7451](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7451)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_27070425e19cfa8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_combine16](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7451)

- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1781)

  **Форма вызова [`XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1781):**

  ```lm2
  hash\xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840)

  Источник: [xxhash.h:6840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6840)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3a591be4f0b84629).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_digest_long](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6840)

- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2186)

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2186):**

  ```lm2
  hash\xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7459)

  Источник: [xxhash.h:1837](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1837) · [xxhash.h:1895](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1895)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_8cc758caf46133f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_generateSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1895)

- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2162)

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2162):**

  ```lm2
  hash\xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7504)

  Источник: [xxhash.h:1897](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1897) · [xxhash.h:1935](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1935)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5022c866a9fdd82d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_generateSecret_fromSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1935)

- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2510)

  Скалярный раунд для `XXH3_accumulate_512_scalar`().

  **Форма вызова [`XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2510):**

  ```lm2
  hash\xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6050)

  Источник: [xxhash.h:6042](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6042) · [xxhash.h:5359](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5359)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6448734258aaab42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scalarRound](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5359)

- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2494)

  **Форма вызова [`XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2494):**

  ```lm2
  hash\xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6099)

  Источник: [xxhash.h:5363](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5363)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_98ac6c434c155476).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scalarScrambleRound](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5363)

- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2554)

  **Форма вызова [`XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2554):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969)

  Источник: [xxhash.h:5969](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5969)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_77b97ff98d564099).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_initCustomSecret_rvv](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5969)

- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2560)

  **Форма вызова [`XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2560):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131)

  Источник: [xxhash.h:6131](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_44822593dd8f2a21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_initCustomSecret_scalar](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6131)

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

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1331)

  Немного медленнее, чем XXH3_mix16B, но лучше обрабатывает умножение на ноль.

  **Форма вызова [`XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1331):**

  ```lm2
  hash\xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064)

  Источник: [xxhash.h:7060](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7060) · [xxhash.h:7064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7064)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_53d980204113a47b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH128_mix32B](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7064)

- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1611)

  **Форма вызова [`XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1611):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268)

  Источник: [xxhash.h:7268](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_20769341237e24ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_128bits_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7268)

- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1430)

  **Форма вызова [`XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1430):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444)

  Источник: [xxhash.h:6444](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6444)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e9ee42fa35beceed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_64bits_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6444)

- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2399)

  **Форма вызова [`XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2399):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142)

  Источник: [xxhash.h:5142](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5142)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_009908897a03fa16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_avx2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5142)

- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2412)

  **Форма вызова [`XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2412):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039)

  Источник: [xxhash.h:5039](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5039)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ff23e62f65cba257).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_avx512](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5039)

- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2437)

  **Форма вызова [`XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2437):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822)

  Источник: [xxhash.h:5822](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5822)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_84074c1a3f10fcbd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_lasx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5822)

- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2444)

  **Форма вызова [`XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2444):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758)

  Источник: [xxhash.h:5758](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5758)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b3990102f9dfc80d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_lsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5758)

- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2452)

  Цикл массовой обработки для NEON и WASM SIMD128..

  **Форма вызова [`XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2452):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391)

  Источник: [xxhash.h:5366](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5366) · [xxhash.h:5391](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5391)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b90b02e689959003).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_neon](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5391)

- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2459)

  **Форма вызова [`XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2459):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894)

  Источник: [xxhash.h:5894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5894)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_16f86657219c14ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_rvv](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5894)

- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2467)

  Обрабатывает блок byte данных 64, используя скалярный путь.

  **Форма вызова [`XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2467):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073)

  Источник: [xxhash.h:6068](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6068) · [xxhash.h:6073](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6073)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_69c5d7cbfa131357).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_scalar](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6073)

- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2425)

  **Форма вызова [`XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2425):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248)

  Источник: [xxhash.h:5248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5248)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ee446b46233021e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_sse2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5248)

- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2474)

  **Форма вызова [`XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2474):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648)

  Источник: [xxhash.h:5648](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5648)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_486603fd17bff0c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_sve](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5648)

- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2481)

  **Форма вызова [`XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2481):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578)

  Источник: [xxhash.h:5578](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5578)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3316b566f7ea1fc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_512_vsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5578)

- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2606)

  **Форма вызова [`XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2606):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688)

  Источник: [xxhash.h:5688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5688)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fdb288837f209c2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_accumulate_sve](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5688)

- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2655)

  Обрабатывает большой ввод для XXH3_update() и XXH3_digest_long().

  **Результат:** pointer за концом `input` после обработки

  **Форма вызова [`XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2655):**

  ```lm2
  hash\xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697)

  Источник: [xxhash.h:6679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6679) · [xxhash.h:6697](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6697)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e7984b148d43d0c5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_consumeStripes](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6697)

- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1410)

  Для производительности важно, чтобы XXH3_hashLong() не был встроенным.

  **Форма вызова [`XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1410):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208)

  Источник: [xxhash.h:7204](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7204) · [xxhash.h:7208](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7208)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_02d8281e49532d2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_128b_default](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7208)

- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1530)

  **Форма вызова [`XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1530):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189)

  Источник: [xxhash.h:7189](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7189)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fcd11e7c70ed856a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_128b_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7189)

- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1392)

  Для производительности важно передать compiler `secretLen` (когда он статический), чтобы он мог правильно оптимизировать векторизованный цикл.

  **Форма вызова [`XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1392):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225)

  Источник: [xxhash.h:7217](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7217) · [xxhash.h:7225](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7225)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7f263453e6c959d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_128b_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7225)

- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1630)

  Для производительности важно, чтобы XXH3_hashLong не был встроенным.

  **Форма вызова [`XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1630):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256)

  Источник: [xxhash.h:7252](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7252) · [xxhash.h:7256](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7256)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_3fb5303517e81f0f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_128b_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7256)

- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1372)

  **Форма вызова [`XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1372):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235)

  Источник: [xxhash.h:7235](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7235)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4ea75fb72662fd0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_128b_withSeed_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7235)

- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1472)

  С точки зрения производительности предпочтительно, чтобы XXH3_hashLong не был встроенным, поскольку это приводит к уменьшению размера function для небольших данных и упрощению кэширования инструкций. Обратите внимание, что внутри этой function no_inline мы встраиваем внутренний цикл и предоставляем статически определенный секретный размер, позволяющий оптимизировать векторный цикл.

  **Форма вызова [`XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1472):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389)

  Источник: [xxhash.h:6382](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6382) · [xxhash.h:6389](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6389)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0846ae7fdf1b4dcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_64b_default](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6389)

- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1510)

  **Форма вызова [`XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1510):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352)

  Источник: [xxhash.h:6352](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6352)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_19518f19c39acde7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_64b_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6352)

- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1452)

  Для производительности важно передавать размер секрета (когда он статический), чтобы compiler мог правильно оптимизировать векторизованный цикл. Это существенно влияет на производительность ключей "medium" (<1 KB)  при использовании набора инструкций AVX. Когда размер секрета неизвестен или на GCC 12 , где сочетание NO_INLINE и FORCE_INLINE нарушается - да, это XXH_NO_INLINE.

  **Форма вызова [`XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1452):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375)

  Источник: [xxhash.h:6367](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6367) · [xxhash.h:6375](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6375)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_76e4fd68840a20c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_64b_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6375)

- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1490)

  Для производительности важно, чтобы XXH3_hashLong не был встроенным.

  **Форма вызова [`XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1490):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431)

  Источник: [xxhash.h:6427](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6427) · [xxhash.h:6431](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6431)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4dde472568b38433).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_64b_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6431)

- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1591)

  Создайте собственный ключ на основе изменения XXH3_kSecret по умолчанию с начальным значением, а затем используйте этот ключ для хеширования в длинном режиме.

  **Форма вызова [`XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1591):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408)

  Источник: [xxhash.h:6396](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6396) · [xxhash.h:6408](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6408)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7f1d4dd4cfe24ed5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_64b_withSeed_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6408)

- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2627)

  **Форма вызова [`XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2627):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272)

  Источник: [xxhash.h:6272](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6272)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_524586ba69016a24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_hashLong_internal_loop](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6272)

- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2225)

  Допущение: размер `secret` >= XXH3_SECRET_SIZE_MIN.

  **Форма вызова [`XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2225):**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045)

  Источник: [xxhash.h:7041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7041) · [xxhash.h:7045](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7045)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_7dd0123d5a75a41e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_0to16_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7045)

- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2267)

  **Форма вызова [`XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2267):**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741)

  Источник: [xxhash.h:4741](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4741)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1bb641face33291c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_0to16_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4741)

- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1678)

  **Форма вызова [`XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1678):**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120)

  Источник: [xxhash.h:7120](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7120)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ee8fec7c4c35458e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_129to240_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7120)

- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1704)

  **Форма вызова [`XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1704):**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876)

  Источник: [xxhash.h:4876](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4876)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_83f58f6ceabf9915).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_129to240_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4876)

- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1687)

  **Форма вызова [`XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1687):**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076)

  Источник: [xxhash.h:7076](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7076)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_14073a38494508fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_17to128_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7076)

- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1714)

  Для ключей среднего диапазона XXH3 использует вариант Mum-hash.

  **Форма вызова [`XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1714):**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840)

  Источник: [xxhash.h:4838](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4838) · [xxhash.h:4840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4840)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_678646b6106d5e10).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_17to128_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4840)

- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2236)

  ======================================= XXH3 128 bits (также известный как вариант XXH128) ========================================== XXH3 с bit 128 имеет лучшее смешивание и прочность, чем вариант с bit 64, даже не считая значительно большего размер вывода.

  **Форма вызова [`XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2236):**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914)

  Источник: [xxhash.h:6894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6894) · [xxhash.h:6914](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6914)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_88193e53ee1f0912).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_1to3_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6914)

- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2276)

  При очень коротких длинах входных данных недостаточно, чтобы полностью скрыть секреты или использовать весь секрет.

  **Форма вызова [`XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2276):**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686)

  Источник: [xxhash.h:4669](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4669) · [xxhash.h:4686](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4686)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_cde1f4dee991ba72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_1to3_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4686)

- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2244)

  **Форма вызова [`XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2244):**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943)

  Источник: [xxhash.h:6943](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6943)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_437281d0da59dca0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_4to8_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6943)

- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2284)

  **Форма вызова [`XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2284):**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708)

  Источник: [xxhash.h:4708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4708)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_561892d5a185d67b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_4to8_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4708)

- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2252)

  **Форма вызова [`XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2252):**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970)

  Источник: [xxhash.h:6970](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6970)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_70ecacebdba8189f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_9to16_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6970)

- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2292)

  **Форма вызова [`XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2292):**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724)

  Источник: [xxhash.h:4724](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4724)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5c48a76a328d1805).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_len_9to16_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4724)

- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1660)

  DISCLAIMER: путь кода среднего размера, построенный на XXH3_mix16B() (длины от 17 до 240), имеет известные проблемы с коллизиями. XXH3 — это некриптографический хеш: устойчивость к коллизиям не является одной из его гарантий, а начальное число (или пользовательский секрет) только делает преднамеренные коллизии *усложняющими*, но не является границей безопасности. Тем не менее, эти недостатки документированы здесь, чтобы пользователи, полагающиеся на начальное значение низкой вероятности столкновения для каждой пары, знали, чего ожидать.

  **Форма вызова [`XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1660):**

  ```lm2
  hash\xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806)

  Источник: [xxhash.h:4751](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4751) · [xxhash.h:4806](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4806)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0c5cf4aec90544bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_mix16B](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4806)

- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1642)

  **Форма вызова [`XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1642):**

  ```lm2
  hash\xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305)

  Источник: [xxhash.h:6305](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6305)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_c77c83efa63e8677).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_mix2Accs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6305)

- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_de4f1a92b1b8b1e1)

  **Форма вызова `XXH3_scrambleAcc_avx2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177)

  Источник: [xxhash.h:5177](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5177)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_de4f1a92b1b8b1e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_avx2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5177)

- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b727f5634931d72b)

  XXH3_scrambleAcc: шифрует аккумуляторы для улучшения смешивания.

  **Форма вызова `XXH3_scrambleAcc_avx512`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5089)

  Источник: [xxhash.h:5067](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5067) · [xxhash.h:5089](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5089)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b727f5634931d72b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_avx512](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5089)

- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e30849b89f0144a5)

  **Форма вызова `XXH3_scrambleAcc_lasx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856)

  Источник: [xxhash.h:5856](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5856)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e30849b89f0144a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_lasx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5856)

- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1680c2be9980631b)

  **Форма вызова `XXH3_scrambleAcc_lsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792)

  Источник: [xxhash.h:5792](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5792)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1680c2be9980631b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_lsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5792)

- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b880b90303149929)

  **Форма вызова `XXH3_scrambleAcc_neon`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519)

  Источник: [xxhash.h:5519](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5519)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b880b90303149929).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_neon](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5519)

- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_97f4f147cc069c63)

  **Форма вызова `XXH3_scrambleAcc_rvv`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939)

  Источник: [xxhash.h:5939](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5939)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_97f4f147cc069c63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_rvv](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5939)

- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2385)

  Перемешивает аккумуляторы после прочтения большого фрагмента.

  **Форма вызова [`XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2385):**

  ```lm2
  hash\xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122)

  Источник: [xxhash.h:6117](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6117) · [xxhash.h:6122](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6122)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_31f0167e709bb7ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_scalar](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6122)

- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d523b2b61a48315e)

  **Форма вызова `XXH3_scrambleAcc_sse2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284)

  Источник: [xxhash.h:5284](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5284)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d523b2b61a48315e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_sse2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5284)

- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6cebb4ceafdbe727)

  **Форма вызова `XXH3_scrambleAcc_vsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [xxhash.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614)

  Источник: [xxhash.h:5614](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5614)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6cebb4ceafdbe727).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_scrambleAcc_vsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5614)

- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L3040)

  Вычисляет длинное умножение 32 на 64-bit.

  **Результат:** 64-битовое произведение младших bit 32 `x` и `y.`

  **Форма вызова [`XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L3040):**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450)

  Источник: [xxhash.h:4433](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4433) · [xxhash.h:4450](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4450)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fc3a42549028395c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_mult32to64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4450)

- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L3027)

  В XXH3_scalarRound(), GCC  и Clang есть аналогичная проблема с кодогенерацией, когда они выдают лишнюю mask и полное умножение-сложение 64-bit (MADD X-форма).

  **Форма вызова [`XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L3027):**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [xxhash.h:6036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6036)

  Источник: [xxhash.h:6012](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6012) · [xxhash.h:6027](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6027)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_afa73e02fa14ab14).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_mult32to64_add64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6027)

- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1211)

  **Форма вызова [`XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1211):**

  ```lm2
  hash\xxhash_modern\XXH_readBE32(input_memPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [xxhash.h:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2886)

  Источник: [xxhash.h:2871](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2871)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_07fa92b2f3cf2af4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_readBE32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2871)

- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1226)

  **Форма вызова [`XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1226):**

  ```lm2
  hash\xxhash_modern\XXH_readBE64(input_memPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [xxhash.h:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3455)

  Источник: [xxhash.h:3436](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3436)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2f5aee7c7a1cd1de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_readBE64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3436)

- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1217)

  XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

  **Форма вызова [`XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1217):**

  ```lm2
  hash\xxhash_modern\XXH_readLE32(input_memPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [xxhash.h:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2881)

  Источник: [xxhash.h:2855](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2855) · [xxhash.h:2862](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2862)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5e1ac1ea1e2590ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_readLE32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2862)

- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1542)

  **Форма вызова [`XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1542):**

  ```lm2
  hash\xxhash_modern\XXH_readLE32_align(input_ptr input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893)

  Источник: [xxhash.h:2893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2893)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_804afe076de25b07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_readLE32_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2893)

- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1232)

  XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

  **Форма вызова [`XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1232):**

  ```lm2
  hash\xxhash_modern\XXH_readLE64(input_memPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [xxhash.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [xxhash.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3450)

  Источник: [xxhash.h:3420](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3420) · [xxhash.h:3423](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3423)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_fe72815877933aa8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_readLE64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3423)

- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1553)

  **Форма вызова [`XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1553):**

  ```lm2
  hash\xxhash_modern\XXH_readLE64_align(input_ptr input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462)

  Источник: [xxhash.h:3462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3462)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2f93d7b29162ead5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_readLE64_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3462)

- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2208)

  **Форма вызова [`XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2208):**

  ```lm2
  hash\xxhash_modern\XXH_writeLE64(input_dst input_v64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987)

  Источник: [xxhash.h:4987](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4987)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ae623d17919ef79c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH_writeLE64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4987)

- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2522)

  **Форма вызова [`XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2522):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205)

  Источник: [xxhash.h:5205](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5205)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_2c812dbc84f99651).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_initCustomSecret_avx2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5205)

- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2533)

  **Форма вызова [`XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2533):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112)

  Источник: [xxhash.h:5112](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5112)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1033cd4bc5d1d922).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_initCustomSecret_avx512](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5112)

- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2544)

  **Форма вызова [`XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2544):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312)

  Источник: [xxhash.h:5312](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5312)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_ff8234e5a59128ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH3_initCustomSecret_sse2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5312)

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 32-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 32-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1569)

  Вычисляет битовый хэш 32 для `input` с помощью xxHash32.

  **Результат:** Вычисленное значение 32-bit xxHash32.

  **Форма вызова [`XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1569):**

  ```lm2
  hash\xxhash_modern\XXH32(input_input input_length input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3207)

  Источник: [xxhash.h:628](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L628) · [xxhash.h:644](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_327485432ae5d732).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L644)

- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2578)

  Потребляет блок данных для XXH32().

  **Результат:** конечный pointer ввода.

  **Форма вызова [`XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2578):**

  ```lm2
  hash\xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037)

  Источник: [xxhash.h:3030](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3030) · [xxhash.h:3037](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3037)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_5218d1d4ff9231ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_consumeLong](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3037)

- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2880)

  Возвращает рассчитанное значение хеш-функции из `XXH32_state_t`.

  **Результат:** Вычисленное значение 32-bit xxHash32 из этого состояния.

  **Форма вызова [`XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2880):**

  ```lm2
  hash\xxhash_modern\XXH32_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3305)

  Источник: [xxhash.h:731](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L731) · [xxhash.h:747](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b75898e006e14d91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L747)

- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2308)

  **Форма вызова [`XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2308):**

  ```lm2
  hash\xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181)

  Источник: [xxhash.h:3181](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3181)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_4857118e968f6b43).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_endian_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3181)

- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2891)

  Объединяет дорожки аккумулятора для XXH32().

  **Форма вызова [`XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2891):**

  ```lm2
  hash\xxhash_modern\XXH32_mergeAccs(input_acc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064)

  Источник: [xxhash.h:3059](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3059) · [xxhash.h:3064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3064)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_e6443bdf92ae6edc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_mergeAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3064)

<a id="example-capi_327485432ae5d732"></a>
#### Шаблон вызова: `hash\XXH32`

Хеширование трёх ASCII-байтов abc через XXH32 с seed 0.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_void_ptr: input
        size_t: length
        hash\xxhash_modern\XXH32_hash_t: seed
        return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
        run:
            return: hash\XXH32(input length seed)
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

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L72)

Статус исполнения проверок: `NOT_RUN`.

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 64-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 64-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH64`](../../docs/core_catalog/bindings/hash.lm2#L2054)

  Вычисляет битовый хэш 64 для `input` с помощью xxHash64.

  **Результат:** Вычисленное значение 64-bit xxHash64.

  **Форма вызова [`XXH64`](../../docs/core_catalog/bindings/hash.lm2#L2054):**

  ```lm2
  hash\xxhash_modern\XXH64(input_input input_length input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3705)

  Источник: [xxhash.h:893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L893) · [xxhash.h:909](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_9414e22b0fb42608).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L909)

- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2673)

  Потребляет блок данных для XXH64().

  **Результат:** конечный pointer ввода.

  **Форма вызова [`XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2673):**

  ```lm2
  hash\xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564)

  Источник: [xxhash.h:3557](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3557) · [xxhash.h:3564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3564)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_6eb37a2d22285302).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_consumeLong](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3564)

- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2842)

  Возвращает вычисленное значение хеш-функции из `XXH64_state_t`.

  **Результат:** Вычисленное значение 64-bit xxHash64 из этого состояния.

  **Форма вызова [`XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2842):**

  ```lm2
  hash\xxhash_modern\XXH64_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3800)

  Источник: [xxhash.h:997](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L997) · [xxhash.h:1013](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_0dc543cb77af2d6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1013)

- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2326)

  Реализация `XXH64`().

  **Результат:** Рассчитанный хэш.

  **Форма вызова [`XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2326):**

  ```lm2
  hash\xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682)

  Источник: [xxhash.h:3673](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3673) · [xxhash.h:3682](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3682)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_d215c06bd00a4190).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_endian_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3682)

- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2902)

  Объединяет дорожки аккумулятора для XXH64().

  **Форма вызова [`XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2902):**

  ```lm2
  hash\xxhash_modern\XXH64_mergeAccs(input_acc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600)

  Источник: [xxhash.h:3595](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3595) · [xxhash.h:3600](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3600)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b2d79ba51ae27877).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_mergeAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3600)

<a id="purpose-representation"></a>
## Представление и сравнение

Готовый хеш преобразуется в устойчивую байтовую запись или сравнивается с другим результатом того же формата.

| Аргументы | Назначение и применение |
| --- | --- |
| `hash`, `dst`, `src` | Числовой хеш и каноническое big-endian представление размером 4/8/16 байт для XXH32/64/128. `canonicalFromHash` записывает `dst`, `hashFromCanonical` читает `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Два 128-битных хеша: `cmp` получает адреса и возвращает порядок, `isEqual` получает значения и проверяет равенство. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1793)

  Преобразует `XXH128_hash_t` в `XXH128_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1793):**

  ```lm2
  hash\xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7422)

  Источник: [xxhash.h:1601](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1601) · [xxhash.h:1611](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1611)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_a977de4c77947022).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH128_canonicalFromHash](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1611)

- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2856)

  Сравнивает два `XXH128_hash_t`

  **Результат:** >0, если `h128_1`  > `h128_2`
  =0 if `h128_1` == `h128_2`
  <0 if `h128_1`  < `h128_2`

  **Форма вызова [`XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2856):**

  ```lm2
  hash\xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7408)

  Источник: [xxhash.h:1582](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1582) · [xxhash.h:1594](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1594)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_82050e4386a73973).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH128_cmp](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1594)

- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2795)

  Преобразует `XXH128_canonical_t` в собственный `XXH128_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2795):**

  ```lm2
  hash\xxhash_modern\XXH128_hashFromCanonical(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7435)

  Источник: [xxhash.h:1613](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1613) · [xxhash.h:1624](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1624)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f83924b708b24616).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH128_hashFromCanonical](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1624)

- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L771)

  Проверьте равенство двух значений XXH128_hash_t.

  **Результат:** `1`, если `h1` и `h2` равны.
  `0`, если это не так.

  **Форма вызова [`XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L771):**

  ```lm2
  hash\xxhash_modern\XXH128_isEqual(input_h1 input_h2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7397)

  Источник: [xxhash.h:1571](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1571) · [xxhash.h:1580](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1580)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_b00a50d9054b3b6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH128_isEqual](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1580)

- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1726)

  Преобразует `XXH32_hash_t` в `XXH32_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1726):**

  ```lm2
  hash\xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3324)

  Источник: [xxhash.h:759](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L759) · [xxhash.h:770](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_f930caf481ee0e13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_canonicalFromHash](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L770)

- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2868)

  Преобразует `XXH32_canonical_t` в собственный `XXH32_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2868):**

  ```lm2
  hash\xxhash_modern\XXH32_hashFromCanonical(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3331)

  Источник: [xxhash.h:772](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L772) · [xxhash.h:784](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_1a816a8a97e669ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH32_hashFromCanonical](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L784)

- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1934)

  Преобразует `XXH64_hash_t` в `XXH64_canonical_t` с прямым порядком байтов.

  **Форма вызова [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1934):**

  ```lm2
  hash\xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3819)

  Источник: [xxhash.h:1022](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1022) · [xxhash.h:1033](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1033)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_500862020779b3c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_canonicalFromHash](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1033)

- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2830)

  Преобразует `XXH64_canonical_t` в собственный `XXH64_hash_t`.

  **Результат:** Преобразованный хеш.

  **Форма вызова [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2830):**

  ```lm2
  hash\xxhash_modern\XXH64_hashFromCanonical(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [xxhash.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3827)

  Источник: [xxhash.h:1035](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1035) · [xxhash.h:1047](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#method-capi_bb994af40cae9290).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Репозиторий: xxhash_modern: XXH64_hashFromCanonical](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1047)

[Все группы операторов](../operators.ru.md)
