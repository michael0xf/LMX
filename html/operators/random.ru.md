# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `random`.

Для воспроизводимой последовательности подготовьте состояние генератора и начальное значение. Каждый шаг изменяет состояние; операции jump переводят его вперёд на заданный большой интервал. Криптографические байты и последовательности Sobol имеют отдельные интерфейсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L475) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L612) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Sobol | [Справка](../../docs/core_catalog/bindings/base_sobol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L3227) | Последовательности Соболя и целочисленные операции в пространстве имён коллекции. |
| xoshiro / xoroshiro | [Справка](../../docs/core_catalog/bindings/base_xoshiro.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L3454) | Псевдослучайный генератор с состоянием вызывающего, детерминированным шагом и переходами jump. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L280) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L315) | Память, строки, контейнеры, файлы и системные службы. |
| PCG | [Справка](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L782) | Воспроизводимые генераторы с явным состоянием и преобразованиями выходных значений. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L13) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L207) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L3102) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Вызов `lmx_sobol_i4_bit_hi1` через именованную сигнатуру](../../docs/core_catalog/signatures/examples/usage.lm2#L4)

### Именованная сигнатура скалярного вызова

`highest` — указатель на метод адаптера с именованной сигнатурой `lmx_sobol_i4_bit_hi1`. Для `n = 7` старший установленный бит имеет позицию `3`, считая с единицы.

```lm2
HighestBitExample:
    return: int
    run:
        @C99Signatures_base_sobol\Facades\lmx_sobol_i4_bit_hi1: highest random\lmx_sobol_i4_bit_hi1
        return: highest(n := 7)
```

## Содержание

- [Начальное состояние и seed](#purpose-seed)
- [Генерация значений](#purpose-generation)
- [Ограниченный диапазон и распределения](#purpose-bounded)
- [Переходы и независимые потоки](#purpose-jump)
- [Последовательности низкой дисперсии](#purpose-low-discrepancy)
- [Энтропия и защищённые случайные байты](#purpose-entropy)
- [Преобразования состояния](#purpose-state)

<a id="purpose-seed"></a>
## Начальное состояние и seed

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `r` | Изменяемое состояние генератора, которое инициализируется перед получением последовательности. |
| `initstate`, `seed` | Начальные данные состояния; одинаковые seed и параметры потока воспроизводят последовательность. |
| `initseq`, `seq` | Идентификатор потока PCG для форм с выбором потока. |

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L3152)

  Заполняет генератор псевдослучайных чисел.

  **Форма вызова [`SDL_srand`](../../docs/core_catalog/bindings/random.lm2#L3152):**

  ```lm2
  random\sdl\srand(input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_random.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-28)

  Источник: [SDL_stdinc.h:4284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4284) · [SDL_stdinc.h:4302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67a88708949a8190).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_srand](https://wiki.libsdl.org/SDL3/SDL_srand) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L437)

  Генерируется из многочисленных источников для создания приличного псевдослучайного начального числа.

  **Форма вызова [`gb_random_init`](../../docs/core_catalog/bindings/random.lm2#L437):**

  ```lm2
  random\gb\random_init(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8851)

  Источник: [gb.h:2135](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2135) · [gb.h:2136](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f6763c5bd52734f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)

- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L306)

  **Форма вызова [`lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L306):**

  ```lm2
  random\ea_libc\lmx_ea_srand(input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rand.c:90 (srand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-90)

  Источник: [lmx_ea_libc.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_477788641df03cf1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3485)

  Семена перед первым использованием; SplitMix64 расширяет любое начальное значение 64 до допустимого состояния.

  **Форма вызова [`lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3485):**

  ```lm2
  random\xoshiro\lmx_rng_seed(input_rng input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scientific_rng.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-228)

  Источник: [lmx_rng.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L9) · [lmx_rng.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L10)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_57e95fda36331ea3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2672)

  **Форма вызова [`pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2672):**

  ```lm2
  random\pcg_c\pcg32_srandom(input_seed input_seq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pcg-global-32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-45)

  Источник: [pcg_variants.h:2496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5971cc980d84298c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg32_srandom](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)

- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1788)

  **Форма вызова [`pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1788):**

  ```lm2
  random\pcg_c\pcg64_srandom(input_seed input_seq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pcg_variants.h:2502](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f92079e77ad6691a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg64_srandom](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)

- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L854)

  **Форма вызова [`pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L854):**

  ```lm2
  random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812)

  Источник: [pcg_variants.h:812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_485f42077a7dbeab).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)

- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L994)

  **Форма вызова [`pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L994):**

  ```lm2
  random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710)

  Источник: [pcg_variants.h:710](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fb07d877f4d21bae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)

- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1176)

  **Форма вызова [`pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1176):**

  ```lm2
  random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743)

  Источник: [pcg_variants.h:743](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ddf27cf90bccb526).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)

- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1328)

  **Форма вызова [`pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1328):**

  ```lm2
  random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776)

  Источник: [pcg_variants.h:776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a5e7d24f6efa6373).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)

- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1384)

  **Форма вызова [`pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1384):**

  ```lm2
  random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678)

  Источник: [pcg_variants.h:678](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a56651c32f65409a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)

- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L860)

  **Форма вызова [`pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L860):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801)

  Источник: [pcg_variants.h:801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ee8ebedc76a2be7b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)

- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1000)

  **Форма вызова [`pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1000):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701)

  Источник: [pcg_variants.h:701](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_75e3764763cf19fa).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)

- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1182)

  **Форма вызова [`pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1182):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734)

  Источник: [pcg_variants.h:734](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6399f7e6ea7875bd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)

- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1334)

  **Форма вызова [`pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1334):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767)

  Источник: [pcg_variants.h:767](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e769c4bdb43fd285).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)

- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1392)

  function для заполнения состояния RNG, по одной версии для каждого размера и каждого стиля. В отличие от пошаговых function, эти function могут и должны вызывать обычные пользователи.

  **Форма вызова [`pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1392):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670)

  Источник: [pcg_variants.h:665](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L665) · [pcg_variants.h:670](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_93920cefc66320a8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)

- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1439)

  **Форма вызова [`pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1439):**

  ```lm2
  random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830)

  Источник: [pcg_variants.h:830](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4345d1718715cb60).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)

- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1504)

  **Форма вызова [`pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1504):**

  ```lm2
  random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724)

  Источник: [pcg_variants.h:724](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9666adc5c84cba8f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)

- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1587)

  **Форма вызова [`pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1587):**

  ```lm2
  random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757)

  Источник: [pcg_variants.h:757](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f18e28abf138b9db).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)

- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1658)

  **Форма вызова [`pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1658):**

  ```lm2
  random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790)

  Источник: [pcg_variants.h:790](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_46c6b8f65765acb1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)

- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1693)

  **Форма вызова [`pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1693):**

  ```lm2
  random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691)

  Источник: [pcg_variants.h:691](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d93c106b0cf1558c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)

- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L866)

  **Форма вызова [`pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L866):**

  ```lm2
  random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819)

  Источник: [pcg_variants.h:819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f19bad2b739a529).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)

- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1006)

  **Форма вызова [`pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1006):**

  ```lm2
  random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715)

  Источник: [pcg_variants.h:715](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_73398861602c3366).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)

- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1188)

  **Форма вызова [`pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1188):**

  ```lm2
  random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748)

  Источник: [pcg_variants.h:748](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2f9e73c4eb0ba821).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)

- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1340)

  **Форма вызова [`pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1340):**

  ```lm2
  random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781)

  Источник: [pcg_variants.h:781](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2701047ef2719977).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)

- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1398)

  **Форма вызова [`pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1398):**

  ```lm2
  random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683)

  Источник: [pcg_variants.h:683](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_64d9de1ae5a3d874).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)

<a id="purpose-generation"></a>
## Генерация значений


<a id="family-random-common"></a>
### Генерация чисел и идентификаторов

| Аргументы | Назначение и использование |
| --- | --- |
| `state`, `r`, `rng` | Изменяемое состояние генератора; каждый вызов продолжает его последовательность. |
| `n` | В `SDL_rand`/`SDL_rand_r` верхняя исключённая граница: результат от 0 до n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID для генерации/разбора, выходной текстовый буфер или исходная строка UUID. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L3122)

  Сгенерируйте псевдослучайное число меньше n для положительного n

  **Результат:** случайное значение в диапазоне [0 .. n-1].

  **Форма вызова [`SDL_rand`](../../docs/core_catalog/bindings/random.lm2#L3122):**

  ```lm2
  random\sdl\rand(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_random.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-37)

  Источник: [SDL_stdinc.h:4304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4304) · [SDL_stdinc.h:4336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76264f2094f6e424).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand](https://wiki.libsdl.org/SDL3/SDL_rand) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3177)

  Сгенерируйте псевдослучайные bit 32.

  **Результат:** случайное значение в диапазоне [0-SDL_MAX_UINT32].

  **Форма вызова [`SDL_rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3177):**

  ```lm2
  random\sdl\rand_bits()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_random.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-55)

  Источник: [SDL_stdinc.h:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4361) · [SDL_stdinc.h:4382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d0eed45122ffbd8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand_bits](https://wiki.libsdl.org/SDL3/SDL_rand_bits) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3199)

  Сгенерируйте псевдослучайные bit 32.

  **Результат:** случайное значение в диапазоне [0-SDL_MAX_UINT32].

  **Форма вызова [`SDL_rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3199):**

  ```lm2
  random\sdl\rand_bits_r(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_random.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-64)

  Источник: [SDL_stdinc.h:4446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4446) · [SDL_stdinc.h:4469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8fb16c0c8b340b66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand_bits_r](https://wiki.libsdl.org/SDL3/SDL_rand_bits_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L3166)

  Сгенерируйте псевдослучайное число меньше n для положительного n

  **Результат:** случайное значение в диапазоне [0 .. n-1].

  **Форма вызова [`SDL_rand_r`](../../docs/core_catalog/bindings/random.lm2#L3166):**

  ```lm2
  random\sdl\rand_r(input_state input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_random.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-91)

  Источник: [SDL_stdinc.h:4384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4384) · [SDL_stdinc.h:4417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_544f262ba894999e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand_r](https://wiki.libsdl.org/SDL3/SDL_rand_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L261)

  Отформатируйте UUID в string, следуя стандартному format.

  **Форма вызова [`apr_uuid_format`](../../docs/core_catalog/bindings/random.lm2#L261):**

  ```lm2
  random\apr_util\uuid_format(input_buffer input_uuid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uuid.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-25)

  Источник: [apr_uuid.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L55) · [apr_uuid.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fbe994e41d96a8ff).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L271)

  Создайте и верните (новый) UUID.

  **Форма вызова [`apr_uuid_get`](../../docs/core_catalog/bindings/random.lm2#L271):**

  ```lm2
  random\apr_util\uuid_get(input_uuid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [getuuid.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=ru#line-175)

  Источник: [apr_uuid.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L49) · [apr_uuid.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_87c7ce6e046291dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L248)

  Разобрать string стандартного format в UUID.

  **Форма вызова [`apr_uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L248):**

  ```lm2
  random\apr_util\uuid_parse(input_uuid input_uuid_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uuid.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-94)

  Источник: [apr_uuid.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L64) · [apr_uuid.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_34b97f96923644e7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L405)

  **Форма вызова [`gb_random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L405):**

  ```lm2
  random\gb\random_gen_isize(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8906)

  Источник: [gb.h:2140](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_bb1d9da401702747).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L414)

  **Форма вызова [`gb_random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L414):**

  ```lm2
  random\gb\random_gen_u32(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8875)

  Источник: [gb.h:2137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1540cbcf7135fecc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_u32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L419)

  **Форма вызова [`gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L419):**

  ```lm2
  random\gb\random_gen_u32_unique(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8890)

  Источник: [gb.h:2138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dabe801b69efbeef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_u32_unique](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L428)

  **Форма вызова [`gb_random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L428):**

  ```lm2
  random\gb\random_gen_u64(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8901)

  Источник: [gb.h:2139](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_078870cb0b0e5d2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L287)

  **Форма вызова [`lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L287):**

  ```lm2
  random\ea_libc\lmx_ea_rand()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [rand.c:85 (rand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-85)

  Источник: [lmx_ea_libc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_8a0f7e5dfb168d21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L297)

  **Форма вызова [`lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L297):**

  ```lm2
  random\ea_libc\lmx_ea_rand_r(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rand.c:76 (rand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-76)

  Источник: [lmx_ea_libc.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7f214dd7071225bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3525)

  **Форма вызова [`lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3525):**

  ```lm2
  random\xoshiro\lmx_rng_next(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scientific_rng.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-38)

  Источник: [lmx_rng.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_7976a554554eb93e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

<a id="example-capi_7976a554554eb93e"></a>
#### Шаблон вызова: `random\lmx_rng_next`

Один шаг из состояния [1, 2, 3, 4] и проверка первого результата.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @random\xoshiro\lmx_rng: rng
        return: uint64_t
        run:
            return: random\lmx_rng_next(rng)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `rng` | A writable lmx_rng whose four uint64_t state words are exactly [1, 2, 3, 4], reset before each example or test. |

Условия этого примера:

- Use an isolated deterministic test state; the call mutates it, so reset it before repeating the expected-value test.

Проверка ожидает нативный результат: `11520`.

[Пример LMX](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-pcg-common"></a>
### PCG: общие преобразования

Аргументов нет: `pcg32_random` и `pcg64_random` возвращают следующее 32- или 64-битное число общего генератора и продвигают его состояние.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1751)

  **Форма вызова [`pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1751):**

  ```lm2
  random\pcg_c\pcg32_random()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [pcg-global-32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-35)

  Источник: [pcg_variants.h:2494](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6cacf3f78955b313).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg32_random](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)

- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1759)

  **Форма вызова [`pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1759):**

  ```lm2
  random\pcg_c\pcg64_random()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [pcg_variants.h:2500](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8a8c907238750d0e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg64_random](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)

<a id="family-pcg-mcg"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1875)

  **Форма вызова [`pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1875):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061)

  Источник: [pcg_variants.h:2061](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_77d9402eeed530c2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)

- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1880)

  **Форма вызова [`pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1880):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472)

  Источник: [pcg_variants.h:1472](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0aa19787a855ab51).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)

- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1885)

  **Форма вызова [`pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1885):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161)

  Источник: [pcg_variants.h:1161](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2d7001d0e0bceea0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)

- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1890)

  **Форма вызова [`pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1890):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225)

  Источник: [pcg_variants.h:2225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0898f8b101e7f21f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)

- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1972)

  **Форма вызова [`pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1972):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006)

  Источник: [pcg_variants.h:2006](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4a0d30f716c037cc).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)

- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1977)

  **Форма вызова [`pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1977):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417)

  Источник: [pcg_variants.h:1417](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_abea6e4544cb03d8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)

- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1982)

  **Форма вызова [`pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1982):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106)

  Источник: [pcg_variants.h:1106](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_533d0776b7e6f1a2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)

- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043)

  **Форма вызова [`pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024)

  Источник: [pcg_variants.h:2024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0ca0c5a6a34aeb81).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)

- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2048)

  **Форма вызова [`pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2048):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435)

  Источник: [pcg_variants.h:1435](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_277c72e356ecdca0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)

- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2053)

  **Форма вызова [`pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2053):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124)

  Источник: [pcg_variants.h:1124](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8e0a5d2e735bb2ae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)

- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2125)

  **Форма вызова [`pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2125):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042)

  Источник: [pcg_variants.h:2042](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4eabf1e7d5578f80).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)

- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2130)

  **Форма вызова [`pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2130):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453)

  Источник: [pcg_variants.h:1453](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0af115dece32ab23).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)

- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2135)

  **Форма вызова [`pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2135):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142)

  Источник: [pcg_variants.h:1142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c16a08d7e41b3471).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)

- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2140)

  **Форма вызова [`pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2140):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206)

  Источник: [pcg_variants.h:2206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2848bb94cae716e0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)

<a id="family-pcg-single"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1895)

  **Форма вызова [`pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1895):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831)

  Источник: [pcg_variants.h:1831](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f2900f5154f6f48d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)

- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1851)

  **Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1851):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572)

  Источник: [pcg_variants.h:1572](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9e567e940e19edf3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)

- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1900)

  **Форма вызова [`pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1900):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238)

  Источник: [pcg_variants.h:1238](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b6bec9dc7cf062b1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)

- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1905)

  **Форма вызова [`pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1905):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927)

  Источник: [pcg_variants.h:927](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2fb1a8894ec065ae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)

- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1910)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1910):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102)

  Источник: [pcg_variants.h:2102](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fde3e0f255b24e15).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1856)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1856):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267)

  Источник: [pcg_variants.h:2267](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_de869eca00a8218c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)

- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1988)

  function генерации для RXS M

  **Форма вызова [`pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1988):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776)

  Источник: [pcg_variants.h:1774](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1774) · [pcg_variants.h:1776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_501cd816b56f49a3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)

- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1958)

  **Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1958):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514)

  Источник: [pcg_variants.h:1514](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_69c1e0ffad3a33d4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)

- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1994)

  function генерации для XSH RR

  **Форма вызова [`pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1994):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183)

  Источник: [pcg_variants.h:1181](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1181) · [pcg_variants.h:1183](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2c3feb7e0607a66a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)

- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2000)

  function генерации для XSH RS

  **Форма вызова [`pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2000):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872)

  Источник: [pcg_variants.h:870](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L870) · [pcg_variants.h:872](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fd3bdc617da22ae2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)

- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2058)

  **Форма вызова [`pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2058):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794)

  Источник: [pcg_variants.h:1794](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bde30eabd2d27980).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)

- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2092)

  **Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2092):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533)

  Источник: [pcg_variants.h:1533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_71be1db371407af7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)

- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2063)

  **Форма вызова [`pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2063):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201)

  Источник: [pcg_variants.h:1201](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ecbe551e0259cbd6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)

- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2068)

  **Форма вызова [`pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2068):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890)

  Источник: [pcg_variants.h:890](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_764b87aac1d83311).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)

- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2145)

  **Форма вызова [`pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2145):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812)

  Источник: [pcg_variants.h:1812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9847527ac1a0e84e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)

- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2190)

  **Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2190):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552)

  Источник: [pcg_variants.h:1552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ea996d9a1817be5d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)

- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2150)

  **Форма вызова [`pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2150):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219)

  Источник: [pcg_variants.h:1219](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a77e639a6f13317a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)

- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2155)

  **Форма вызова [`pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2155):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908)

  Источник: [pcg_variants.h:908](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0da45422c6fc092c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)

- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2161)

  function генерации для XSL RR ( определены только для type "large")

  **Форма вызова [`pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2161):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083)

  Источник: [pcg_variants.h:2081](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2081) · [pcg_variants.h:2083](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f87796dc209ed7c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2196)

  function генерации для XSL RR RR ( определены только для type "large")

  **Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2196):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247)

  Источник: [pcg_variants.h:2245](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2245) · [pcg_variants.h:2247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_77a2737c374e2d80).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)

- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2236)

  function генерации для RXS M XS (нет версий MCG, поскольку они не имеют смысла, если вы хотите использовать все состояние)

  **Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2236):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496)

  Источник: [pcg_variants.h:1492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1492) · [pcg_variants.h:1496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b2c1e9fde94e9d79).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_8_rxs_m_xs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)

<a id="family-pcg-selected"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2280)

  **Форма вызова [`pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2280):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985)

  Источник: [pcg_variants.h:1985](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e3ad047327b06f9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)

- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2266)

  **Форма вызова [`pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2266):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753)

  Источник: [pcg_variants.h:1753](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d6593826ea017c60).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)

- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2285)

  **Форма вызова [`pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2285):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396)

  Источник: [pcg_variants.h:1396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d9da785e03a8d3d0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)

- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2290)

  **Форма вызова [`pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2290):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085)

  Источник: [pcg_variants.h:1085](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7bb626169480575f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)

- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2295)

  **Форма вызова [`pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2295):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185)

  Источник: [pcg_variants.h:2185](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c7a03c1ec5b081a6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)

- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2271)

  **Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2271):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351)

  Источник: [pcg_variants.h:2351](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1ce9daa6b8d090b5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)

- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2322)

  **Форма вызова [`pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2322):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926)

  Источник: [pcg_variants.h:1926](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_db8d67e833c630e5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)

- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2313)

  **Форма вызова [`pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2313):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692)

  Источник: [pcg_variants.h:1692](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9917aa21848abd92).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)

- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2327)

  **Форма вызова [`pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2327):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335)

  Источник: [pcg_variants.h:1335](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_36c6e3955e48cd84).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)

- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2332)

  **Форма вызова [`pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2332):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024)

  Источник: [pcg_variants.h:1024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_828aa695ecd56059).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)

- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2350)

  **Форма вызова [`pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2350):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945)

  Источник: [pcg_variants.h:1945](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1aae5abebec41f39).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)

- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2369)

  **Форма вызова [`pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2369):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712)

  Источник: [pcg_variants.h:1712](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f8b5b23420d6496a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)

- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2355)

  **Форма вызова [`pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2355):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355)

  Источник: [pcg_variants.h:1355](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_be263e99412a18e7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)

- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2360)

  **Форма вызова [`pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2360):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044)

  Источник: [pcg_variants.h:1044](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9758ef78d9119c61).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)

- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2387)

  **Форма вызова [`pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2387):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964)

  Источник: [pcg_variants.h:1964](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e892625cefd4c06).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)

- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2411)

  **Форма вызова [`pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2411):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732)

  Источник: [pcg_variants.h:1732](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f124a7d240347c6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)

- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2392)

  **Форма вызова [`pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2392):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375)

  Источник: [pcg_variants.h:1375](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f3ece29f5af3379).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)

- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2397)

  **Форма вызова [`pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2397):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064)

  Источник: [pcg_variants.h:1064](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_42ab6e6f1c355ff0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)

- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2402)

  **Форма вызова [`pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2402):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164)

  Источник: [pcg_variants.h:2164](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29ca632a6853e939).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)

- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2416)

  **Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2416):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330)

  Источник: [pcg_variants.h:2330](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_598626ceda32126a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)

- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2434)

  **Форма вызова [`pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2434):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672)

  Источник: [pcg_variants.h:1672](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8e1987c97a9fcb15).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_8_rxs_m_xs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)

<a id="family-pcg-unique"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1915)

  **Форма вызова [`pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1915):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906)

  Источник: [pcg_variants.h:1906](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ace26f722be6be78).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)

- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1861)

  **Форма вызова [`pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1861):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651)

  Источник: [pcg_variants.h:1651](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_687725c376c067dd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)

- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1920)

  **Форма вызова [`pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1920):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314)

  Источник: [pcg_variants.h:1314](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a2a3164ab737df18).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)

- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1925)

  **Форма вызова [`pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1925):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003)

  Источник: [pcg_variants.h:1003](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_343d22021f071ed6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)

- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1930)

  **Форма вызова [`pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1930):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142)

  Источник: [pcg_variants.h:2142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_21f5ebf28e82bc49).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)

- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1866)

  **Форма вызова [`pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1866):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308)

  Источник: [pcg_variants.h:2308](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41b45c27e0f3708b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)

- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2005)

  **Форма вызова [`pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2005):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851)

  Источник: [pcg_variants.h:1851](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0fb0e028e13e6874).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)

- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1963)

  **Форма вызова [`pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1963):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593)

  Источник: [pcg_variants.h:1593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7fd1b4c759f962f3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)

- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2010)

  **Форма вызова [`pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2010):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259)

  Источник: [pcg_variants.h:1259](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41925012425037b2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)

- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2015)

  **Форма вызова [`pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2015):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948)

  Источник: [pcg_variants.h:948](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b253331a369dae01).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)

- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2073)

  **Форма вызова [`pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2073):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869)

  Источник: [pcg_variants.h:1869](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5ffe36aabe0f37a9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)

- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2097)

  **Форма вызова [`pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2097):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612)

  Источник: [pcg_variants.h:1612](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_200e15fa28cc0978).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)

- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2078)

  **Форма вызова [`pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2078):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277)

  Источник: [pcg_variants.h:1277](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c754f0c1421617b6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)

- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2083)

  **Форма вызова [`pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2083):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966)

  Источник: [pcg_variants.h:966](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0003c362653ff32c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)

- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2166)

  **Форма вызова [`pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2166):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887)

  Источник: [pcg_variants.h:1887](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a0e836d96266bb17).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)

- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2201)

  **Форма вызова [`pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2201):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631)

  Источник: [pcg_variants.h:1631](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2ed62443c2af5792).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)

- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2171)

  **Форма вызова [`pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2171):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295)

  Источник: [pcg_variants.h:1295](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f6085746025dfd64).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)

- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2176)

  **Форма вызова [`pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2176):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984)

  Источник: [pcg_variants.h:984](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_dfb0c29775d6ec81).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)

- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2181)

  **Форма вызова [`pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2181):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123)

  Источник: [pcg_variants.h:2123](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_492c61ae407faf76).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)

- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2206)

  **Форма вызова [`pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2206):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288)

  Источник: [pcg_variants.h:2288](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3e9c4cccb29354b5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)

<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

Генератор ограниченного диапазона принимает его границу или параметры распределения. Выберите этот интерфейс, когда результат должен удовлетворять заданному диапазону.


<a id="family-random-bounded"></a>
### Значения в заданном диапазоне

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `rng`, `state` | Изменяемое состояние генератора; формы без аргумента используют общее состояние. |
| `lower_inc`, `higher_inc` | Нижняя и верхняя границы `gb_random_range_*`. Формы uniform/SDL_randf возвращают число в [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L3187)

  Сгенерируйте однородное псевдослучайное число с плавающей запятой меньше 1.0.

  **Результат:** случайное значение в диапазоне [0.0, 1.0).

  **Форма вызова [`SDL_randf`](../../docs/core_catalog/bindings/random.lm2#L3187):**

  ```lm2
  random\sdl\randf()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_random.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-46)

  Источник: [SDL_stdinc.h:4338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4338) · [SDL_stdinc.h:4359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4359)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa146755d939bb57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_randf](https://wiki.libsdl.org/SDL3/SDL_randf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L3210)

  Сгенерируйте однородное псевдослучайное число с плавающей запятой меньше 1.0.

  **Результат:** случайное значение в диапазоне [0.0, 1.0).

  **Форма вызова [`SDL_randf_r`](../../docs/core_catalog/bindings/random.lm2#L3210):**

  ```lm2
  random\sdl\randf_r(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_random.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-110)

  Источник: [SDL_stdinc.h:4419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4419) · [SDL_stdinc.h:4444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4444)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7795d9c5525cde1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_randf_r](https://wiki.libsdl.org/SDL3/SDL_randf_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3510)

  Включено по умолчанию в полной математической цели. При этом используются текущие разрешающие реализации, выбранные вместо GPL Cubature.

  **Форма вызова [`c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3510):**

  ```lm2
  random\xoshiro\c99_gsl_rng_uniform(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34)

  Источник: [c99_gsl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L27) · [c99_gsl.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_f2f92e1e72142ad3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L367)

  **Форма вызова [`gb_random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L367):**

  ```lm2
  random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8959)

  Источник: [gb.h:2143](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ccf0940d17054247).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_range_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L381)

  **Форма вызова [`gb_random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L381):**

  ```lm2
  random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8914)

  Источник: [gb.h:2141](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_278c8e3b0a9f02d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_range_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L395)

  **Форма вызова [`gb_random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L395):**

  ```lm2
  random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8923)

  Источник: [gb.h:2142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_532176c5187f581a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_range_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3516)

  Равномерный двоичный double в [0, 1),  с использованием старших bit 53.

  **Форма вызова [`lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3516):**

  ```lm2
  random\xoshiro\lmx_rng_uniform(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scientific_rng.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-232)

  Источник: [lmx_rng.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L16) · [lmx_rng.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_134ad63c085e06c4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

<a id="family-pcg-common-2"></a>
### PCG: общие преобразования

**Аргументы:** `bound` — Положительная верхняя граница: результат принадлежит [0, bound). Используется общее состояние PCG.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2600)

  **Форма вызова [`pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2600):**

  ```lm2
  random\pcg_c\pcg32_boundedrand(input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pcg-global-32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-40)

  Источник: [pcg_variants.h:2495](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e504df620dea81e7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg32_boundedrand](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)

- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2654)

  **Форма вызова [`pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2654):**

  ```lm2
  random\pcg_c\pcg64_boundedrand(input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pcg_variants.h:2501](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ee018d3b2a88ffb2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg64_boundedrand](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)

<a id="family-pcg-mcg-2"></a>
### PCG: мультипликативный генератор

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L878)

  **Форма вызова [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L878):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069)

  Источник: [pcg_variants.h:2069](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4e620ae50ec0a2a3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)

- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L884)

  **Форма вызова [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L884):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480)

  Источник: [pcg_variants.h:1480](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e011c8c5d78fca7c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)

- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L890)

  **Форма вызова [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L890):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169)

  Источник: [pcg_variants.h:1169](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_481a05759909255e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)

- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L896)

  **Форма вызова [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L896):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233)

  Источник: [pcg_variants.h:2233](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a09850d8391e1f73).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)

- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1018)

  **Форма вызова [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1018):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013)

  Источник: [pcg_variants.h:2013](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_384b5e895951fe18).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)

- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1024)

  **Форма вызова [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1024):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424)

  Источник: [pcg_variants.h:1424](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_58a5d7e9a6f8b73b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)

- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1030)

  **Форма вызова [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1030):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113)

  Источник: [pcg_variants.h:1113](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1253f0c848c86fef).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)

- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1078)

  **Форма вызова [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1078):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031)

  Источник: [pcg_variants.h:2031](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c2232d81c13ec2d6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)

- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1084)

  **Форма вызова [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1084):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442)

  Источник: [pcg_variants.h:1442](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f2a5d2e6d270736a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)

- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1090)

  **Форма вызова [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1090):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131)

  Источник: [pcg_variants.h:1131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_87bc803d70e66f80).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)

- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1200)

  **Форма вызова [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1200):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049)

  Источник: [pcg_variants.h:2049](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bb976145bbab438d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)

- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1206)

  **Форма вызова [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1206):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460)

  Источник: [pcg_variants.h:1460](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_71d47cccf9a07b6f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)

- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1212)

  **Форма вызова [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1212):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149)

  Источник: [pcg_variants.h:1149](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f11aa83b64a612f3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)

- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1218)

  **Форма вызова [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1218):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213)

  Источник: [pcg_variants.h:2213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_eff099859e59ff83).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)

<a id="family-pcg-single-2"></a>
### PCG: общий параметр потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L902)

  **Форма вызова [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L902):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839)

  Источник: [pcg_variants.h:1839](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4b06a58d11c610b5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)

- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L804)

  **Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L804):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581)

  Источник: [pcg_variants.h:1581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d1e139d4cafa5abb).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)

- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L908)

  **Форма вызова [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L908):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247)

  Источник: [pcg_variants.h:1247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41828eb97a01a35d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)

- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L914)

  **Форма вызова [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L914):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936)

  Источник: [pcg_variants.h:936](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9e4a0170375de54b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)

- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L920)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L920):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111)

  Источник: [pcg_variants.h:2111](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_39f119b0afdb77f5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L810)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L810):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276)

  Источник: [pcg_variants.h:2276](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3ca2055211e8cd1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)

- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1036)

  **Форма вызова [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1036):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783)

  Источник: [pcg_variants.h:1783](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_97bfb1fd1d0e92c1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)

- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L956)

  **Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L956):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522)

  Источник: [pcg_variants.h:1522](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_98df24e0a4a0672a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)

- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1042)

  **Форма вызова [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1042):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190)

  Источник: [pcg_variants.h:1190](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4edc5709be983b83).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)

- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1048)

  **Форма вызова [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1048):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879)

  Источник: [pcg_variants.h:879](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_34f7bac947f1ce0b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)

- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1096)

  **Форма вызова [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1096):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801)

  Источник: [pcg_variants.h:1801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_caf983b07d91275e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)

- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1138)

  **Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1138):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541)

  Источник: [pcg_variants.h:1541](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_06cb0d49ee1593be).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)

- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1102)

  **Форма вызова [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1102):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208)

  Источник: [pcg_variants.h:1208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1ddc73ea577e45cc).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)

- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1108)

  **Форма вызова [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1108):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897)

  Источник: [pcg_variants.h:897](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3f367bcec7a5febd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)

- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1224)

  **Форма вызова [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1224):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819)

  Источник: [pcg_variants.h:1819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_94c4431a0cbfb22a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)

- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1278)

  **Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1278):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560)

  Источник: [pcg_variants.h:1560](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_976f47f7cd46e142).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)

- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1230)

  **Форма вызова [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1230):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226)

  Источник: [pcg_variants.h:1226](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a02c6db75b7a7d7d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)

- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1236)

  **Форма вызова [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1236):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915)

  Источник: [pcg_variants.h:915](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cdb85f61eb9afb9b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)

- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1242)

  **Форма вызова [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1242):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090)

  Источник: [pcg_variants.h:2090](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8f02453f3820eabd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1284)

  **Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1284):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255)

  Источник: [pcg_variants.h:2255](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_90e6cf3d9c7d4335).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)

- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1352)

  **Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1352):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503)

  Источник: [pcg_variants.h:1503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b9573cac2996157a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_8_rxs_m_xs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)

<a id="family-pcg-selected-2"></a>
### PCG: выбор потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1451)

  **Форма вызова [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1451):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994)

  Источник: [pcg_variants.h:1994](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1074f7f1a48f2ea6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)

- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1410)

  **Форма вызова [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1410):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762)

  Источник: [pcg_variants.h:1762](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_36fe166bf0766b61).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)

- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1457)

  **Форма вызова [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1457):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405)

  Источник: [pcg_variants.h:1405](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_44af70dac4e90a67).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)

- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1463)

  **Форма вызова [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1463):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094)

  Источник: [pcg_variants.h:1094](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7310bb1a8058bac8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)

- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1469)

  **Форма вызова [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1469):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194)

  Источник: [pcg_variants.h:2194](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c58a2a71bd63f583).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)

- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1416)

  **Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1416):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360)

  Источник: [pcg_variants.h:2360](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a7f1ebc8b6bea40a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)

- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1516)

  **Форма вызова [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1516):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934)

  Источник: [pcg_variants.h:1934](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f74905c382ddc8b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)

- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1481)

  **Форма вызова [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1481):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700)

  Источник: [pcg_variants.h:1700](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3cc90009c1248fae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)

- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1522)

  **Форма вызова [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1522):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343)

  Источник: [pcg_variants.h:1343](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d8c302c078c50d78).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)

- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1528)

  **Форма вызова [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1528):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032)

  Источник: [pcg_variants.h:1032](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1115b67dc4f4daf6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)

- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1540)

  **Форма вызова [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1540):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953)

  Источник: [pcg_variants.h:1953](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0977ea334dbdc8bf).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)

- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1564)

  **Форма вызова [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1564):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720)

  Источник: [pcg_variants.h:1720](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e60e5e0bff393dff).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)

- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1546)

  **Форма вызова [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1546):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363)

  Источник: [pcg_variants.h:1363](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c5525100d130cb68).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)

- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1552)

  **Форма вызова [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1552):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052)

  Источник: [pcg_variants.h:1052](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c515d2fbd2c59c89).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)

- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1599)

  **Форма вызова [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1599):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972)

  Источник: [pcg_variants.h:1972](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_de7fbee6a5ef8cb0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)

- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629)

  **Форма вызова [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740)

  Источник: [pcg_variants.h:1740](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f160badbf351733).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)

- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1605)

  **Форма вызова [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1605):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383)

  Источник: [pcg_variants.h:1383](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f0d444d7d4a762b2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)

- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611)

  **Форма вызова [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072)

  Источник: [pcg_variants.h:1072](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9ecd49ff11f185a4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)

- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617)

  **Форма вызова [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172)

  Источник: [pcg_variants.h:2172](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1187d13081d675ec).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)

- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1635)

  **Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1635):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338)

  Источник: [pcg_variants.h:2338](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6522081f0390abed).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)

- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1670)

  **Форма вызова [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1670):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680)

  Источник: [pcg_variants.h:1680](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5afe2d7bd8862f41).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_8_rxs_m_xs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)

<a id="family-pcg-unique-2"></a>
### PCG: поток экземпляра

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L926)

  **Форма вызова [`pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L926):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914)

  Источник: [pcg_variants.h:1914](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b3926941df6583a1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)

- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L816)

  **Форма вызова [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L816):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660)

  Источник: [pcg_variants.h:1660](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b1749c95b267bf05).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)

- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L932)

  **Форма вызова [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L932):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323)

  Источник: [pcg_variants.h:1323](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_48953b1ad160dd24).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)

- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L938)

  **Форма вызова [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L938):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012)

  Источник: [pcg_variants.h:1012](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_07f0d0750f8328ef).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)

- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L944)

  **Форма вызова [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L944):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151)

  Источник: [pcg_variants.h:2151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e125e4e3b8c89c8c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)

- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L822)

  **Форма вызова [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L822):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317)

  Источник: [pcg_variants.h:2317](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4a766cefb7bebd84).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)

- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1054)

  **Форма вызова [`pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1054):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858)

  Источник: [pcg_variants.h:1858](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e5d955c16e22d2a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)

- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L962)

  **Форма вызова [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L962):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601)

  Источник: [pcg_variants.h:1601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5aa23bf7b163f1ea).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)

- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1060)

  **Форма вызова [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1060):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266)

  Источник: [pcg_variants.h:1266](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_606957d4d1bf22b4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)

- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1066)

  **Форма вызова [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1066):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955)

  Источник: [pcg_variants.h:955](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4231db207c6da996).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)

- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1114)

  **Форма вызова [`pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1114):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876)

  Источник: [pcg_variants.h:1876](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d305b0cbd0455956).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)

- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1144)

  **Форма вызова [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1144):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620)

  Источник: [pcg_variants.h:1620](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_668eda75048321f9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)

- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1120)

  **Форма вызова [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1120):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284)

  Источник: [pcg_variants.h:1284](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d41b02514baf51e7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)

- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1126)

  **Форма вызова [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1126):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973)

  Источник: [pcg_variants.h:973](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_81d93aa7abd3d269).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)

- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1248)

  **Форма вызова [`pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1248):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894)

  Источник: [pcg_variants.h:1894](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_181149d1bb34a207).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)

- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1290)

  **Форма вызова [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1290):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639)

  Источник: [pcg_variants.h:1639](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bccbdb40d991011f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)

- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1254)

  **Форма вызова [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1254):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302)

  Источник: [pcg_variants.h:1302](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_20bf3fc909614362).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)

- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1260)

  **Форма вызова [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1260):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991)

  Источник: [pcg_variants.h:991](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_eab368e6577f7a93).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)

- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1266)

  **Форма вызова [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1266):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130)

  Источник: [pcg_variants.h:2130](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_daea004da0a17b21).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)

- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1296)

  **Форма вызова [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1296):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296)

  Источник: [pcg_variants.h:2296](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_21511586ac55e9c2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)

<a id="purpose-jump"></a>
## Переходы и независимые потоки

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `state` | Состояние, которое переносится вперёд по последовательности; xoshiro хранит четыре 64-битных слова. |
| `delta` | Число шагов перехода PCG. |
| `cur_mult`, `cur_plus` | Множитель и прибавляемая константа линейного перехода состояния. |
| `jump` | Полином перехода xoshiro для выбора далёкого участка последовательности. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3533)

  **Форма вызова [`lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3533):**

  ```lm2
  random\xoshiro\lmx_rng_jump(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scientific_rng.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-61)

  Источник: [lmx_rng.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_f2777f54811d33f3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3498)

  **Форма вызова [`lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3498):**

  ```lm2
  random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scientific_rng.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-164)

  Источник: [lmx_rng.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_00e5ef6fcc01711f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3473)

  **Форма вызова [`lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3473):**

  ```lm2
  random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

  Источник: [lmx_rng.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L15) · [scientific_rng.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/scientific_rng.c#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_6c3cf423212f5210).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3538)

  **Форма вызова [`lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3538):**

  ```lm2
  random\xoshiro\lmx_rng_long_jump(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scientific_rng.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-93)

  Источник: [lmx_rng.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_ad1bf3aec6be9f2e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2662)

  **Форма вызова [`pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2662):**

  ```lm2
  random\pcg_c\pcg32_advance(input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pcg-global-32.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-50)

  Источник: [pcg_variants.h:2497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a81c2d614052124c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg32_advance](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)

- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1778)

  **Форма вызова [`pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1778):**

  ```lm2
  random\pcg_c\pcg64_advance(input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pcg_variants.h:2503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_74bbb2706c65b166).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg64_advance](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)

- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1817)

  **Форма вызова [`pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1817):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pcg_variants.h:400](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6ccb3ebc25abf562).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_advance_lcg_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)

- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2568)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2568):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pcg-advance-16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-44)

  Источник: [pcg-advance-16.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-16.c#L33) · [pcg_variants.h:392](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_952fea5211ca5731).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_advance_lcg_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)

- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2625)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2625):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pcg-advance-32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-44)

  Источник: [pcg-advance-32.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-32.c#L33) · [pcg_variants.h:394](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e000c6683127fa83).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_advance_lcg_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)

- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2703)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2703):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pcg-advance-64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-44)

  Источник: [pcg-advance-64.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-64.c#L33) · [pcg_variants.h:396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ca9649cb98eec0d8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_advance_lcg_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)

- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2755)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2755):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pcg-advance-8.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-44)

  Источник: [pcg-advance-8.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-8.c#L33) · [pcg_variants.h:388](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_99c5fdabb60cd9ad).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_advance_lcg_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L390)

- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L832)

  **Форма вызова [`pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L832):**

  ```lm2
  random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625)

  Источник: [pcg_variants.h:625](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_315539de2b3d6c0e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)

- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L972)

  **Форма вызова [`pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L972):**

  ```lm2
  random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473)

  Источник: [pcg_variants.h:473](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8b99675462eb5062).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)

- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1154)

  **Форма вызова [`pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1154):**

  ```lm2
  random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521)

  Источник: [pcg_variants.h:521](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4ba60886e68d39f8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)

- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1306)

  **Форма вызова [`pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1306):**

  ```lm2
  random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569)

  Источник: [pcg_variants.h:569](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_20d8d9d15e88695b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)

- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1362)

  **Форма вызова [`pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1362):**

  ```lm2
  random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426)

  Источник: [pcg_variants.h:426](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_deffe3a4bada7f8c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)

- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L838)

  **Форма вызова [`pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L838):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609)

  Источник: [pcg_variants.h:609](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d897b771ec04af1f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)

- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L978)

  **Форма вызова [`pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L978):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462)

  Источник: [pcg_variants.h:462](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e53e067c7ea173f5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)

- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1160)

  **Форма вызова [`pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1160):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510)

  Источник: [pcg_variants.h:510](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bb4ecf84019e8676).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)

- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1312)

  **Форма вызова [`pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1312):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558)

  Источник: [pcg_variants.h:558](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_96fbdbd062a37cb8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)

- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1368)

  **Форма вызова [`pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1368):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415)

  Источник: [pcg_variants.h:415](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_12f80f2164a8f7ef).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)

- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1426)

  **Форма вызова [`pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1426):**

  ```lm2
  random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657)

  Источник: [pcg_variants.h:657](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fb6f0fc357e43c28).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)

- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1491)

  **Форма вызова [`pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1491):**

  ```lm2
  random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497)

  Источник: [pcg_variants.h:497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3b806ff95a1aed8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)

- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1574)

  **Форма вызова [`pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1574):**

  ```lm2
  random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545)

  Источник: [pcg_variants.h:545](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f6815fc60ccf204c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)

- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1645)

  **Форма вызова [`pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1645):**

  ```lm2
  random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593)

  Источник: [pcg_variants.h:593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_567e0a12ff144f9b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)

- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1680)

  **Форма вызова [`pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1680):**

  ```lm2
  random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449)

  Источник: [pcg_variants.h:449](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ba3a420e673fe4d9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)

- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L844)

  **Форма вызова [`pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L844):**

  ```lm2
  random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641)

  Источник: [pcg_variants.h:641](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_69deb3aedcc47a74).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)

- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L984)

  **Форма вызова [`pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L984):**

  ```lm2
  random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485)

  Источник: [pcg_variants.h:485](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c1e9a8ea276336ee).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)

- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1166)

  **Форма вызова [`pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1166):**

  ```lm2
  random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533)

  Источник: [pcg_variants.h:533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f540f6cf940007db).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)

- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1318)

  **Форма вызова [`pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1318):**

  ```lm2
  random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581)

  Источник: [pcg_variants.h:581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_39209439ad62d786).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)

- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1374)

  **Форма вызова [`pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1374):**

  ```lm2
  random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438)

  Источник: [pcg_variants.h:438](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e2a529dfc44bc698).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

Последовательность Sobol используется для равномерного покрытия многомерной области. Размерность и состояние последовательности задаются явно; целочисленные вспомогательные операции описаны рядом.

| Аргументы | Назначение и использование |
| --- | --- |
| `dim_num`, `m`, `quasi` | Размерность последовательности и выходной вектор с одной координатой на измерение. |
| `seed`, `skip` | Изменяемый номер точки либо число пропускаемых начальных точек. |
| `n`, `table` | Число точек и таблица результата размерности dim×n. |
| `i1`, `i2`, `b`, `c` | Целые аргументы вспомогательных битовых/арифметических операций. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3291)

  **Пример LMX:**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(1024)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 11. Пример не запускался (NOT_RUN).

  **Форма вызова [`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3291):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-36)

  Источник: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8) · [sobol_c99.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_e2f2b23ce8df5e52).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3296)

  **Форма вызова [`lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3296):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_lo0(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-105)

  Источник: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9) · [sobol_c99.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_4293619bb2990ed0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3370)

  **Форма вызова [`lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3370):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28523](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28523)

  Источник: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_21a3a5887bf50a42).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3281)

  **Форма вызова [`lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3281):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28537](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28537)

  Источник: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_eaecd999e5c8238f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3357)

  **Форма вызова [`lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3357):**

  ```lm2
  random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:13893](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13893)

  Источник: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12) · [sobol_c99.c:13944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_1bb9e7eb8ef21eb4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3323)

  **Форма вызова [`lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3323):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_hi1(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:13991](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13991)

  Источник: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_4bf5803722066863).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3328)

  **Форма вызова [`lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3328):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_lo0(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:14060](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-14060)

  Источник: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_6aec9f78144493d4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3308)

  **Форма вызова [`lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3308):**

  ```lm2
  random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:27858](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27858)

  Источник: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_5d89d35b53330372).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3314)

  **Форма вызова [`lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3314):**

  ```lm2
  random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:27897](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27897)

  Источник: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_c7432dabe4d0b62b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3383)

  **Форма вызова [`lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3383):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28530](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28530)

  Источник: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_ecc1af41f18c7ad4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3268)

  **Форма вызова [`lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3268):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28546](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28546)

  Источник: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_a3d3f56dd0689856).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3397)

  **Форма вызова [`lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3397):**

  ```lm2
  random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:27936](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27936)

  Источник: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20) · [sobol_c99.c:27989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L27989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_1fb22e8da2737599).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3245)

  **Форма вызова [`lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3245):**

  ```lm2
  random\sobol\lmx_sobol_r4_nint(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28034](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28034)

  Источник: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22) · [sobol_c99.c:28069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28069)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_ee6516435c4caafb).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3418)

  **Форма вызова [`lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3418):**

  ```lm2
  random\sobol\lmx_sobol_r4_uniform_01(input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28089](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28089)

  Источник: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23) · [sobol_c99.c:28154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_7b372a982e3c3a3b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3235)

  **Форма вызова [`lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3235):**

  ```lm2
  random\sobol\lmx_sobol_r8_nint(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28190](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28190)

  Источник: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25) · [sobol_c99.c:28225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_9703ea58babe1d68).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3408)

  **Форма вызова [`lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3408):**

  ```lm2
  random\sobol\lmx_sobol_r8_uniform_01(input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28245](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28245)

  Источник: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26) · [sobol_c99.c:28310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_0de5ce3d6c26ad63).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3343)

  **Форма вызова [`lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3343):**

  ```lm2
  random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28346](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28346)

  Источник: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28) · [sobol_c99.c:28374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_31fbb99a05d7ccf8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3255)

  **Форма вызова [`lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3255):**

  ```lm2
  random\sobol\lmx_sobol_tau_sobol(input_dim_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sobol_c99.c:28398](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28398)

  Источник: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30) · [sobol_c99.c:28468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_336debb95638c716).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Пример: `random\lmx_sobol_i4_bit_hi1`

Поиск позиции старшего установленного бита с нумерацией от единицы.

```lm2
Examples:
    usage:
        int: n 1024
        return: int
        run:
            return: random\lmx_sobol_i4_bit_hi1(n)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_sobol\Examples\usage\run()
```

Проверка ожидает нативный результат: `11`.

[Пример LMX](../../docs/core_catalog/bindings/base_sobol.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/base_sobol.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `1024` | `11` |
| `0` | `0` |

<a id="purpose-entropy"></a>
## Энтропия и защищённые случайные байты

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `g`, `r` | Состояние сборщика энтропии или криптографического генератора. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Выходные случайные байты либо добавляемые данные энтропии; длины задаются в байтах. |
| `f_source`, `p_source`, `threshold` | Callback источника энтропии, его данные и минимальное требуемое число байтов. |
| `path` | Файл для сохранения/обновления seed генератора. |

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L137)

  Выделите и инициализируйте context SHA-256 .

  **Форма вызова [`apr_crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L137):**

  ```lm2
  random\apr\crypto_sha256_new(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sha2_glue.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fsha2_glue.c&lang=ru#line-38)

  Источник: [apr_random.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L56) · [apr_random.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2138d1aa91721d2c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L85)

  Смешайте пулы случайностей.

  **Форма вызова [`apr_random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L85):**

  ```lm2
  random\apr\random_add_entropy(input_g input_entropy_ input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-226)

  Источник: [apr_random.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L83) · [apr_random.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4a8a1d1159d364bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L160)

  Смешайте пулы случайностей после разветвления. Вызовите это в дочернем элементе после разветвления, чтобы смешать пулы случайности. Обратите внимание, что, как правило, плохая идея разветвлять процесс с настоящим PRNG — лучше иметь PRNG снаружи и получать случайность оттуда. Однако, если вам действительно необходимо это сделать, вам следует передать всю свою энтропию всем PRNG — не волнуйтесь, они не будут давать одинаковый результат. Обратите внимание, что apr_proc_fork() вызывает это за вас, поэтому только странные приложения могут вызывать его сами.

  **Форма вызова [`apr_random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L160):**

  ```lm2
  random\apr\random_after_fork(input_proc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-175)

  Источник: [apr_random.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L132) · [apr_random.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2a4868e783cf5acd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L170)

  Гарантирует, что E bit условной энтропии смешиваются с PRNG перед извлечением дальнейшей случайности.

  **Форма вызова [`apr_random_barrier`](../../docs/core_catalog/bindings/random.lm2#L170):**

  ```lm2
  random\apr\random_barrier(input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-308)

  Источник: [apr_random.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L111) · [apr_random.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8359bf13a12286fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L126)

  Инициализируйте состояние PRNG.

  **Форма вызова [`apr_random_init`](../../docs/core_catalog/bindings/random.lm2#L126):**

  ```lm2
  random\apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-106)

  Источник: [apr_random.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L65) · [apr_random.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9d1d43dd36251ef3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L100)

  Генерировать криптографически небезопасные случайные byte.

  **Форма вызова [`apr_random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L100):**

  ```lm2
  random\apr\random_insecure_bytes(input_g input_random input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-298)

  Источник: [apr_random.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L92) · [apr_random.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_943dbc67fa2274c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L180)

  Верните APR_SUCCESS, если PRNG заполнен достаточным количеством данных, и APR_ENOTENOUGHENTROPY в противном случае.

  **Форма вызова [`apr_random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L180):**

  ```lm2
  random\apr\random_insecure_ready(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-321)

  Источник: [apr_random.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L125) · [apr_random.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7097c4b924104409).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L108)

  Генерируйте криптографически безопасные случайные byte.

  **Форма вызова [`apr_random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L108):**

  ```lm2
  random\apr\random_secure_bytes(input_g input_random input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-288)

  Источник: [apr_random.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L102) · [apr_random.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7326c957fecf2a12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L186)

  Верните APR_SUCCESS, если криптографический PRNG заполнен достаточным количеством данных, в противном случае — APR_ENOTENOUGHENTROPY.

  **Форма вызова [`apr_random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L186):**

  ```lm2
  random\apr\random_secure_ready(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-314)

  Источник: [apr_random.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L118) · [apr_random.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_17be0c1ef0ac75b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L147)

  Выделите и инициализируйте (apr_crypto_sha256_new) новое состояние PRNG.

  **Форма вызова [`apr_random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L147):**

  ```lm2
  random\apr\random_standard_new(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_random.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-188)

  Источник: [apr_random.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L77) · [apr_random.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4ea98b6c7ecb778).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L727)

  Добавляет источник энтропии в опрос (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_MAX_SOURCES.

  **Форма вызова [`mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L727):**

  ```lm2
  random\mbedtls\mbedtls_entropy_add_source(input_ctx input_f_source input_p_source input_threshold input_strong)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-86)

  Источник: [entropy.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L144) · [entropy.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d3d17acfdede26c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L755)

  Освободите данные в context

  **Фрагмент исходного примера:**

  ```c
  cleanup:
      mbedtls_printf("\n");

      fclose(f);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_CTR_DRBG_C && MBEDTLS_ENTROPY_C */
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN). Условия запуска: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Форма вызова [`mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L755):**

  ```lm2
  random\mbedtls\mbedtls_entropy_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-62)

  Источник: [entropy.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L137) · [entropy.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec8c19fe5c92e88d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L666)

  Извлечение энтропии из аккумулятора (максимальная длина: MBEDTLS_ENTROPY_BLOCK_SIZE) (thread-safe, если MBEDTLS_THREADING_C включен)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L666):**

  ```lm2
  random\mbedtls\mbedtls_entropy_func(input_data input_output input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-270)

  Источник: [entropy.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L175) · [entropy.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97ebd74f82ebc8e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L739)

  Запустить дополнительный опрос сбора данных для аккумулятора (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L739):**

  ```lm2
  random\mbedtls\mbedtls_entropy_gather(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-249)

  Источник: [entropy.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L246) · [entropy.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_50add35ac93435e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L761)

  Инициализируйте context

  **Фрагмент исходного примера:**

  ```c
  if ((f = fopen(argv[1], "wb+")) == NULL) {
      mbedtls_printf("failed to open '%s' for writing.\n", argv[1]);
      mbedtls_exit(exit_code);
  }

  mbedtls_entropy_init(&entropy);
  ret = mbedtls_ctr_drbg_seed(&ctr_drbg,
                              mbedtls_entropy_func,
                              &entropy,
                              (const unsigned char *) "RANDOM_GEN",
                              10);
  if (ret != 0) {
      mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN). Условия запуска: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Форма вызова [`mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L761):**

  ```lm2
  random\mbedtls\mbedtls_entropy_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-27)

  Источник: [entropy.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L130) · [entropy.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_966a304ceb121f16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L622)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L622):**

  ```lm2
  random\mbedtls\mbedtls_entropy_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-603)

  Источник: [entropy.c:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L598) · [entropy.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_568c5855cf473421).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L629)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L629):**

  ```lm2
  random\mbedtls\mbedtls_entropy_source_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-550)

  Источник: [entropy.c:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L539) · [entropy.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_579e218801dfb961).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L705)

  Добавьте данные в аккумулятор вручную (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L705):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_manual(input_ctx input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-173)

  Источник: [entropy.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L188) · [entropy.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_089ed8b52c65daa4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L746)

  Запустите обновление начального файла в NV, используя текущий пул энтропии.

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L746):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_nv_seed(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-383)

  Источник: [entropy.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L202) · [entropy.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0a373dd05bf750d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L681)

  Прочитайте и обновите исходный файл. К этому instance добавляется начальное значение. Из исходного файла считывается не более MBEDTLS_ENTROPY_MAX_SEED_SIZE byte. Остальное игнорируется.

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR в случае ошибки файла, MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Форма вызова [`mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L681):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_seed_file(input_ctx input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-442)

  Источник: [entropy.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L226) · [entropy.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_12f632056d46028a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L689)

  Написать исходный файл

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR в случае ошибки файла или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L689):**

  ```lm2
  random\mbedtls\mbedtls_entropy_write_seed_file(input_ctx input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [entropy.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-406)

  Источник: [entropy.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L214) · [entropy.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e23c84f9aa8139a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L515)

  -- Интерфейс совместимости с NaCl --

  **Форма вызова [`randombytes`](../../docs/core_catalog/bindings/random.lm2#L515):**

  ```lm2
  random\libsodium\randombytes(input_buf input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [randombytes.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-194)

  Источник: [randombytes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L62) · [randombytes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7b510d3d3aada5a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L526)

  **Форма вызова [`randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L526):**

  ```lm2
  random\libsodium\randombytes_buf(input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [randombytes.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-151)

  Источник: [randombytes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_74b85365313baa3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L539)

  **Форма вызова [`randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L539):**

  ```lm2
  random\libsodium\randombytes_buf_deterministic(input_buf input_size input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [randombytes.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-160)

  Источник: [randombytes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fc17fa4684b3cc68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L556)

  **Форма вызова [`randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L556):**

  ```lm2
  random\libsodium\randombytes_close()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [randombytes.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-185)

  Источник: [randombytes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b7ffeccd4b7a8b99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L548)

  **Форма вызова [`randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L548):**

  ```lm2
  random\libsodium\randombytes_implementation_name()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [randombytes.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-105)

  Источник: [randombytes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cb11e2acdde2aa59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L572)

  **Форма вызова [`randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L572):**

  ```lm2
  random\libsodium\randombytes_random()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [randombytes.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-112)

  Источник: [randombytes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7bc7907883e6a844).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L564)

  **Форма вызова [`randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L564):**

  ```lm2
  random\libsodium\randombytes_seedbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [randombytes.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-179)

  Источник: [randombytes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f32bb24173b1fc87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L589)

  **Форма вызова [`randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L589):**

  ```lm2
  random\libsodium\randombytes_set_implementation(input_impl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [randombytes.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-98)

  Источник: [randombytes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f6d31744785b325a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L579)

  **Форма вызова [`randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L579):**

  ```lm2
  random\libsodium\randombytes_stir()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [randombytes.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-119)

  Источник: [randombytes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48a83c6137a1c246).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L493)

  **Форма вызова [`randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L493):**

  ```lm2
  random\libsodium\randombytes_uniform(input_upper_bound)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [randombytes.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-128)

  Источник: [randombytes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e4b0ab1000ae1ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

<a id="purpose-state"></a>
## Преобразования состояния

Здесь преобразуется код состояния или выходное слово генератора. Чистое выходное преобразование принимает значение состояния и возвращает число; продвижение генератора выполняют отдельные методы шага.


<a id="family-pcg-mcg-3"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1938)

  **Форма вызова [`pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1938):**

  ```lm2
  random\pcg_c\pcg_mcg_128_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618)

  Источник: [pcg_variants.h:618](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2ea24c83e6ecc7c5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)

- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2023)

  **Форма вызова [`pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2023):**

  ```lm2
  random\pcg_c\pcg_mcg_16_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468)

  Источник: [pcg_variants.h:468](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cf7c92c6cc9c9138).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)

- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2105)

  **Форма вызова [`pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2105):**

  ```lm2
  random\pcg_c\pcg_mcg_32_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516)

  Источник: [pcg_variants.h:516](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d590edc412813fd1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)

- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2214)

  **Форма вызова [`pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2214):**

  ```lm2
  random\pcg_c\pcg_mcg_64_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564)

  Источник: [pcg_variants.h:564](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_af098140c81eb9d2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)

- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2244)

  **Форма вызова [`pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2244):**

  ```lm2
  random\pcg_c\pcg_mcg_8_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421)

  Источник: [pcg_variants.h:421](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f45dd730f271d06a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_mcg_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)

<a id="family-pcg-single-3"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1943)

  **Форма вызова [`pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1943):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601)

  Источник: [pcg_variants.h:601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_271d42e3b592bafb).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)

- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2028)

  **Форма вызова [`pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2028):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456)

  Источник: [pcg_variants.h:456](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0560a6c6972facd6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)

- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2110)

  **Форма вызова [`pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2110):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504)

  Источник: [pcg_variants.h:504](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_40441bda36c931a8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)

- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2219)

  **Форма вызова [`pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2219):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552)

  Источник: [pcg_variants.h:552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9aab5cfec310b5c3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)

- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2251)

  function для развития базового LCG, по одной версии для каждого размера и каждого стиля. Эти function считаются получастными. Редко есть веская причина позвонить им напрямую.

  **Форма вызова [`pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2251):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409)

  Источник: [pcg_variants.h:404](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L404) · [pcg_variants.h:409](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6f62801bec8a7cc0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_oneseq_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)

<a id="family-pcg-common-3"></a>
### PCG: общие преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `state` | Числовое состояние, преобразуемое output-функцией PCG; оно передаётся значением. |
| `value`, `rot` | Битовое слово и число позиций циклического вращения. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1826)

  **Форма вызова [`pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1826):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_128_64(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225)

  Источник: [pcg_variants.h:225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_18c52caf12dae04a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)

- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2578)

  RXS М

  **Форма вызова [`pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2578):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_16_8(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208)

  Источник: [pcg_variants.h:206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L206) · [pcg_variants.h:208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_91cf6ca547688e22).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)

- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2634)

  **Форма вызова [`pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2634):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_32_16(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213)

  Источник: [pcg_variants.h:213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7100709028e7f878).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)

- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2712)

  **Форма вызова [`pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2712):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_64_32(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218)

  Источник: [pcg_variants.h:218](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c37a96102b2e7d45).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)

- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1797)

  **Форма вызова [`pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1797):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196)

  Источник: [pcg_variants.h:196](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_76431fc0c0fa7b9e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_xs_128_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)

- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2552)

  **Форма вызова [`pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2552):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176)

  Источник: [pcg_variants.h:176](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9ededd30c47967fe).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_xs_16_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)

- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2609)

  **Форма вызова [`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2609):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182)

  Источник: [pcg_variants.h:182](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29228789d5154372).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_xs_32_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)

- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2681)

  **Форма вызова [`pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2681):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188)

  Источник: [pcg_variants.h:188](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3bd9cf6d602ee7f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_xs_64_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)

- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2739)

  RXS М XS

  **Форма вызова [`pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2739):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170)

  Источник: [pcg_variants.h:168](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L168) · [pcg_variants.h:170](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cbf4b3b1f4a1a21c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_rxs_m_xs_8_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)

- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1831)

  **Форма вызова [`pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1831):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162)

  Источник: [pcg_variants.h:162](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_626247e930ffe1e3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rr_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)

- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2584)

  XSH RR

  **Форма вызова [`pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2584):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146)

  Источник: [pcg_variants.h:144](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L144) · [pcg_variants.h:146](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8b03f2d50c489aff).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rr_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)

- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2639)

  **Форма вызова [`pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2639):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151)

  Источник: [pcg_variants.h:151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3db0da1708211245).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rr_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)

- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2717)

  **Форма вызова [`pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2717):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156)

  Источник: [pcg_variants.h:156](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_08b3bd63c21be8b8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rr_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)

- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1836)

  **Форма вызова [`pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1836):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138)

  Источник: [pcg_variants.h:138](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_939e7300341cad1b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rs_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)

- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2590)

  XSH RS

  **Форма вызова [`pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2590):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121)

  Источник: [pcg_variants.h:119](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L119) · [pcg_variants.h:121](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_da6e315c62fef63b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rs_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)

- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2644)

  **Форма вызова [`pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2644):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126)

  Источник: [pcg_variants.h:126](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_defddfcd18dc2c4f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rs_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)

- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2722)

  **Форма вызова [`pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2722):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131)

  Источник: [pcg_variants.h:131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_db76e632941d62d6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsh_rs_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)

- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1841)

  **Форма вызова [`pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1841):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243)

  Источник: [pcg_variants.h:243](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e2eb4f9fe839ea5a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsl_rr_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)

- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2728)

  XSL RR (определен только для >= bit 64)

  **Форма вызова [`pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2728):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236)

  Источник: [pcg_variants.h:234](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L234) · [pcg_variants.h:236](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_465cc051c3a7faf9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsl_rr_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)

- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1802)

  **Форма вызова [`pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1802):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264)

  Источник: [pcg_variants.h:264](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_df650bdff5ac8312).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsl_rr_rr_128_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)

- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2687)

  XSL RR RR (определен только для >= bit 64)

  **Форма вызова [`pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2687):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252)

  Источник: [pcg_variants.h:250](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L250) · [pcg_variants.h:252](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_26d668aa85cf7482).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_output_xsl_rr_rr_64_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)

- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L792)

  **Форма вызова [`pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L792):**

  ```lm2
  random\pcg_c\pcg_rotr_128(input_value input_rot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109)

  Источник: [pcg_variants.h:109](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9c57dc7331564dea).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_rotr_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)

- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1705)

  **Форма вызова [`pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1705):**

  ```lm2
  random\pcg_c\pcg_rotr_16(input_value input_rot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76)

  Источник: [pcg_variants.h:76](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_62d6371796764174).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_rotr_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)

- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1717)

  **Форма вызова [`pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1717):**

  ```lm2
  random\pcg_c\pcg_rotr_32(input_value input_rot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86)

  Источник: [pcg_variants.h:86](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4f29a9cd2f2ca546).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_rotr_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)

- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1729)

  **Форма вызова [`pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1729):**

  ```lm2
  random\pcg_c\pcg_rotr_64(input_value input_rot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96)

  Источник: [pcg_variants.h:96](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7249e14e362ba561).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_rotr_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)

- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1742)

  Поворот вспомогательных function.

  **Форма вызова [`pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1742):**

  ```lm2
  random\pcg_c\pcg_rotr_8(input_value input_rot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62)

  Источник: [pcg_variants.h:58](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L58) · [pcg_variants.h:62](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4f1b77aa4f1093d9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_rotr_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)

<a id="example-capi_29228789d5154372"></a>
#### Шаблон вызова: `random\pcg_output_rxs_m_xs_32_32`

Применение 32-битного выходного преобразования RXS-M-XS к состоянию 42.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        uint32_t: state
        return: uint32_t
        run:
            return: random\pcg_output_rxs_m_xs_32_32(state)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `state` | `42` — The uint32_t input state for the output permutation; this function does not mutate a generator. |

Проверка ожидает нативный результат: `2522215345`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-pcg-selected-3"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2303)

  **Форма вызова [`pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2303):**

  ```lm2
  random\pcg_c\pcg_setseq_128_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650)

  Источник: [pcg_variants.h:650](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_386edb8b2808683a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)

- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2340)

  **Форма вызова [`pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2340):**

  ```lm2
  random\pcg_c\pcg_setseq_16_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492)

  Источник: [pcg_variants.h:492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2dbdcb9375b0cf96).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)

- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2377)

  **Форма вызова [`pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2377):**

  ```lm2
  random\pcg_c\pcg_setseq_32_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540)

  Источник: [pcg_variants.h:540](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3c8105777190659a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)

- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2424)

  **Форма вызова [`pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2424):**

  ```lm2
  random\pcg_c\pcg_setseq_64_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588)

  Источник: [pcg_variants.h:588](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e232ab3a1ce16dd6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)

- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2442)

  **Форма вызова [`pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2442):**

  ```lm2
  random\pcg_c\pcg_setseq_8_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444)

  Источник: [pcg_variants.h:444](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ef957a575cb0001c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_setseq_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)

<a id="family-pcg-unique-3"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1948)

  **Форма вызова [`pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1948):**

  ```lm2
  random\pcg_c\pcg_unique_128_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633)

  Источник: [pcg_variants.h:633](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c2fffa71ec2e9b86).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)

- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2033)

  **Форма вызова [`pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2033):**

  ```lm2
  random\pcg_c\pcg_unique_16_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479)

  Источник: [pcg_variants.h:479](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6a256a82f3f2c9d2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)

- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2115)

  **Форма вызова [`pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2115):**

  ```lm2
  random\pcg_c\pcg_unique_32_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527)

  Источник: [pcg_variants.h:527](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3043c8df4332114).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)

- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2224)

  **Форма вызова [`pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2224):**

  ```lm2
  random\pcg_c\pcg_unique_64_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575)

  Источник: [pcg_variants.h:575](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_231b7725c74f1aaf).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)

- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2256)

  **Форма вызова [`pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2256):**

  ```lm2
  random\pcg_c\pcg_unique_8_step_r(input_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432)

  Источник: [pcg_variants.h:432](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_582a1125e29160ce).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Репозиторий: pcg-c: pcg_unique_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)

[Все группы операторов](../operators.ru.md)
