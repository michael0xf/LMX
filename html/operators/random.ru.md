# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `random`.

Для воспроизводимой последовательности подготовьте состояние генератора и начальное значение. Каждый шаг изменяет состояние; операции jump переводят его вперёд на заданный большой интервал. Криптографические байты и последовательности Sobol имеют отдельные интерфейсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L489) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L620) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Sobol | [Справка](../../docs/core_catalog/bindings/base_sobol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sobol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L3248) | Последовательности Соболя и целочисленные операции в пространстве имён коллекции. |
| xoshiro / xoroshiro | [Справка](../../docs/core_catalog/bindings/base_xoshiro.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L3474) | Псевдослучайный генератор с состоянием вызывающего, детерминированным шагом и переходами jump. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L284) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L319) | Память, строки, контейнеры, файлы и системные службы. |
| PCG | [Справка](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L797) | Воспроизводимые генераторы с явным состоянием и преобразованиями выходных значений. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L13) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L217) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L3173)

  Заполняет генератор псевдослучайных чисел.

  **Форма вызова [`SDL_srand`](../../docs/core_catalog/bindings/random.lm2#L3173):**

  ```lm2
  random\sdl\srand(input_seed)
  ```

  <a id="worked-capi_67a88708949a8190"></a>
  **Пример на LMX · `SDL_srand`**

  Посчитаем вызовы `srand` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random\sdl\srand(seed)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Повторное использование начального числа приведет к тому, что SDL_rand() повторит тот же stream чисел 'random'.

  безопасность thread: этот вызов следует вызывать в том же thread, который вызывает SDL_rand().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_rand
  са: SDL_rand_bits
  са: SDL_randf

  </details>

  **Реализация C:** [SDL_random.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-28)

  Источник: [SDL_stdinc.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4284) · [Адаптер LMX: random.lm2:3168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3168) · [SDL_stdinc.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4302) · [Адаптер LMX: random.lm2:3168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3168)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67a88708949a8190).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_srand](https://wiki.libsdl.org/SDL3/SDL_srand) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L446)

  Генерируется из многочисленных источников для создания приличного псевдослучайного начального числа.

  **Форма вызова [`gb_random_init`](../../docs/core_catalog/bindings/random.lm2#L446):**

  ```lm2
  random\gb\random_init(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8851) · [Адаптер LMX: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441)

  Источник: [gb.h:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2135) · [Адаптер LMX: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441) · [gb.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2136) · [Адаптер LMX: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f6763c5bd52734f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2136 (gb: gb_random_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2136) · [Адаптер LMX: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441)

- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L310)

  **Форма вызова [`lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L310):**

  ```lm2
  random\ea_libc\lmx_ea_srand(input_seed)
  ```

  **Реализация C:** [rand.c:90 (srand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-90)

  Источник: [lmx_ea_libc.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-306)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_477788641df03cf1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3510)

  Семена перед первым использованием; SplitMix64 расширяет любое начальное значение 64 до допустимого состояния.

  **Форма вызова [`lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3510):**

  ```lm2
  random\xoshiro\lmx_rng_seed(input_rng input_seed)
  ```

  **Реализация C:** [scientific_rng.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-228)

  Источник: [lmx_rng.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-9) · [Адаптер LMX: random.lm2:3502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3502) · [lmx_rng.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-10) · [Адаптер LMX: random.lm2:3502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_57e95fda36331ea3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2693)

  **Форма вызова [`pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2693):**

  ```lm2
  random\pcg_c\pcg32_srandom(input_seed input_seq)
  ```

  **Реализация C:** [pcg-global-32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-45)

  Источник: [pcg_variants.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2496) · [Адаптер LMX: random.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2688)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5971cc980d84298c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2496 (pcg-c: pcg32_srandom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2496) · [Адаптер LMX: random.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2688)

- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1799)

  **Форма вызова [`pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1799):**

  ```lm2
  random\pcg_c\pcg64_srandom(input_seed input_seq)
  ```

  Источник: [pcg_variants.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2502) · [Адаптер LMX: random.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1794)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f92079e77ad6691a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2502 (pcg-c: pcg64_srandom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2502) · [Адаптер LMX: random.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1794)

- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L869)

  **Форма вызова [`pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L869):**

  ```lm2
  random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

  Источник: [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_485f42077a7dbeab).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:812 (pcg-c: pcg_mcg_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1009)

  **Форма вызова [`pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1009):**

  ```lm2
  random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

  Источник: [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fb07d877f4d21bae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:710 (pcg-c: pcg_mcg_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1191)

  **Форма вызова [`pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1191):**

  ```lm2
  random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

  Источник: [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ddf27cf90bccb526).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:743 (pcg-c: pcg_mcg_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1343)

  **Форма вызова [`pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1343):**

  ```lm2
  random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

  Источник: [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a5e7d24f6efa6373).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:776 (pcg-c: pcg_mcg_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1399)

  **Форма вызова [`pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1399):**

  ```lm2
  random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

  Источник: [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a56651c32f65409a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:678 (pcg-c: pcg_mcg_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L875)

  **Форма вызова [`pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L875):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

  Источник: [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ee8ebedc76a2be7b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:801 (pcg-c: pcg_oneseq_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1015)

  **Форма вызова [`pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1015):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

  Источник: [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_75e3764763cf19fa).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:701 (pcg-c: pcg_oneseq_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1197)

  **Форма вызова [`pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1197):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

  Источник: [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6399f7e6ea7875bd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:734 (pcg-c: pcg_oneseq_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1349)

  **Форма вызова [`pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1349):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

  Источник: [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e769c4bdb43fd285).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:767 (pcg-c: pcg_oneseq_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1407)

  function для заполнения состояния RNG, по одной версии для каждого размера и каждого стиля. В отличие от пошаговых function, эти function могут и должны вызывать обычные пользователи.

  **Форма вызова [`pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1407):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

  Источник: [pcg_variants.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-665) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393) · [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_93920cefc66320a8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:670 (pcg-c: pcg_oneseq_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1453)

  **Форма вызова [`pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1453):**

  ```lm2
  random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [Адаптер LMX: random.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1446)

  Источник: [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [Адаптер LMX: random.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1446)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4345d1718715cb60).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:830 (pcg-c: pcg_setseq_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [Адаптер LMX: random.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1446)

- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1517)

  **Форма вызова [`pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1517):**

  ```lm2
  random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [Адаптер LMX: random.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1510)

  Источник: [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [Адаптер LMX: random.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1510)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9666adc5c84cba8f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:724 (pcg-c: pcg_setseq_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [Адаптер LMX: random.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1510)

- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1599)

  **Форма вызова [`pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1599):**

  ```lm2
  random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [Адаптер LMX: random.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1592)

  Источник: [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [Адаптер LMX: random.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1592)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f18e28abf138b9db).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:757 (pcg-c: pcg_setseq_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [Адаптер LMX: random.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1592)

- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1669)

  **Форма вызова [`pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1669):**

  ```lm2
  random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [Адаптер LMX: random.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1662)

  Источник: [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [Адаптер LMX: random.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1662)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_46c6b8f65765acb1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:790 (pcg-c: pcg_setseq_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [Адаптер LMX: random.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1662)

- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1703)

  **Форма вызова [`pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1703):**

  ```lm2
  random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [Адаптер LMX: random.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1696)

  Источник: [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [Адаптер LMX: random.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1696)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d93c106b0cf1558c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:691 (pcg-c: pcg_setseq_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [Адаптер LMX: random.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1696)

- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L881)

  **Форма вызова [`pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L881):**

  ```lm2
  random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

  Источник: [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f19bad2b739a529).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:819 (pcg-c: pcg_unique_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [Адаптер LMX: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1021)

  **Форма вызова [`pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1021):**

  ```lm2
  random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

  Источник: [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_73398861602c3366).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:715 (pcg-c: pcg_unique_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [Адаптер LMX: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1203)

  **Форма вызова [`pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1203):**

  ```lm2
  random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

  Источник: [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2f9e73c4eb0ba821).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:748 (pcg-c: pcg_unique_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [Адаптер LMX: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1355)

  **Форма вызова [`pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1355):**

  ```lm2
  random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

  Источник: [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2701047ef2719977).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:781 (pcg-c: pcg_unique_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [Адаптер LMX: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1413)

  **Форма вызова [`pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1413):**

  ```lm2
  random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

  Источник: [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_64d9de1ae5a3d874).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:683 (pcg-c: pcg_unique_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [Адаптер LMX: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

<a id="purpose-generation"></a>
## Генерация значений


<a id="family-random-common"></a>
### Генерация чисел и идентификаторов

| Аргументы | Назначение и использование |
| --- | --- |
| `state`, `r`, `rng` | Изменяемое состояние генератора; каждый вызов продолжает его последовательность. |
| `n` | В `SDL_rand`/`SDL_rand_r` верхняя исключённая граница: результат от 0 до n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID для генерации/разбора, выходной текстовый буфер или исходная строка UUID. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L3139)

  Сгенерируйте псевдослучайное число меньше n для положительного n

  **Результат:** случайное значение в диапазоне [0 .. n-1].

  **Форма вызова [`SDL_rand`](../../docs/core_catalog/bindings/random.lm2#L3139):**

  ```lm2
  random\sdl\rand(input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый method быстрее и качественнее, чем `rand() % n`. Шансы составляют примерно 99.9% даже для n = 1 миллиона. Равномерность лучше при меньшем n и намного хуже, когда n увеличивается.

  Пример: для имитации d6 используйте `SDL_rand(6) + 1`. +1 преобразует 0..5  в 1..6

  . Если вы хотите сгенерировать псевдослучайное число в полном диапазоне Sint32, вам следует использовать: (Sint32)SDL_rand_bits()

  Если вам нужен воспроизводимый вывод, обязательно сначала инициализируйте с помощью SDL_srand().

  Нет никаких гарантий относительно качества полученной случайной последовательности, и ее не следует использовать в целях безопасности (криптография, пароли) или там, где на кону стоят деньги (лутбоксы, казино). Существует множество библиотек случайных чисел с различными характеристиками, и вам следует выбрать одну из них, отвечающую любым серьезным потребностям.

  потокобезопасность: все вызовы должны выполняться из одного thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_srand
  са: SDL_randf

  </details>

  **Реализация C:** [SDL_random.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-37)

  Источник: [SDL_stdinc.h:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4304) · [Адаптер LMX: random.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3132) · [SDL_stdinc.h:4336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4336) · [Адаптер LMX: random.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76264f2094f6e424).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand](https://wiki.libsdl.org/SDL3/SDL_rand) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3198)

  Сгенерируйте псевдослучайные bit 32.

  **Результат:** случайное значение в диапазоне [0-SDL_MAX_UINT32].

  **Форма вызова [`SDL_rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3198):**

  ```lm2
  random\sdl\rand_bits()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вероятно, вы захотите использовать SDL_rand(), чтобы получить вместо этого псевдослучайное число.

  Нет никаких гарантий относительно качества полученной случайной последовательности, и ее не следует использовать в целях безопасности (криптография, пароли) или там, где на кону стоят деньги (лутбоксы, казино). Существует множество библиотек случайных чисел с различными характеристиками, и вам следует выбрать одну из них, отвечающую любым серьезным потребностям.

  потокобезопасность: все вызовы должны выполняться из одного thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_rand
  са: SDL_randf
  са: SDL_srand

  </details>

  **Реализация C:** [SDL_random.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-55)

  Источник: [SDL_stdinc.h:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4361) · [Адаптер LMX: random.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3191) · [SDL_stdinc.h:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4382) · [Адаптер LMX: random.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d0eed45122ffbd8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand_bits](https://wiki.libsdl.org/SDL3/SDL_rand_bits) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3220)

  Сгенерируйте псевдослучайные bit 32.

  **Результат:** случайное значение в диапазоне [0-SDL_MAX_UINT32].

  **Форма вызова [`SDL_rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3220):**

  ```lm2
  random\sdl\rand_bits_r(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скорее всего, вы захотите использовать SDL_rand_r(), чтобы получить вместо этого псевдослучайное число.

  Нет никаких гарантий относительно качества полученной случайной последовательности, и ее не следует использовать в целях безопасности (криптография, пароли) или там, где на кону стоят деньги (лутбоксы, казино). Существует множество библиотек случайных чисел с различными характеристиками, и вам следует выбрать одну из них, отвечающую любым серьезным потребностям.

  thread-safe: эта function является thread-safe, пока pointer состояния не используется совместно между thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_rand_r
  са: SDL_randf_r

  </details>

  **Реализация C:** [SDL_random.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-64)

  Источник: [SDL_stdinc.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4446) · [Адаптер LMX: random.lm2:3213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3213) · [SDL_stdinc.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4469) · [Адаптер LMX: random.lm2:3213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8fb16c0c8b340b66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand_bits_r](https://wiki.libsdl.org/SDL3/SDL_rand_bits_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L3187)

  Сгенерируйте псевдослучайное число меньше n для положительного n

  **Результат:** случайное значение в диапазоне [0 .. n-1].

  **Форма вызова [`SDL_rand_r`](../../docs/core_catalog/bindings/random.lm2#L3187):**

  ```lm2
  random\sdl\rand_r(input_state input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый method быстрее и качественнее, чем `rand() % n`. Шансы составляют примерно 99.9% даже для n = 1 миллиона. Равномерность лучше при меньшем n и намного хуже при увеличении n.

  Пример: для имитации d6 используйте `SDL_rand_r(state, 6) + 1`. +1 преобразует 0..5  в 1..6

  . Если вы хотите сгенерировать псевдослучайное число в полном диапазоне Sint32, вам следует использовать: (Sint32)SDL_rand_bits_r(state)

  Нет никаких гарантий относительно качества полученной случайной последовательности, и ее не следует использовать в целях безопасности (криптография, пароли) или там, где на кону стоят деньги (лутбоксы, казино). Существует множество библиотек случайных чисел с различными характеристиками, и вам следует выбрать одну из них, отвечающую любым серьезным потребностям.

  thread-safe: эта function является thread-safe, пока pointer состояния не используется совместно между thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_rand
  са: SDL_rand_bits_r
  са: SDL_randf_r

  </details>

  **Реализация C:** [SDL_random.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-91)

  Источник: [SDL_stdinc.h:4384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4384) · [Адаптер LMX: random.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3178) · [SDL_stdinc.h:4417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4417) · [Адаптер LMX: random.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_544f262ba894999e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_rand_r](https://wiki.libsdl.org/SDL3/SDL_rand_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L265)

  Отформатируйте UUID в string, следуя стандартному format.

  **Форма вызова [`apr_uuid_format`](../../docs/core_catalog/bindings/random.lm2#L265):**

  ```lm2
  random\apr_util\uuid_format(input_buffer input_uuid)
  ```

  **Реализация C:** [uuid.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-25)

  Источник: [apr_uuid.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-55) · [Адаптер LMX: random.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-257) · [apr_uuid.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-257)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fbe994e41d96a8ff).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L275)

  Создайте и верните (новый) UUID.

  **Форма вызова [`apr_uuid_get`](../../docs/core_catalog/bindings/random.lm2#L275):**

  ```lm2
  random\apr_util\uuid_get(input_uuid)
  ```

  **Реализация C:** [getuuid.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=ru#line-175)

  Источник: [apr_uuid.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-49) · [Адаптер LMX: random.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-270) · [apr_uuid.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-53) · [Адаптер LMX: random.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_87c7ce6e046291dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L252)

  Разобрать string стандартного format в UUID.

  **Форма вызова [`apr_uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L252):**

  ```lm2
  random\apr_util\uuid_parse(input_uuid input_uuid_str)
  ```

  **Реализация C:** [uuid.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-94)

  Источник: [apr_uuid.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-64) · [Адаптер LMX: random.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-244) · [apr_uuid.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-69) · [Адаптер LMX: random.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_34b97f96923644e7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L414)

  **Форма вызова [`gb_random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L414):**

  ```lm2
  random\gb\random_gen_isize(input_r)
  ```

  <a id="worked-capi_bb1d9da401702747"></a>
  **Пример на LMX · `gb_random_gen_isize`**

  Соберём входные данные для `random_gen_isize` в одном описании метода.

  ```lm2
  ReadRandomGenIsize:
      @random\gb\gbRandom: r
      return: random\gb\isize
      run:
          return: random\gb\random_gen_isize(r)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:8906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8906) · [Адаптер LMX: random.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-409)

  Источник: [gb.h:2140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2140) · [Адаптер LMX: random.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-409)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_bb1d9da401702747).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2140 (gb: gb_random_gen_isize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2140) · [Адаптер LMX: random.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-409)

- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L423)

  **Форма вызова [`gb_random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L423):**

  ```lm2
  random\gb\random_gen_u32(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8875) · [Адаптер LMX: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

  Источник: [gb.h:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2137) · [Адаптер LMX: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1540cbcf7135fecc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2137 (gb: gb_random_gen_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2137) · [Адаптер LMX: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L428)

  **Форма вызова [`gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L428):**

  ```lm2
  random\gb\random_gen_u32_unique(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8890) · [Адаптер LMX: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

  Источник: [gb.h:2138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2138) · [Адаптер LMX: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dabe801b69efbeef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2138 (gb: gb_random_gen_u32_unique)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2138) · [Адаптер LMX: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L437)

  **Форма вызова [`gb_random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L437):**

  ```lm2
  random\gb\random_gen_u64(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8901) · [Адаптер LMX: random.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-432)

  Источник: [gb.h:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2139) · [Адаптер LMX: random.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-432)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_078870cb0b0e5d2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2139 (gb: gb_random_gen_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2139) · [Адаптер LMX: random.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-432)

- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L291)

  **Форма вызова [`lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L291):**

  ```lm2
  random\ea_libc\lmx_ea_rand()
  ```

  **Реализация C:** [rand.c:85 (rand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-85)

  Источник: [lmx_ea_libc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-74) · [Адаптер LMX: random.lm2:286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_8a0f7e5dfb168d21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L301)

  **Форма вызова [`lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L301):**

  ```lm2
  random\ea_libc\lmx_ea_rand_r(input_state)
  ```

  **Реализация C:** [rand.c:76 (rand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-76)

  Источник: [lmx_ea_libc.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-75) · [Адаптер LMX: random.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-296)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7f214dd7071225bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3554)

  **Форма вызова [`lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3554):**

  ```lm2
  random\xoshiro\lmx_rng_next(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-38)

  Источник: [lmx_rng.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-11) · [Адаптер LMX: random.lm2:3548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_7976a554554eb93e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

<a id="example-capi_7976a554554eb93e"></a>
#### Пример на LMX · `lmx_rng_next`

Подготовим генератор xoshiro с четырьмя словами состояния `[1, 2, 3, 4]`. Запросим первое число.

```lm2
FirstDraw:
    @random\xoshiro\lmx_rng: generator
    return: uint64_t
    run:
        return: random\xoshiro\lmx_rng_next(generator)
```

Получим 11520. Вызов меняет состояние, поэтому для повторения последовательности нужно заново установить все четыре слова.

[`lmx_rng_next`](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_7976a554554eb93e) · [Исходные данные](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L67)

**Практические примеры**

- [Повторение случайных координат](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#scenario-more_science_repeatable_uniform)

<a id="family-pcg-common"></a>
### PCG: общие преобразования

Аргументов нет: `pcg32_random` и `pcg64_random` возвращают следующее 32- или 64-битное число общего генератора и продвигают его состояние.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1761)

  **Форма вызова [`pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1761):**

  ```lm2
  random\pcg_c\pcg32_random()
  ```

  <a id="worked-capi_6cacf3f78955b313"></a>
  **Пример на LMX · `pcg32_random`**

  Сверим ответ `pcg32_random` с контрольным значением `expected` того же типа.

  ```lm2
  uint32_t: observed := random\pcg_c\pcg32_random()
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcg-global-32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-35)

  Источник: [pcg_variants.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2494) · [Адаптер LMX: random.lm2:1756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1756)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6cacf3f78955b313).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2494 (pcg-c: pcg32_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2494) · [Адаптер LMX: random.lm2:1756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1756)

- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1769)

  **Форма вызова [`pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1769):**

  ```lm2
  random\pcg_c\pcg64_random()
  ```

  Источник: [pcg_variants.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2500) · [Адаптер LMX: random.lm2:1764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1764)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8a8c907238750d0e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2500 (pcg-c: pcg64_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2500) · [Адаптер LMX: random.lm2:1764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1764)

<a id="family-pcg-mcg"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1883)

  **Форма вызова [`pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1883):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_77d9402eeed530c2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2061 (pcg-c: pcg_mcg_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1888)

  **Форма вызова [`pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1888):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0aa19787a855ab51).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1472 (pcg-c: pcg_mcg_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1893)

  **Форма вызова [`pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1893):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2d7001d0e0bceea0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1161 (pcg-c: pcg_mcg_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1898)

  **Форма вызова [`pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1898):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0898f8b101e7f21f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2225 (pcg-c: pcg_mcg_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1980)

  **Форма вызова [`pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1980):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_4a0d30f716c037cc"></a>
  **Пример на LMX · `pcg_mcg_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_mcg_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4a0d30f716c037cc).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2006 (pcg-c: pcg_mcg_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1985)

  **Форма вызова [`pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1985):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_abea6e4544cb03d8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1417 (pcg-c: pcg_mcg_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1990)

  **Форма вызова [`pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1990):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_533d0776b7e6f1a2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1106 (pcg-c: pcg_mcg_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2051)

  **Форма вызова [`pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2051):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0ca0c5a6a34aeb81).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2024 (pcg-c: pcg_mcg_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2056)

  **Форма вызова [`pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2056):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_277c72e356ecdca0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1435 (pcg-c: pcg_mcg_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2061)

  **Форма вызова [`pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2061):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8e0a5d2e735bb2ae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1124 (pcg-c: pcg_mcg_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2133)

  **Форма вызова [`pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2133):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4eabf1e7d5578f80).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2042 (pcg-c: pcg_mcg_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2138)

  **Форма вызова [`pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2138):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0af115dece32ab23).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1453 (pcg-c: pcg_mcg_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2143)

  **Форма вызова [`pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2143):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c16a08d7e41b3471).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1142 (pcg-c: pcg_mcg_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2148)

  **Форма вызова [`pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2148):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2848bb94cae716e0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2206 (pcg-c: pcg_mcg_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

<a id="family-pcg-single"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1903)

  **Форма вызова [`pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1903):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f2900f5154f6f48d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1831 (pcg-c: pcg_oneseq_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1859)

  **Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1859):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  Источник: [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9e567e940e19edf3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1572 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1908)

  **Форма вызова [`pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1908):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b6bec9dc7cf062b1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1238 (pcg-c: pcg_oneseq_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1913)

  **Форма вызова [`pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1913):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2fb1a8894ec065ae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:927 (pcg-c: pcg_oneseq_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1918)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1918):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fde3e0f255b24e15).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2102 (pcg-c: pcg_oneseq_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1864)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1864):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  Источник: [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_de869eca00a8218c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2267 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1996)

  function генерации для RXS M

  **Форма вызова [`pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1996):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_501cd816b56f49a3"></a>
  **Пример на LMX · `pcg_oneseq_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_oneseq_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1774) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975) · [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_501cd816b56f49a3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1776 (pcg-c: pcg_oneseq_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1966)

  **Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1966):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [Адаптер LMX: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

  Источник: [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [Адаптер LMX: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_69c1e0ffad3a33d4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1514 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [Адаптер LMX: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2002)

  function генерации для XSH RR

  **Форма вызова [`pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2002):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1181) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975) · [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2c3feb7e0607a66a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1183 (pcg-c: pcg_oneseq_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008)

  function генерации для XSH RS

  **Форма вызова [`pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-870) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975) · [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fd3bdc617da22ae2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:872 (pcg-c: pcg_oneseq_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2066)

  **Форма вызова [`pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2066):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bde30eabd2d27980).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1794 (pcg-c: pcg_oneseq_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2100)

  **Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2100):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [Адаптер LMX: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

  Источник: [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [Адаптер LMX: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_71be1db371407af7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1533 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [Адаптер LMX: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2071)

  **Форма вызова [`pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2071):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ecbe551e0259cbd6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1201 (pcg-c: pcg_oneseq_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2076)

  **Форма вызова [`pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2076):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_764b87aac1d83311).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:890 (pcg-c: pcg_oneseq_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2153)

  **Форма вызова [`pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2153):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9847527ac1a0e84e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1812 (pcg-c: pcg_oneseq_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2198)

  **Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2198):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  Источник: [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ea996d9a1817be5d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1552 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2158)

  **Форма вызова [`pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2158):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a77e639a6f13317a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1219 (pcg-c: pcg_oneseq_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2163)

  **Форма вызова [`pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2163):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0da45422c6fc092c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:908 (pcg-c: pcg_oneseq_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2169)

  function генерации для XSL RR ( определены только для type "large")

  **Форма вызова [`pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2169):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2081) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128) · [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f87796dc209ed7c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2083 (pcg-c: pcg_oneseq_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2204)

  function генерации для XSL RR RR ( определены только для type "large")

  **Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2204):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  Источник: [pcg_variants.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2245) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193) · [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_77a2737c374e2d80).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2247 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2244)

  function генерации для RXS M XS (нет версий MCG, поскольку они не имеют смысла, если вы хотите использовать все состояние)

  **Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2244):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [Адаптер LMX: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237)

  Источник: [pcg_variants.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1492) · [Адаптер LMX: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237) · [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [Адаптер LMX: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b2c1e9fde94e9d79).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1496 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [Адаптер LMX: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237)

<a id="family-pcg-selected"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2288)

  **Форма вызова [`pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2288):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  Источник: [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e3ad047327b06f9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1985 (pcg-c: pcg_setseq_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2274)

  **Форма вызова [`pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2274):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [Адаптер LMX: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

  Источник: [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [Адаптер LMX: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d6593826ea017c60).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1753 (pcg-c: pcg_setseq_128_rxs_m_xs_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [Адаптер LMX: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2293)

  **Форма вызова [`pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2293):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  Источник: [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d9da785e03a8d3d0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1396 (pcg-c: pcg_setseq_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2298)

  **Форма вызова [`pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2298):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  Источник: [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7bb626169480575f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1085 (pcg-c: pcg_setseq_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2303)

  **Форма вызова [`pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2303):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  Источник: [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c7a03c1ec5b081a6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2185 (pcg-c: pcg_setseq_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [Адаптер LMX: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2279)

  **Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2279):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [Адаптер LMX: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

  Источник: [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [Адаптер LMX: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1ce9daa6b8d090b5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2351 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [Адаптер LMX: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2330)

  **Форма вызова [`pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2330):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_db8d67e833c630e5"></a>
  **Пример на LMX · `pcg_setseq_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_setseq_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

  Источник: [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_db8d67e833c630e5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1926 (pcg-c: pcg_setseq_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2321)

  **Форма вызова [`pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2321):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [Адаптер LMX: random.lm2:2316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2316)

  Источник: [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [Адаптер LMX: random.lm2:2316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2316)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9917aa21848abd92).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1692 (pcg-c: pcg_setseq_16_rxs_m_xs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [Адаптер LMX: random.lm2:2316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2316)

- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2335)

  **Форма вызова [`pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2335):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

  Источник: [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_36c6e3955e48cd84).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1335 (pcg-c: pcg_setseq_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2340)

  **Форма вызова [`pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2340):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

  Источник: [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_828aa695ecd56059).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1024 (pcg-c: pcg_setseq_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [Адаптер LMX: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2358)

  **Форма вызова [`pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2358):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

  Источник: [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1aae5abebec41f39).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1945 (pcg-c: pcg_setseq_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2377)

  **Форма вызова [`pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2377):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [Адаптер LMX: random.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2372)

  Источник: [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [Адаптер LMX: random.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2372)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f8b5b23420d6496a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1712 (pcg-c: pcg_setseq_32_rxs_m_xs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [Адаптер LMX: random.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2372)

- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2363)

  **Форма вызова [`pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2363):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

  Источник: [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_be263e99412a18e7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1355 (pcg-c: pcg_setseq_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2368)

  **Форма вызова [`pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2368):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

  Источник: [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9758ef78d9119c61).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1044 (pcg-c: pcg_setseq_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [Адаптер LMX: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2395)

  **Форма вызова [`pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2395):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  Источник: [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e892625cefd4c06).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1964 (pcg-c: pcg_setseq_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2419)

  **Форма вызова [`pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2419):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [Адаптер LMX: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

  Источник: [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [Адаптер LMX: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f124a7d240347c6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1732 (pcg-c: pcg_setseq_64_rxs_m_xs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [Адаптер LMX: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2400)

  **Форма вызова [`pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2400):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  Источник: [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f3ece29f5af3379).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1375 (pcg-c: pcg_setseq_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  <a id="scenario-pcg-repeatable-sequence"></a>
  **Воспроизводимая случайная последовательность**

  Два генератора PCG получают одинаковое начальное состояние 42 и номер последовательности 54. Получим по шесть 32-битных чисел от каждого и проверим совпадение. Отдельно сверим первые два числа с фиксированными эталонами.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  PcgRepeatableSequence:
      return: int
      run:
          random\pcg_c\struct_pcg_state_setseq_64: first second
          [6]uint32_t: sequence
          random\pcg_setseq_64_srandom_r(@first 42 54)
          random\pcg_setseq_64_srandom_r(@second 42 54)
          int: i := 0
          while: i < 6
              sequence[i] := random\pcg_setseq_64_xsh_rr_32_random_r(@first)
              Standard\assert(sequence[i] = random\pcg_setseq_64_xsh_rr_32_random_r(@second))
              i := i + 1
          Standard\assert(sequence[0] = 2707161783)
          Standard\assert(sequence[1] = 2068313097)
          Standard\puts("repeatable prefix = 2707161783, 2068313097")
          return: 0
  ```

  Оба генератора выдают одну последовательность, начинающуюся с 2 707 161 783 и 2 068 313 097. Сохранённая пара начальных параметров позволяет повторить случайный эксперимент.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.lm3&lang=ru&ref=main#line-1)

- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2405)

  **Форма вызова [`pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2405):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  Источник: [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_42ab6e6f1c355ff0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1064 (pcg-c: pcg_setseq_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2410)

  **Форма вызова [`pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2410):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  Источник: [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29ca632a6853e939).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2164 (pcg-c: pcg_setseq_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [Адаптер LMX: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2424)

  **Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2424):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [Адаптер LMX: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

  Источник: [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [Адаптер LMX: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_598626ceda32126a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2330 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [Адаптер LMX: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2442)

  **Форма вызова [`pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2442):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [Адаптер LMX: random.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2437)

  Источник: [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [Адаптер LMX: random.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2437)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8e1987c97a9fcb15).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1672 (pcg-c: pcg_setseq_8_rxs_m_xs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [Адаптер LMX: random.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2437)

<a id="family-pcg-unique"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923)

  **Форма вызова [`pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ace26f722be6be78).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1906 (pcg-c: pcg_unique_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1869)

  **Форма вызова [`pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1869):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  Источник: [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_687725c376c067dd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1651 (pcg-c: pcg_unique_128_rxs_m_xs_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928)

  **Форма вызова [`pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a2a3164ab737df18).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1314 (pcg-c: pcg_unique_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1933)

  **Форма вызова [`pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1933):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_343d22021f071ed6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1003 (pcg-c: pcg_unique_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1938)

  **Форма вызова [`pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1938):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  Источник: [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_21f5ebf28e82bc49).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2142 (pcg-c: pcg_unique_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1874)

  **Форма вызова [`pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1874):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  Источник: [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41b45c27e0f3708b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2308 (pcg-c: pcg_unique_128_xsl_rr_rr_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [Адаптер LMX: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2013)

  **Форма вызова [`pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2013):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_0fb0e028e13e6874"></a>
  **Пример на LMX · `pcg_unique_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_unique_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_unique_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0fb0e028e13e6874).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1851 (pcg-c: pcg_unique_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1971)

  **Форма вызова [`pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1971):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [Адаптер LMX: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

  Источник: [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [Адаптер LMX: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7fd1b4c759f962f3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1593 (pcg-c: pcg_unique_16_rxs_m_xs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [Адаптер LMX: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018)

  **Форма вызова [`pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41925012425037b2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1259 (pcg-c: pcg_unique_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023)

  **Форма вызова [`pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  Источник: [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b253331a369dae01).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:948 (pcg-c: pcg_unique_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [Адаптер LMX: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2081)

  **Форма вызова [`pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2081):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5ffe36aabe0f37a9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1869 (pcg-c: pcg_unique_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2105)

  **Форма вызова [`pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2105):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [Адаптер LMX: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

  Источник: [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [Адаптер LMX: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_200e15fa28cc0978).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1612 (pcg-c: pcg_unique_32_rxs_m_xs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [Адаптер LMX: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2086)

  **Форма вызова [`pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2086):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c754f0c1421617b6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1277 (pcg-c: pcg_unique_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2091)

  **Форма вызова [`pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2091):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  Источник: [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0003c362653ff32c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:966 (pcg-c: pcg_unique_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [Адаптер LMX: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2174)

  **Форма вызова [`pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2174):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a0e836d96266bb17).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1887 (pcg-c: pcg_unique_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2209)

  **Форма вызова [`pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2209):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  Источник: [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2ed62443c2af5792).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1631 (pcg-c: pcg_unique_64_rxs_m_xs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2179)

  **Форма вызова [`pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2179):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f6085746025dfd64).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1295 (pcg-c: pcg_unique_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2184)

  **Форма вызова [`pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2184):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_dfb0c29775d6ec81).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:984 (pcg-c: pcg_unique_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2189)

  **Форма вызова [`pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2189):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  Источник: [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_492c61ae407faf76).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2123 (pcg-c: pcg_unique_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [Адаптер LMX: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2214)

  **Форма вызова [`pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2214):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  Источник: [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3e9c4cccb29354b5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2288 (pcg-c: pcg_unique_64_xsl_rr_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [Адаптер LMX: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

Генератор ограниченного диапазона принимает его границу или параметры распределения. Выберите этот интерфейс, когда результат должен удовлетворять заданному диапазону.


<a id="family-random-bounded"></a>
### Значения в заданном диапазоне

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `rng`, `state` | Изменяемое состояние генератора; формы без аргумента используют общее состояние. |
| `lower_inc`, `higher_inc` | Нижняя и верхняя границы `gb_random_range_*`. Формы uniform/SDL_randf возвращают число в [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L3208)

  Сгенерируйте однородное псевдослучайное число с плавающей запятой меньше 1.0.

  **Результат:** случайное значение в диапазоне [0.0, 1.0).

  **Форма вызова [`SDL_randf`](../../docs/core_catalog/bindings/random.lm2#L3208):**

  ```lm2
  random\sdl\randf()
  ```

  <a id="worked-capi_fa146755d939bb57"></a>
  **Пример на LMX · `SDL_randf`**

  Измерим отклонение результата `randf` от опорного значения `reference`.

  ```lm2
  float: observed := random\sdl\randf(), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вам нужен воспроизводимый вывод, обязательно сначала инициализируйте с помощью SDL_srand().

  Нет никаких гарантий относительно качества полученной случайной последовательности, и ее не следует использовать в целях безопасности (криптография, пароли) или там, где на кону стоят деньги (лутбоксы, казино). Существует множество библиотек случайных чисел с различными характеристиками, и вам следует выбрать одну из них, отвечающую любым серьезным потребностям.

  потокобезопасность: все вызовы должны выполняться из одного thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_srand
  са: SDL_rand

  </details>

  **Реализация C:** [SDL_random.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-46)

  Источник: [SDL_stdinc.h:4338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4338) · [Адаптер LMX: random.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3201) · [SDL_stdinc.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4359) · [Адаптер LMX: random.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa146755d939bb57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_randf](https://wiki.libsdl.org/SDL3/SDL_randf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L3231)

  Сгенерируйте однородное псевдослучайное число с плавающей запятой меньше 1.0.

  **Результат:** случайное значение в диапазоне [0.0, 1.0).

  **Форма вызова [`SDL_randf_r`](../../docs/core_catalog/bindings/random.lm2#L3231):**

  ```lm2
  random\sdl\randf_r(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вам нужен воспроизводимый вывод, обязательно сначала инициализируйте с помощью SDL_srand().

  Нет никаких гарантий относительно качества полученной случайной последовательности, и ее не следует использовать в целях безопасности (криптография, пароли) или там, где на кону стоят деньги (лутбоксы, казино). Существует множество библиотек случайных чисел с различными характеристиками, и вам следует выбрать одну из них, отвечающую любым серьезным потребностям.

  thread-safe: эта function является thread-safe, пока pointer состояния не используется совместно между thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_rand_bits_r
  са: SDL_rand_r
  са: SDL_randf

  </details>

  **Реализация C:** [SDL_random.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=ru#line-110)

  Источник: [SDL_stdinc.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4419) · [Адаптер LMX: random.lm2:3224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3224) · [SDL_stdinc.h:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4444) · [Адаптер LMX: random.lm2:3224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7795d9c5525cde1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_randf_r](https://wiki.libsdl.org/SDL3/SDL_randf_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3537)

  Включено по умолчанию в полной математической цели. При этом используются текущие разрешающие реализации, выбранные вместо GPL Cubature.

  **Форма вызова [`c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3537):**

  ```lm2
  random\xoshiro\c99_gsl_rng_uniform(input_rng)
  ```

  **Реализация в заголовке:** [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34) · [Адаптер LMX: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3529)

  Источник: [c99_gsl.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-27) · [Адаптер LMX: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3529) · [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34) · [Адаптер LMX: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3529)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_f2f92e1e72142ad3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L378)

  **Форма вызова [`gb_random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L378):**

  ```lm2
  random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
  ```

  **Реализация в заголовке:** [gb.h:8959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8959) · [Адаптер LMX: random.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-370)

  Источник: [gb.h:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2143) · [Адаптер LMX: random.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-370)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ccf0940d17054247).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2143 (gb: gb_random_range_f64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2143) · [Адаптер LMX: random.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-370)

- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L391)

  **Форма вызова [`gb_random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L391):**

  ```lm2
  random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
  ```

  **Реализация в заголовке:** [gb.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8914) · [Адаптер LMX: random.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-383)

  Источник: [gb.h:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2141) · [Адаптер LMX: random.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-383)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_278c8e3b0a9f02d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2141 (gb: gb_random_range_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2141) · [Адаптер LMX: random.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-383)

- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L404)

  **Форма вызова [`gb_random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L404):**

  ```lm2
  random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
  ```

  **Реализация в заголовке:** [gb.h:8923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8923) · [Адаптер LMX: random.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-396)

  Источник: [gb.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_532176c5187f581a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2142 (gb: gb_random_range_isize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-396)

- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3544)

  Равномерный двоичный double в [0, 1),  с использованием старших bit 53.

  **Форма вызова [`lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3544):**

  ```lm2
  random\xoshiro\lmx_rng_uniform(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-232)

  Источник: [lmx_rng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-16) · [Адаптер LMX: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3529) · [lmx_rng.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-17) · [Адаптер LMX: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3529)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_134ad63c085e06c4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

  <a id="scenario-more_science_repeatable_uniform"></a>
  **Повторение случайных координат**

  Два генератора xoshiro256** получат одно и то же зерно 2026. Сравним восемь равномерных координат в полуинтервале [0,1).

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  RepeatableUniform:
      return: int
      run:
          random\xoshiro\lmx_rng: a b
          random\lmx_rng_seed(@a 2026)
          random\lmx_rng_seed(@b 2026)
          double: first := 0
          int: i := 0
          while: i < 8
              double:
                  x := random\lmx_rng_uniform(@a)
                  y := random\lmx_rng_uniform(@b)
              Standard\assert(x = y && x >= 0 && x < 1)
              if: i = 0
                  first := x
              i := i + 1
          Standard\assert(first = 0.5737315027932676)
          Standard\puts("8 uniform coordinates reproduced in [0,1)")
          return: 0
  ```

  Все восемь пар совпадают и остаются в заданных границах. Первый отсчёт дополнительно сверяется с эталоном 0.5737315027932676; одинаковое зерно воспроизводит весь набор.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.lm3&lang=ru&ref=main#line-1)

<a id="family-pcg-common-2"></a>
### PCG: общие преобразования

**Аргументы:** `bound` — Положительная верхняя граница: результат принадлежит [0, bound). Используется общее состояние PCG.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2625)

  **Форма вызова [`pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2625):**

  ```lm2
  random\pcg_c\pcg32_boundedrand(input_bound)
  ```

  <a id="worked-capi_e504df620dea81e7"></a>
  **Пример на LMX · `pcg32_boundedrand`**

  Получим номер грани игрального кубика.

  ```lm2
  uint32_t: sides := 6, face := random\pcg_c\pcg32_boundedrand(sides) + 1
  ```

  Вызов даёт число от 0 до 5. После прибавления единицы доступны грани 1–6.

  **Реализация C:** [pcg-global-32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-40)

  Источник: [pcg_variants.h:2495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2495) · [Адаптер LMX: random.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2620)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e504df620dea81e7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2495 (pcg-c: pcg32_boundedrand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2495) · [Адаптер LMX: random.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2620)

- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2676)

  **Форма вызова [`pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2676):**

  ```lm2
  random\pcg_c\pcg64_boundedrand(input_bound)
  ```

  Источник: [pcg_variants.h:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2501) · [Адаптер LMX: random.lm2:2671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2671)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ee018d3b2a88ffb2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2501 (pcg-c: pcg64_boundedrand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2501) · [Адаптер LMX: random.lm2:2671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2671)

<a id="family-pcg-mcg-2"></a>
### PCG: мультипликативный генератор

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L893)

  **Форма вызова [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L893):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4e620ae50ec0a2a3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2069 (pcg-c: pcg_mcg_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L899)

  **Форма вызова [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L899):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e011c8c5d78fca7c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1480 (pcg-c: pcg_mcg_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L905)

  **Форма вызова [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L905):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_481a05759909255e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1169 (pcg-c: pcg_mcg_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L911)

  **Форма вызова [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L911):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a09850d8391e1f73).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2233 (pcg-c: pcg_mcg_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1033)

  **Форма вызова [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1033):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_384b5e895951fe18"></a>
  **Пример на LMX · `pcg_mcg_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_mcg_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_384b5e895951fe18).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2013 (pcg-c: pcg_mcg_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1039)

  **Форма вызова [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1039):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_58a5d7e9a6f8b73b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1424 (pcg-c: pcg_mcg_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1045)

  **Форма вызова [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1045):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1253f0c848c86fef).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1113 (pcg-c: pcg_mcg_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1093)

  **Форма вызова [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1093):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c2232d81c13ec2d6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2031 (pcg-c: pcg_mcg_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1099)

  **Форма вызова [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1099):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f2a5d2e6d270736a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1442 (pcg-c: pcg_mcg_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1105)

  **Форма вызова [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1105):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_87bc803d70e66f80).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1131 (pcg-c: pcg_mcg_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1215)

  **Форма вызова [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1215):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bb976145bbab438d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2049 (pcg-c: pcg_mcg_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1221)

  **Форма вызова [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1221):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_71d47cccf9a07b6f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1460 (pcg-c: pcg_mcg_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1227)

  **Форма вызова [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1227):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f11aa83b64a612f3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1149 (pcg-c: pcg_mcg_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1233)

  **Форма вызова [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1233):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_eff099859e59ff83).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2213 (pcg-c: pcg_mcg_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

<a id="family-pcg-single-2"></a>
### PCG: общий параметр потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L917)

  **Форма вызова [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L917):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4b06a58d11c610b5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1839 (pcg-c: pcg_oneseq_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L819)

  **Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L819):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  Источник: [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d1e139d4cafa5abb).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1581 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L923)

  **Форма вызова [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L923):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41828eb97a01a35d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1247 (pcg-c: pcg_oneseq_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L929)

  **Форма вызова [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L929):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9e4a0170375de54b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:936 (pcg-c: pcg_oneseq_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L935)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L935):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_39f119b0afdb77f5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2111 (pcg-c: pcg_oneseq_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L825)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L825):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  Источник: [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3ca2055211e8cd1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2276 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1051)

  **Форма вызова [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1051):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_97bfb1fd1d0e92c1"></a>
  **Пример на LMX · `pcg_oneseq_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_oneseq_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_97bfb1fd1d0e92c1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1783 (pcg-c: pcg_oneseq_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L971)

  **Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L971):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [Адаптер LMX: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

  Источник: [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [Адаптер LMX: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_98df24e0a4a0672a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1522 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [Адаптер LMX: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1057)

  **Форма вызова [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1057):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4edc5709be983b83).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1190 (pcg-c: pcg_oneseq_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1063)

  **Форма вызова [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1063):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_34f7bac947f1ce0b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:879 (pcg-c: pcg_oneseq_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1111)

  **Форма вызова [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1111):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_caf983b07d91275e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1801 (pcg-c: pcg_oneseq_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1153)

  **Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1153):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [Адаптер LMX: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

  Источник: [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [Адаптер LMX: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_06cb0d49ee1593be).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1541 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [Адаптер LMX: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1117)

  **Форма вызова [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1117):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1ddc73ea577e45cc).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1208 (pcg-c: pcg_oneseq_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1123)

  **Форма вызова [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1123):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3f367bcec7a5febd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:897 (pcg-c: pcg_oneseq_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1239)

  **Форма вызова [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1239):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_94c4431a0cbfb22a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1819 (pcg-c: pcg_oneseq_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1293)

  **Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1293):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  Источник: [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_976f47f7cd46e142).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1560 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1245)

  **Форма вызова [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1245):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a02c6db75b7a7d7d).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1226 (pcg-c: pcg_oneseq_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1251)

  **Форма вызова [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1251):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cdb85f61eb9afb9b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:915 (pcg-c: pcg_oneseq_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1257)

  **Форма вызова [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1257):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8f02453f3820eabd).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2090 (pcg-c: pcg_oneseq_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1299)

  **Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1299):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  Источник: [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_90e6cf3d9c7d4335).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2255 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1367)

  **Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1367):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [Адаптер LMX: random.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1360)

  Источник: [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [Адаптер LMX: random.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1360)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b9573cac2996157a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1503 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [Адаптер LMX: random.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1360)

<a id="family-pcg-selected-2"></a>
### PCG: выбор потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1465)

  **Форма вызова [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1465):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  Источник: [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1074f7f1a48f2ea6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1994 (pcg-c: pcg_setseq_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1425)

  **Форма вызова [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1425):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [Адаптер LMX: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

  Источник: [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [Адаптер LMX: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_36fe166bf0766b61).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1762 (pcg-c: pcg_setseq_128_rxs_m_xs_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [Адаптер LMX: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1471)

  **Форма вызова [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1471):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  Источник: [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_44af70dac4e90a67).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1405 (pcg-c: pcg_setseq_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1477)

  **Форма вызова [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1477):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  Источник: [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7310bb1a8058bac8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1094 (pcg-c: pcg_setseq_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1483)

  **Форма вызова [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1483):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  Источник: [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c58a2a71bd63f583).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2194 (pcg-c: pcg_setseq_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [Адаптер LMX: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1431)

  **Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1431):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [Адаптер LMX: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

  Источник: [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [Адаптер LMX: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a7f1ebc8b6bea40a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2360 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [Адаптер LMX: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1529)

  **Форма вызова [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1529):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_0f74905c382ddc8b"></a>
  **Пример на LMX · `pcg_setseq_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_setseq_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

  Источник: [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f74905c382ddc8b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1934 (pcg-c: pcg_setseq_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1495)

  **Форма вызова [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1495):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [Адаптер LMX: random.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1488)

  Источник: [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [Адаптер LMX: random.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1488)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3cc90009c1248fae).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1700 (pcg-c: pcg_setseq_16_rxs_m_xs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [Адаптер LMX: random.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1488)

- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1535)

  **Форма вызова [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1535):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

  Источник: [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d8c302c078c50d78).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1343 (pcg-c: pcg_setseq_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1541)

  **Форма вызова [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1541):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

  Источник: [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1115b67dc4f4daf6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1032 (pcg-c: pcg_setseq_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [Адаптер LMX: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1553)

  **Форма вызова [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1553):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

  Источник: [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0977ea334dbdc8bf).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1953 (pcg-c: pcg_setseq_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1577)

  **Форма вызова [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1577):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [Адаптер LMX: random.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1570)

  Источник: [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [Адаптер LMX: random.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1570)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e60e5e0bff393dff).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1720 (pcg-c: pcg_setseq_32_rxs_m_xs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [Адаптер LMX: random.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1570)

- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1559)

  **Форма вызова [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1559):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

  Источник: [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c5525100d130cb68).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1363 (pcg-c: pcg_setseq_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1565)

  **Форма вызова [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1565):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

  Источник: [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c515d2fbd2c59c89).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1052 (pcg-c: pcg_setseq_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [Адаптер LMX: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611)

  **Форма вызова [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  Источник: [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_de7fbee6a5ef8cb0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1972 (pcg-c: pcg_setseq_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1641)

  **Форма вызова [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1641):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [Адаптер LMX: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

  Источник: [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [Адаптер LMX: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f160badbf351733).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1740 (pcg-c: pcg_setseq_64_rxs_m_xs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [Адаптер LMX: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617)

  **Форма вызова [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  Источник: [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f0d444d7d4a762b2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1383 (pcg-c: pcg_setseq_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  <a id="scenario-pcg-six-sided-die"></a>
  **Игральная кость без смещения от остатка**

  Сымитируем шесть бросков кости генератором PCG с начальным состоянием 42 и номером последовательности 54. boundedrand_r выбирает число от 0 до 5, отбрасывая лишнюю часть исходного диапазона; прибавление единицы даёт грани от 1 до 6.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  PcgSixSidedDie:
      return: int
      run:
          random\pcg_c\struct_pcg_state_setseq_64: generator
          [6]uint32_t: expected := [4, 4, 3, 2, 2, 5]
          random\pcg_setseq_64_srandom_r(@generator 42 54)
          int: i := 0
          while: i < 6
              uint32_t: face := 1 + random\pcg_setseq_64_xsh_rr_32_boundedrand_r(@generator 6)
              Standard\assert(face >= 1)
              Standard\assert(face <= 6)
              Standard\assert(face = expected[i])
              i := i + 1
          Standard\puts("die rolls = 4, 4, 3, 2, 2, 5")
          return: 0
  ```

  В этом воспроизводимом опыте выпадают 4,4,3,2,2,5. Проверка фиксирует последовательность и одновременно подтверждает, что все значения лежат в пределах кости.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.lm3&lang=ru&ref=main#line-1)

- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1623)

  **Форма вызова [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1623):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  Источник: [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9ecd49ff11f185a4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1072 (pcg-c: pcg_setseq_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629)

  **Форма вызова [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  Источник: [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1187d13081d675ec).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2172 (pcg-c: pcg_setseq_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [Адаптер LMX: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1647)

  **Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1647):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [Адаптер LMX: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

  Источник: [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [Адаптер LMX: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6522081f0390abed).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2338 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [Адаптер LMX: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1681)

  **Форма вызова [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1681):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [Адаптер LMX: random.lm2:1674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1674)

  Источник: [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [Адаптер LMX: random.lm2:1674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1674)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5afe2d7bd8862f41).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1680 (pcg-c: pcg_setseq_8_rxs_m_xs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [Адаптер LMX: random.lm2:1674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1674)

<a id="family-pcg-unique-2"></a>
### PCG: поток экземпляра

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L941)

  **Форма вызова [`pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L941):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b3926941df6583a1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1914 (pcg-c: pcg_unique_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L831)

  **Форма вызова [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L831):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  Источник: [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b1749c95b267bf05).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1660 (pcg-c: pcg_unique_128_rxs_m_xs_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L947)

  **Форма вызова [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L947):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_48953b1ad160dd24).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1323 (pcg-c: pcg_unique_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L953)

  **Форма вызова [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L953):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_07f0d0750f8328ef).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1012 (pcg-c: pcg_unique_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L959)

  **Форма вызова [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L959):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  Источник: [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e125e4e3b8c89c8c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2151 (pcg-c: pcg_unique_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [Адаптер LMX: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L837)

  **Форма вызова [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L837):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  Источник: [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4a766cefb7bebd84).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2317 (pcg-c: pcg_unique_128_xsl_rr_rr_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [Адаптер LMX: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1069)

  **Форма вызова [`pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1069):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_1e5d955c16e22d2a"></a>
  **Пример на LMX · `pcg_unique_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_unique_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e5d955c16e22d2a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1858 (pcg-c: pcg_unique_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L977)

  **Форма вызова [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L977):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [Адаптер LMX: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

  Источник: [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [Адаптер LMX: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5aa23bf7b163f1ea).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1601 (pcg-c: pcg_unique_16_rxs_m_xs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [Адаптер LMX: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1075)

  **Форма вызова [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1075):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_606957d4d1bf22b4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1266 (pcg-c: pcg_unique_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1081)

  **Форма вызова [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1081):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  Источник: [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4231db207c6da996).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:955 (pcg-c: pcg_unique_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [Адаптер LMX: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1129)

  **Форма вызова [`pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1129):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d305b0cbd0455956).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1876 (pcg-c: pcg_unique_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1159)

  **Форма вызова [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1159):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [Адаптер LMX: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

  Источник: [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [Адаптер LMX: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_668eda75048321f9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1620 (pcg-c: pcg_unique_32_rxs_m_xs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [Адаптер LMX: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1135)

  **Форма вызова [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1135):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d41b02514baf51e7).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1284 (pcg-c: pcg_unique_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1141)

  **Форма вызова [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1141):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  Источник: [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_81d93aa7abd3d269).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:973 (pcg-c: pcg_unique_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [Адаптер LMX: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1263)

  **Форма вызова [`pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1263):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_181149d1bb34a207).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1894 (pcg-c: pcg_unique_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1305)

  **Форма вызова [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1305):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  Источник: [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bccbdb40d991011f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1639 (pcg-c: pcg_unique_64_rxs_m_xs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1269)

  **Форма вызова [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1269):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_20bf3fc909614362).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1302 (pcg-c: pcg_unique_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1275)

  **Форма вызова [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1275):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_eab368e6577f7a93).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:991 (pcg-c: pcg_unique_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1281)

  **Форма вызова [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1281):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  Источник: [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_daea004da0a17b21).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2130 (pcg-c: pcg_unique_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [Адаптер LMX: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1311)

  **Форма вызова [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1311):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  Источник: [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_21511586ac55e9c2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2296 (pcg-c: pcg_unique_64_xsl_rr_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [Адаптер LMX: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

<a id="purpose-jump"></a>
## Переходы и независимые потоки

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `state` | Состояние, которое переносится вперёд по последовательности; xoshiro хранит четыре 64-битных слова. |
| `delta` | Число шагов перехода PCG. |
| `cur_mult`, `cur_plus` | Множитель и прибавляемая константа линейного перехода состояния. |
| `jump` | Полином перехода xoshiro для выбора далёкого участка последовательности. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3563)

  **Форма вызова [`lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3563):**

  ```lm2
  random\xoshiro\lmx_rng_jump(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-61)

  Источник: [lmx_rng.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-12) · [Адаптер LMX: random.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3558)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_f2777f54811d33f3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3524)

  **Форма вызова [`lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3524):**

  ```lm2
  random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
  ```

  **Реализация C:** [scientific_rng.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-164)

  Источник: [lmx_rng.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-14) · [Адаптер LMX: random.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_00e5ef6fcc01711f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3497)

  **Форма вызова [`lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3497):**

  ```lm2
  random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
  ```

  **Реализация C:** [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

  Источник: [lmx_rng.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-15) · [Адаптер LMX: random.lm2:3489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3489) · [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_6c3cf423212f5210).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3569)

  **Форма вызова [`lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3569):**

  ```lm2
  random\xoshiro\lmx_rng_long_jump(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-93)

  Источник: [lmx_rng.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-13) · [Адаптер LMX: random.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3558)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_ad1bf3aec6be9f2e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2684)

  **Форма вызова [`pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2684):**

  ```lm2
  random\pcg_c\pcg32_advance(input_delta)
  ```

  <a id="worked-capi_a81c2d614052124c"></a>
  **Пример на LMX · `pcg32_advance`**

  Посчитаем вызовы `pcg32_advance` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random\pcg_c\pcg32_advance(delta)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [pcg-global-32.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-50)

  Источник: [pcg_variants.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2497) · [Адаптер LMX: random.lm2:2680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2680)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a81c2d614052124c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2497 (pcg-c: pcg32_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2497) · [Адаптер LMX: random.lm2:2680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2680)

- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1790)

  **Форма вызова [`pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1790):**

  ```lm2
  random\pcg_c\pcg64_advance(input_delta)
  ```

  Источник: [pcg_variants.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2503) · [Адаптер LMX: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_74bbb2706c65b166).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2503 (pcg-c: pcg64_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2503) · [Адаптер LMX: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1825)

  **Форма вызова [`pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1825):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Источник: [pcg_variants.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-400) · [Адаптер LMX: random.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1817)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6ccb3ebc25abf562).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:400 (pcg-c: pcg_advance_lcg_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-400) · [Адаптер LMX: random.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1817)

- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2593)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2593):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-44)

  Источник: [pcg-advance-16.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-33) · [pcg_variants.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-392) · [Адаптер LMX: random.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2584)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_952fea5211ca5731).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:392 (pcg-c: pcg_advance_lcg_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-392) · [Адаптер LMX: random.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2584)

- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2647)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2647):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-44)

  Источник: [pcg-advance-32.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-33) · [pcg_variants.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-394) · [Адаптер LMX: random.lm2:2638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2638)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e000c6683127fa83).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:394 (pcg-c: pcg_advance_lcg_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-394) · [Адаптер LMX: random.lm2:2638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2638)

- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2721)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2721):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-44)

  Источник: [pcg-advance-64.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-33) · [pcg_variants.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-396) · [Адаптер LMX: random.lm2:2712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2712)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ca9649cb98eec0d8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:396 (pcg-c: pcg_advance_lcg_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-396) · [Адаптер LMX: random.lm2:2712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2712)

- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2770)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2770):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-8.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-44)

  Источник: [pcg-advance-8.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-33) · [pcg_variants.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-388) · [Адаптер LMX: random.lm2:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2761)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_99c5fdabb60cd9ad).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:390 (pcg-c: pcg_advance_lcg_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-390) · [Адаптер LMX: random.lm2:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2761)

- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L847)

  **Форма вызова [`pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L847):**

  ```lm2
  random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

  Источник: [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_315539de2b3d6c0e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:625 (pcg-c: pcg_mcg_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L987)

  **Форма вызова [`pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L987):**

  ```lm2
  random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

  Источник: [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8b99675462eb5062).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:473 (pcg-c: pcg_mcg_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1169)

  **Форма вызова [`pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1169):**

  ```lm2
  random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

  Источник: [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4ba60886e68d39f8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:521 (pcg-c: pcg_mcg_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1321)

  **Форма вызова [`pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1321):**

  ```lm2
  random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

  Источник: [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_20d8d9d15e88695b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:569 (pcg-c: pcg_mcg_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1377)

  **Форма вызова [`pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1377):**

  ```lm2
  random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

  Источник: [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_deffe3a4bada7f8c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:426 (pcg-c: pcg_mcg_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L853)

  **Форма вызова [`pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L853):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

  Источник: [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d897b771ec04af1f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:609 (pcg-c: pcg_oneseq_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L993)

  **Форма вызова [`pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L993):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

  Источник: [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e53e067c7ea173f5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:462 (pcg-c: pcg_oneseq_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1175)

  **Форма вызова [`pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1175):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

  Источник: [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bb4ecf84019e8676).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:510 (pcg-c: pcg_oneseq_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1327)

  **Форма вызова [`pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1327):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

  Источник: [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_96fbdbd062a37cb8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:558 (pcg-c: pcg_oneseq_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1383)

  **Форма вызова [`pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1383):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

  Источник: [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_12f80f2164a8f7ef).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:415 (pcg-c: pcg_oneseq_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1441)

  **Форма вызова [`pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1441):**

  ```lm2
  random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [Адаптер LMX: random.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1435)

  Источник: [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [Адаптер LMX: random.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1435)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fb6f0fc357e43c28).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:657 (pcg-c: pcg_setseq_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [Адаптер LMX: random.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1435)

- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1505)

  **Форма вызова [`pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1505):**

  ```lm2
  random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [Адаптер LMX: random.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1499)

  Источник: [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [Адаптер LMX: random.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1499)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3b806ff95a1aed8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:497 (pcg-c: pcg_setseq_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [Адаптер LMX: random.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1499)

- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1587)

  **Форма вызова [`pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1587):**

  ```lm2
  random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [Адаптер LMX: random.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1581)

  Источник: [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [Адаптер LMX: random.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1581)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f6815fc60ccf204c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:545 (pcg-c: pcg_setseq_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [Адаптер LMX: random.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1581)

- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1657)

  **Форма вызова [`pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1657):**

  ```lm2
  random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [Адаптер LMX: random.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1651)

  Источник: [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [Адаптер LMX: random.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1651)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_567e0a12ff144f9b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:593 (pcg-c: pcg_setseq_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [Адаптер LMX: random.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1651)

- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1691)

  **Форма вызова [`pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1691):**

  ```lm2
  random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [Адаптер LMX: random.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1685)

  Источник: [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [Адаптер LMX: random.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1685)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ba3a420e673fe4d9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:449 (pcg-c: pcg_setseq_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [Адаптер LMX: random.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1685)

- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L859)

  **Форма вызова [`pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L859):**

  ```lm2
  random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

  Источник: [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_69deb3aedcc47a74).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:641 (pcg-c: pcg_unique_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [Адаптер LMX: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L999)

  **Форма вызова [`pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L999):**

  ```lm2
  random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

  Источник: [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c1e9a8ea276336ee).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:485 (pcg-c: pcg_unique_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [Адаптер LMX: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1181)

  **Форма вызова [`pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1181):**

  ```lm2
  random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

  Источник: [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f540f6cf940007db).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:533 (pcg-c: pcg_unique_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [Адаптер LMX: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1333)

  **Форма вызова [`pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1333):**

  ```lm2
  random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

  Источник: [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_39209439ad62d786).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:581 (pcg-c: pcg_unique_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [Адаптер LMX: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1389)

  **Форма вызова [`pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1389):**

  ```lm2
  random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

  Источник: [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e2a529dfc44bc698).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:438 (pcg-c: pcg_unique_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [Адаптер LMX: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

Последовательность Sobol используется для равномерного покрытия многомерной области. Размерность и состояние последовательности задаются явно; целочисленные вспомогательные операции описаны рядом.

| Аргументы | Назначение и использование |
| --- | --- |
| `dim_num`, `m`, `quasi` | Размерность последовательности и выходной вектор с одной координатой на измерение. |
| `seed`, `skip` | Изменяемый номер точки либо число пропускаемых начальных точек. |
| `n`, `table` | Число точек и таблица результата размерности dim×n. |
| `i1`, `i2`, `b`, `c` | Целые аргументы вспомогательных битовых/арифметических операций. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3308)

  **Пример LMX:**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(1024)
  ```

  Ожидаемый результат — `11`.

  **Форма вызова [`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3308):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(input_n)
  ```

  **Реализация C:** [sobol_c99.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-36)

  Источник: [lmx_sobol.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-8) · [Адаптер LMX: random.lm2:3302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3302) · [sobol_c99.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_e2f2b23ce8df5e52).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3313)

  **Форма вызова [`lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3313):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_lo0(input_n)
  ```

  **Реализация C:** [sobol_c99.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-105)

  Источник: [lmx_sobol.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-9) · [Адаптер LMX: random.lm2:3302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3302) · [sobol_c99.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_4293619bb2990ed0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3385)

  **Форма вызова [`lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3385):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
  ```

  **Реализация C:** [sobol_c99.c:28523](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28523)

  Источник: [lmx_sobol.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-10) · [Адаптер LMX: random.lm2:3376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3376)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_21a3a5887bf50a42).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

  <a id="scenario-more_science_sobol_square_samples"></a>
  **Первые точки последовательности Соболя**

  Построим четыре двумерные точки Соболя для воспроизводимого обхода единичного квадрата. Начальный индекс 0 включает начало координат.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  SobolSquareSamples:
      return: int
      run:
          int: seed := 0
          [2]float: point
          [8]float: expected := [0, 0, 0.5, 0.5, 0.75, 0.25, 0.25, 0.75]
          int: i := 0
          while: i < 4
              random\lmx_sobol_i4_sobol(2 @seed @point[0])
              Standard\assert(point[0] = expected[2 * i] && point[1] = expected[2 * i + 1])
              i := i + 1
          Standard\assert(seed = 4)
          Standard\puts("Sobol points = (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75)")
          return: 0
  ```

  Последовательность начинается точками (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75); индекс следующей точки равен 4.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.lm3&lang=ru&ref=main#line-1)

- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3298)

  **Форма вызова [`lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3298):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
  ```

  <a id="worked-capi_eaecd999e5c8238f"></a>
  **Пример на LMX · `lmx_sobol_i4_sobol_generate`**

  Сохраним адрес, возвращённый `lmx_sobol_i4_sobol_generate`, и проверим его перед обращением к данным.

  ```lm2
  @float: address := random\sobol\lmx_sobol_i4_sobol_generate(m n skip)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [sobol_c99.c:28537](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28537)

  Источник: [lmx_sobol.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-11) · [Адаптер LMX: random.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_eaecd999e5c8238f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3371)

  **Форма вызова [`lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3371):**

  ```lm2
  random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
  ```

  **Реализация C:** [sobol_c99.c:13893](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13893)

  Источник: [lmx_sobol.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-12) · [Адаптер LMX: random.lm2:3363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3363) · [sobol_c99.c:13944](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_1bb9e7eb8ef21eb4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3339)

  **Форма вызова [`lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3339):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_hi1(input_n)
  ```

  **Реализация C:** [sobol_c99.c:13991](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13991)

  Источник: [lmx_sobol.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-14) · [Адаптер LMX: random.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_4bf5803722066863).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3344)

  **Форма вызова [`lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3344):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_lo0(input_n)
  ```

  **Реализация C:** [sobol_c99.c:14060](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-14060)

  Источник: [lmx_sobol.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-15) · [Адаптер LMX: random.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_6aec9f78144493d4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3324)

  **Форма вызова [`lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3324):**

  ```lm2
  random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
  ```

  **Реализация C:** [sobol_c99.c:27858](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27858)

  Источник: [lmx_sobol.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-16) · [Адаптер LMX: random.lm2:3318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3318)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_5d89d35b53330372).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3330)

  **Форма вызова [`lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3330):**

  ```lm2
  random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
  ```

  **Реализация C:** [sobol_c99.c:27897](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27897)

  Источник: [lmx_sobol.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-17) · [Адаптер LMX: random.lm2:3318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3318)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_c7432dabe4d0b62b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3399)

  **Форма вызова [`lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3399):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
  ```

  **Реализация C:** [sobol_c99.c:28530](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28530)

  Источник: [lmx_sobol.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-18) · [Адаптер LMX: random.lm2:3390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_ecc1af41f18c7ad4).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3287)

  **Форма вызова [`lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3287):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
  ```

  **Реализация C:** [sobol_c99.c:28546](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28546)

  Источник: [lmx_sobol.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-19) · [Адаптер LMX: random.lm2:3280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_a3d3f56dd0689856).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3414)

  **Форма вызова [`lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3414):**

  ```lm2
  random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
  ```

  **Реализация C:** [sobol_c99.c:27936](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27936)

  Источник: [lmx_sobol.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-20) · [Адаптер LMX: random.lm2:3404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3404) · [sobol_c99.c:27989](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_1fb22e8da2737599).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3266)

  **Форма вызова [`lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3266):**

  ```lm2
  random\sobol\lmx_sobol_r4_nint(input_x)
  ```

  **Реализация C:** [sobol_c99.c:28034](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28034)

  Источник: [lmx_sobol.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-22) · [Адаптер LMX: random.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3261) · [sobol_c99.c:28069](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28069)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_ee6516435c4caafb).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3435)

  **Форма вызова [`lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3435):**

  ```lm2
  random\sobol\lmx_sobol_r4_uniform_01(input_seed)
  ```

  **Реализация C:** [sobol_c99.c:28089](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28089)

  Источник: [lmx_sobol.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-23) · [Адаптер LMX: random.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3429) · [sobol_c99.c:28154](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_7b372a982e3c3a3b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3256)

  **Форма вызова [`lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3256):**

  ```lm2
  random\sobol\lmx_sobol_r8_nint(input_x)
  ```

  **Реализация C:** [sobol_c99.c:28190](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28190)

  Источник: [lmx_sobol.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-25) · [Адаптер LMX: random.lm2:3251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3251) · [sobol_c99.c:28225](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_9703ea58babe1d68).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3425)

  **Форма вызова [`lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3425):**

  ```lm2
  random\sobol\lmx_sobol_r8_uniform_01(input_seed)
  ```

  **Реализация C:** [sobol_c99.c:28245](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28245)

  Источник: [lmx_sobol.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-26) · [Адаптер LMX: random.lm2:3419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3419) · [sobol_c99.c:28310](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_0de5ce3d6c26ad63).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3358)

  **Форма вызова [`lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3358):**

  ```lm2
  random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
  ```

  **Реализация C:** [sobol_c99.c:28346](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28346)

  Источник: [lmx_sobol.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-28) · [Адаптер LMX: random.lm2:3349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3349) · [sobol_c99.c:28374](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_31fbb99a05d7ccf8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3276)

  **Форма вызова [`lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3276):**

  ```lm2
  random\sobol\lmx_sobol_tau_sobol(input_dim_num)
  ```

  **Реализация C:** [sobol_c99.c:28398](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28398)

  Источник: [lmx_sobol.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-30) · [Адаптер LMX: random.lm2:3271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3271) · [sobol_c99.c:28468](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_336debb95638c716).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Пример на LMX · `lmx_sobol_i4_bit_hi1`

Сколько двоичных разрядов нужно для числа 1024? Позиции считаются с единицы от младшего разряда.

```lm2
BitWidth:
    return: int
    run:
        int: number := 1024
        return: random\sobol\lmx_sobol_i4_bit_hi1(number)
```

1024 равно двум в десятой степени, поэтому старшая единица находится на позиции 11. Для нуля функция возвращает 0.

[`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_e2f2b23ce8df5e52) · [Исходные данные](../../docs/core_catalog/bindings/base_sobol.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/base_sobol.help.lm2#L59)

**Практические примеры**

- [Первые точки последовательности Соболя](../../docs/core_catalog/bindings/help/base_sobol.ru.md#scenario-more_science_sobol_square_samples)

<a id="purpose-entropy"></a>
## Энтропия и защищённые случайные байты

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `g`, `r` | Состояние сборщика энтропии или криптографического генератора. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Выходные случайные байты либо добавляемые данные энтропии; длины задаются в байтах. |
| `f_source`, `p_source`, `threshold` | Callback источника энтропии, его данные и минимальное требуемое число байтов. |
| `path` | Файл для сохранения/обновления seed генератора. |

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L147)

  Выделите и инициализируйте context SHA-256 .

  **Форма вызова [`apr_crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L147):**

  ```lm2
  random\apr\crypto_sha256_new(input_p)
  ```

  **Реализация C:** [sha2_glue.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fsha2_glue.c&lang=ru#line-38)

  Источник: [apr_random.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-56) · [Адаптер LMX: random.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-141) · [apr_random.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-60) · [Адаптер LMX: random.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2138d1aa91721d2c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L97)

  Смешайте пулы случайностей.

  **Форма вызова [`apr_random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L97):**

  ```lm2
  random\apr\random_add_entropy(input_g input_entropy_ input_bytes)
  ```

  **Реализация C:** [apr_random.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-226)

  Источник: [apr_random.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-83) · [Адаптер LMX: random.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-88) · [apr_random.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-89) · [Адаптер LMX: random.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4a8a1d1159d364bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L170)

  Смешайте пулы случайностей после разветвления. Вызовите это в дочернем элементе после разветвления, чтобы смешать пулы случайности. Обратите внимание, что, как правило, плохая идея разветвлять процесс с настоящим PRNG — лучше иметь PRNG снаружи и получать случайность оттуда. Однако, если вам действительно необходимо это сделать, вам следует передать всю свою энтропию всем PRNG — не волнуйтесь, они не будут давать одинаковый результат. Обратите внимание, что apr_proc_fork() вызывает это за вас, поэтому только странные приложения могут вызывать его сами.

  **Форма вызова [`apr_random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L170):**

  ```lm2
  random\apr\random_after_fork(input_proc)
  ```

  **Реализация C:** [apr_random.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-175)

  Источник: [apr_random.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-132) · [Адаптер LMX: random.lm2:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-162) · [apr_random.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-145) · [Адаптер LMX: random.lm2:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2a4868e783cf5acd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L180)

  Гарантирует, что E bit условной энтропии смешиваются с PRNG перед извлечением дальнейшей случайности.

  **Форма вызова [`apr_random_barrier`](../../docs/core_catalog/bindings/random.lm2#L180):**

  ```lm2
  random\apr\random_barrier(input_g)
  ```

  **Реализация C:** [apr_random.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-308)

  Источник: [apr_random.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-111) · [Адаптер LMX: random.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-175) · [apr_random.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-116) · [Адаптер LMX: random.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8359bf13a12286fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L136)

  Инициализируйте состояние PRNG.

  **Форма вызова [`apr_random_init`](../../docs/core_catalog/bindings/random.lm2#L136):**

  ```lm2
  random\apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
  ```

  **Реализация C:** [apr_random.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-106)

  Источник: [apr_random.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-65) · [Адаптер LMX: random.lm2:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-125) · [apr_random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-73) · [Адаптер LMX: random.lm2:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9d1d43dd36251ef3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L112)

  Генерировать криптографически небезопасные случайные byte.

  **Форма вызова [`apr_random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L112):**

  ```lm2
  random\apr\random_insecure_bytes(input_g input_random input_bytes)
  ```

  **Реализация C:** [apr_random.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-298)

  Источник: [apr_random.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-92) · [Адаптер LMX: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-102) · [apr_random.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-98) · [Адаптер LMX: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_943dbc67fa2274c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L190)

  Верните APR_SUCCESS, если PRNG заполнен достаточным количеством данных, и APR_ENOTENOUGHENTROPY в противном случае.

  **Форма вызова [`apr_random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L190):**

  ```lm2
  random\apr\random_insecure_ready(input_r)
  ```

  **Реализация C:** [apr_random.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-321)

  Источник: [apr_random.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-125) · [Адаптер LMX: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-184) · [apr_random.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-130) · [Адаптер LMX: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7097c4b924104409).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L120)

  Генерируйте криптографически безопасные случайные byte.

  **Форма вызова [`apr_random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L120):**

  ```lm2
  random\apr\random_secure_bytes(input_g input_random input_bytes)
  ```

  **Реализация C:** [apr_random.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-288)

  Источник: [apr_random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-102) · [Адаптер LMX: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-102) · [apr_random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-108) · [Адаптер LMX: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7326c957fecf2a12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L196)

  Верните APR_SUCCESS, если криптографический PRNG заполнен достаточным количеством данных, в противном случае — APR_ENOTENOUGHENTROPY.

  **Форма вызова [`apr_random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L196):**

  ```lm2
  random\apr\random_secure_ready(input_r)
  ```

  **Реализация C:** [apr_random.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-314)

  Источник: [apr_random.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-118) · [Адаптер LMX: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-184) · [apr_random.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-123) · [Адаптер LMX: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_17be0c1ef0ac75b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L157)

  Выделите и инициализируйте (apr_crypto_sha256_new) новое состояние PRNG.

  **Форма вызова [`apr_random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L157):**

  ```lm2
  random\apr\random_standard_new(input_p)
  ```

  **Реализация C:** [apr_random.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-188)

  Источник: [apr_random.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-77) · [Адаптер LMX: random.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-151) · [apr_random.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-81) · [Адаптер LMX: random.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4ea98b6c7ecb778).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L739)

  Добавляет источник энтропии в опрос (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_MAX_SOURCES.

  **Форма вызова [`mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L739):**

  ```lm2
  random\mbedtls\mbedtls_entropy_add_source(input_ctx input_f_source input_p_source input_threshold input_strong)
  ```

  **Реализация C:** [entropy.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-86)

  Источник: [entropy.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-144) · [Адаптер LMX: random.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-722) · [entropy.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-161) · [Адаптер LMX: random.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d3d17acfdede26c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L767)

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

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L767):**

  ```lm2
  random\mbedtls\mbedtls_entropy_free(input_ctx)
  ```

  **Реализация C:** [entropy.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-62)

  Источник: [entropy.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-137) · [Адаптер LMX: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-762) · [entropy.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-142) · [Адаптер LMX: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-762)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec8c19fe5c92e88d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L678)

  Извлечение энтропии из аккумулятора (максимальная длина: MBEDTLS_ENTROPY_BLOCK_SIZE) (thread-safe, если MBEDTLS_THREADING_C включен)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L678):**

  ```lm2
  random\mbedtls\mbedtls_entropy_func(input_data input_output input_len)
  ```

  **Реализация C:** [entropy.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-270)

  Источник: [entropy.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-175) · [Адаптер LMX: random.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-666) · [entropy.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-186) · [Адаптер LMX: random.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-666)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97ebd74f82ebc8e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L751)

  Запустить дополнительный опрос сбора данных для аккумулятора (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L751):**

  ```lm2
  random\mbedtls\mbedtls_entropy_gather(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe оболочка для entropy_gather_internal()

  </details>

  **Реализация C:** [entropy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-249)

  Источник: [entropy.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-246) · [entropy.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-165) · [Адаптер LMX: random.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-744)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_50add35ac93435e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L773)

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

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L773):**

  ```lm2
  random\mbedtls\mbedtls_entropy_init(input_ctx)
  ```

  **Реализация C:** [entropy.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-27)

  Источник: [entropy.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-130) · [Адаптер LMX: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-762) · [entropy.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-135) · [Адаптер LMX: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-762)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_966a304ceb121f16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L630)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L630):**

  ```lm2
  random\mbedtls\mbedtls_entropy_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот модуль самотестирования также вызывает энтропийное самотестирование mbedtls_entropy_source_self_test();

  Фактическое качество энтропии сложно проверить, но мы можем, по крайней мере, проверить, что function не вызывают ошибок и записывают в buffer правильный объем данных.

  </details>

  **Реализация C:** [entropy.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-603)

  Источник: [entropy.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-598) · [entropy.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-242) · [Адаптер LMX: random.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_568c5855cf473421).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L637)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L637):**

  ```lm2
  random\mbedtls\mbedtls_entropy_source_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверяет целостность аппаратного источника энтропии, предоставляемого function «mbedtls_hardware_poll()».

  Обратите внимание, что это единственный аппаратный источник энтропии, известный во время компоновки, и другие источники энтропии, настроенные динамически во время выполнения с помощью function mbedtls_entropy_add_source(), не будут проверяться.

  Тест, позволяющий убедиться, что источники энтропии работают правильно и нет явного сбоя. Тест выполняет следующие проверки:
  - Источник энтропии не предоставляет только 0 (все bit не установлены) или 1 (все bit установлены).
  - Источник энтропии не предоставляет значения в шаблоне. Поскольку оборудование может предоставлять данные произвольной длины, эта проверка дважды опрашивает источник энтропии оборудования и сравнивает результаты, чтобы убедиться, что они не равны.
  — error code, возвращаемый источником энтропии, не является ошибкой.

  </details>

  **Реализация C:** [entropy.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-550)

  Источник: [entropy.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-539) · [entropy.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-253) · [Адаптер LMX: random.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_579e218801dfb961).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L717)

  Добавьте данные в аккумулятор вручную (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L717):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_manual(input_ctx input_data input_len)
  ```

  **Реализация C:** [entropy.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-173)

  Источник: [entropy.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-188) · [Адаптер LMX: random.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-706) · [entropy.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-198) · [Адаптер LMX: random.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-706)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_089ed8b52c65daa4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L758)

  Запустите обновление начального файла в NV, используя текущий пул энтропии.

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L758):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_nv_seed(input_ctx)
  ```

  **Реализация C:** [entropy.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-383)

  Источник: [entropy.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-202) · [Адаптер LMX: random.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-744) · [entropy.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-210) · [Адаптер LMX: random.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-744)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0a373dd05bf750d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L693)

  Прочитайте и обновите исходный файл. К этому instance добавляется начальное значение. Из исходного файла считывается не более MBEDTLS_ENTROPY_MAX_SEED_SIZE byte. Остальное игнорируется.

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR в случае ошибки файла, MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Форма вызова [`mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L693):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [entropy.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-442)

  Источник: [entropy.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-226) · [Адаптер LMX: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-683) · [entropy.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-238) · [Адаптер LMX: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_12f632056d46028a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L701)

  Написать исходный файл

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR в случае ошибки файла или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L701):**

  ```lm2
  random\mbedtls\mbedtls_entropy_write_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [entropy.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-406)

  Источник: [entropy.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-214) · [Адаптер LMX: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-683) · [entropy.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-224) · [Адаптер LMX: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e23c84f9aa8139a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L509)

  -- Интерфейс совместимости с NaCl --

  **Форма вызова [`randombytes`](../../docs/core_catalog/bindings/random.lm2#L509):**

  ```lm2
  random\libsodium\randombytes(input_buf input_buf_len)
  ```

  **Реализация C:** [randombytes.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-194)

  Источник: [randombytes.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-502) · [randombytes.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-65) · [Адаптер LMX: random.lm2:502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7b510d3d3aada5a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L520)

  **Форма вызова [`randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L520):**

  ```lm2
  random\libsodium\randombytes_buf(input_buf input_size)
  ```

  **Реализация C:** [randombytes.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-151)

  Источник: [randombytes.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-35) · [Адаптер LMX: random.lm2:514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_74b85365313baa3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L534)

  **Форма вызова [`randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L534):**

  ```lm2
  random\libsodium\randombytes_buf_deterministic(input_buf input_size input_seed)
  ```

  **Реализация C:** [randombytes.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-160)

  Источник: [randombytes.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-39) · [Адаптер LMX: random.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fc17fa4684b3cc68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L551)

  **Форма вызова [`randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L551):**

  ```lm2
  random\libsodium\randombytes_close()
  ```

  **Реализация C:** [randombytes.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-185)

  Источник: [randombytes.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-53) · [Адаптер LMX: random.lm2:546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b7ffeccd4b7a8b99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L543)

  **Форма вызова [`randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L543):**

  ```lm2
  random\libsodium\randombytes_implementation_name()
  ```

  **Реализация C:** [randombytes.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-105)

  Источник: [randombytes.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-60) · [Адаптер LMX: random.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cb11e2acdde2aa59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L567)

  **Форма вызова [`randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L567):**

  ```lm2
  random\libsodium\randombytes_random()
  ```

  **Реализация C:** [randombytes.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-112)

  Источник: [randombytes.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-44) · [Адаптер LMX: random.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7bc7907883e6a844).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L559)

  **Форма вызова [`randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L559):**

  ```lm2
  random\libsodium\randombytes_seedbytes()
  ```

  **Реализация C:** [randombytes.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-179)

  Источник: [randombytes.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-32) · [Адаптер LMX: random.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f32bb24173b1fc87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L597)

  **Форма вызова [`randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L597):**

  ```lm2
  random\libsodium\randombytes_set_implementation(input_impl)
  ```

  **Реализация C:** [randombytes.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-98)

  Источник: [randombytes.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-56) · [Адаптер LMX: random.lm2:591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f6d31744785b325a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L574)

  **Форма вызова [`randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L574):**

  ```lm2
  random\libsodium\randombytes_stir()
  ```

  **Реализация C:** [randombytes.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-119)

  Источник: [randombytes.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-50) · [Адаптер LMX: random.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48a83c6137a1c246).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L497)

  **Форма вызова [`randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L497):**

  ```lm2
  random\libsodium\randombytes_uniform(input_upper_bound)
  ```

  <a id="worked-capi_3e4b0ab1000ae1ad"></a>
  **Пример на LMX · `randombytes_uniform`**

  Выберем случайный номер места в ряду из двенадцати кресел. Нумерация начинается с единицы.

  ```lm2
  uint32_t:
      seats := 12
      index := random\libsodium\randombytes_uniform(seats)
      seat := index + 1
  ```

  Верхняя граница исключена, поэтому `index` лежит между 0 и 11. После прибавления единицы получим номер от 1 до 12.

  **Реализация C:** [randombytes.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-128)

  Источник: [randombytes.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-47) · [Адаптер LMX: random.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e4b0ab1000ae1ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

<a id="purpose-state"></a>
## Преобразования состояния

Здесь преобразуется код состояния или выходное слово генератора. Чистое выходное преобразование принимает значение состояния и возвращает число; продвижение генератора выполняют отдельные методы шага.


<a id="family-pcg-mcg-3"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1946)

  **Форма вызова [`pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1946):**

  ```lm2
  random\pcg_c\pcg_mcg_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

  Источник: [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2ea24c83e6ecc7c5).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:618 (pcg-c: pcg_mcg_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2031)

  **Форма вызова [`pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2031):**

  ```lm2
  random\pcg_c\pcg_mcg_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

  Источник: [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cf7c92c6cc9c9138).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:468 (pcg-c: pcg_mcg_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2113)

  **Форма вызова [`pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2113):**

  ```lm2
  random\pcg_c\pcg_mcg_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

  Источник: [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d590edc412813fd1).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:516 (pcg-c: pcg_mcg_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2222)

  **Форма вызова [`pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2222):**

  ```lm2
  random\pcg_c\pcg_mcg_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

  Источник: [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_af098140c81eb9d2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:564 (pcg-c: pcg_mcg_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2252)

  **Форма вызова [`pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2252):**

  ```lm2
  random\pcg_c\pcg_mcg_8_step_r(input_rng)
  ```

  <a id="worked-capi_f45dd730f271d06a"></a>
  **Пример на LMX · `pcg_mcg_8_step_r`**

  Посчитаем вызовы `pcg_mcg_8_step_r` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random\pcg_c\pcg_mcg_8_step_r(rng)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

  Источник: [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f45dd730f271d06a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:421 (pcg-c: pcg_mcg_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

<a id="family-pcg-single-3"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1951)

  **Форма вызова [`pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1951):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

  Источник: [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_271d42e3b592bafb).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:601 (pcg-c: pcg_oneseq_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2036)

  **Форма вызова [`pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2036):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

  Источник: [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0560a6c6972facd6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:456 (pcg-c: pcg_oneseq_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2118)

  **Форма вызова [`pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2118):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

  Источник: [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_40441bda36c931a8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:504 (pcg-c: pcg_oneseq_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2227)

  **Форма вызова [`pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2227):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

  Источник: [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9aab5cfec310b5c3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:552 (pcg-c: pcg_oneseq_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2259)

  function для развития базового LCG, по одной версии для каждого размера и каждого стиля. Эти function считаются получастными. Редко есть веская причина позвонить им напрямую.

  **Форма вызова [`pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2259):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_step_r(input_rng)
  ```

  <a id="worked-capi_6f62801bec8a7cc0"></a>
  **Пример на LMX · `pcg_oneseq_8_step_r`**

  Посчитаем вызовы `pcg_oneseq_8_step_r` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random\pcg_c\pcg_oneseq_8_step_r(rng)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

  Источник: [pcg_variants.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-404) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248) · [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6f62801bec8a7cc0).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:409 (pcg-c: pcg_oneseq_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

<a id="family-pcg-common-3"></a>
### PCG: общие преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `state` | Числовое состояние, преобразуемое output-функцией PCG; оно передаётся значением. |
| `value`, `rot` | Битовое слово и число позиций циклического вращения. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1834)

  **Форма вызова [`pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1834):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  Источник: [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_18c52caf12dae04a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:225 (pcg-c: pcg_output_rxs_m_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2603)

  RXS М

  **Форма вызова [`pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2603):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_16_8(input_state)
  ```

  <a id="worked-capi_91cf6ca547688e22"></a>
  **Пример на LMX · `pcg_output_rxs_m_16_8`**

  Сверим ответ `pcg_output_rxs_m_16_8` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_output_rxs_m_16_8(state)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

  Источник: [pcg_variants.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-206) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597) · [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_91cf6ca547688e22).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:208 (pcg-c: pcg_output_rxs_m_16_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2656)

  **Форма вызова [`pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2656):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_32_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

  Источник: [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7100709028e7f878).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:213 (pcg-c: pcg_output_rxs_m_32_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2730)

  **Форма вызова [`pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2730):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  Источник: [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c37a96102b2e7d45).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:218 (pcg-c: pcg_output_rxs_m_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1808)

  **Форма вызова [`pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1808):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [Адаптер LMX: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

  Источник: [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [Адаптер LMX: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_76431fc0c0fa7b9e).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:196 (pcg-c: pcg_output_rxs_m_xs_128_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [Адаптер LMX: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2580)

  **Форма вызова [`pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2580):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [Адаптер LMX: random.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2575)

  Источник: [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [Адаптер LMX: random.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2575)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9ededd30c47967fe).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:176 (pcg-c: pcg_output_rxs_m_xs_16_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [Адаптер LMX: random.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2575)

- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2634)

  **Форма вызова [`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2634):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [Адаптер LMX: random.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2629)

  Источник: [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [Адаптер LMX: random.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2629)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29228789d5154372).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:182 (pcg-c: pcg_output_rxs_m_xs_32_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [Адаптер LMX: random.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2629)

- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2702)

  **Форма вызова [`pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2702):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [Адаптер LMX: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

  Источник: [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [Адаптер LMX: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3bd9cf6d602ee7f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:188 (pcg-c: pcg_output_rxs_m_xs_64_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [Адаптер LMX: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2757)

  RXS М XS

  **Форма вызова [`pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2757):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [Адаптер LMX: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751)

  Источник: [pcg_variants.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-168) · [Адаптер LMX: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751) · [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [Адаптер LMX: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cbf4b3b1f4a1a21c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:170 (pcg-c: pcg_output_rxs_m_xs_8_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [Адаптер LMX: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751)

- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1839)

  **Форма вызова [`pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1839):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  Источник: [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_626247e930ffe1e3).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:162 (pcg-c: pcg_output_xsh_rr_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2609)

  XSH RR

  **Форма вызова [`pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2609):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

  Источник: [pcg_variants.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-144) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597) · [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8b03f2d50c489aff).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:146 (pcg-c: pcg_output_xsh_rr_16_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2661)

  **Форма вызова [`pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2661):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

  Источник: [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3db0da1708211245).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:151 (pcg-c: pcg_output_xsh_rr_32_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2735)

  **Форма вызова [`pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2735):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  Источник: [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_08b3bd63c21be8b8).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:156 (pcg-c: pcg_output_xsh_rr_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1844)

  **Форма вызова [`pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1844):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  Источник: [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_939e7300341cad1b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:138 (pcg-c: pcg_output_xsh_rs_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2615)

  XSH RS

  **Форма вызова [`pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2615):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

  Источник: [pcg_variants.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-119) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597) · [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_da6e315c62fef63b).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:121 (pcg-c: pcg_output_xsh_rs_16_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [Адаптер LMX: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2666)

  **Форма вызова [`pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2666):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

  Источник: [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_defddfcd18dc2c4f).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:126 (pcg-c: pcg_output_xsh_rs_32_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [Адаптер LMX: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2740)

  **Форма вызова [`pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2740):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  Источник: [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_db76e632941d62d6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:131 (pcg-c: pcg_output_xsh_rs_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1849)

  **Форма вызова [`pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1849):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  Источник: [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e2eb4f9fe839ea5a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:243 (pcg-c: pcg_output_xsl_rr_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [Адаптер LMX: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2746)

  XSL RR (определен только для >= bit 64)

  **Форма вызова [`pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2746):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  Источник: [pcg_variants.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-234) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725) · [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_465cc051c3a7faf9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:236 (pcg-c: pcg_output_xsl_rr_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [Адаптер LMX: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1813)

  **Форма вызова [`pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1813):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [Адаптер LMX: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

  Источник: [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [Адаптер LMX: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_df650bdff5ac8312).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:264 (pcg-c: pcg_output_xsl_rr_rr_128_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [Адаптер LMX: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2708)

  XSL RR RR (определен только для >= bit 64)

  **Форма вызова [`pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2708):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [Адаптер LMX: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

  Источник: [pcg_variants.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-250) · [Адаптер LMX: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697) · [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [Адаптер LMX: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_26d668aa85cf7482).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:252 (pcg-c: pcg_output_xsl_rr_rr_64_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [Адаптер LMX: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L807)

  **Форма вызова [`pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L807):**

  ```lm2
  random\pcg_c\pcg_rotr_128(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [Адаптер LMX: random.lm2:800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-800)

  Источник: [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [Адаптер LMX: random.lm2:800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-800)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9c57dc7331564dea).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:109 (pcg-c: pcg_rotr_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [Адаптер LMX: random.lm2:800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-800)

- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1715)

  **Форма вызова [`pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1715):**

  ```lm2
  random\pcg_c\pcg_rotr_16(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1708)

  Источник: [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_62d6371796764174).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:76 (pcg-c: pcg_rotr_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1708)

- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1727)

  **Форма вызова [`pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1727):**

  ```lm2
  random\pcg_c\pcg_rotr_32(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [Адаптер LMX: random.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1720)

  Источник: [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [Адаптер LMX: random.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1720)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4f29a9cd2f2ca546).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:86 (pcg-c: pcg_rotr_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [Адаптер LMX: random.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1720)

- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1739)

  **Форма вызова [`pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1739):**

  ```lm2
  random\pcg_c\pcg_rotr_64(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [Адаптер LMX: random.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1732)

  Источник: [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [Адаптер LMX: random.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1732)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7249e14e362ba561).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:96 (pcg-c: pcg_rotr_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [Адаптер LMX: random.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1732)

- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1752)

  Поворот вспомогательных function.

  **Форма вызова [`pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1752):**

  ```lm2
  random\pcg_c\pcg_rotr_8(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744)

  Источник: [pcg_variants.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-58) · [Адаптер LMX: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744) · [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4f1b77aa4f1093d9).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:62 (pcg-c: pcg_rotr_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744)

<a id="example-capi_29228789d5154372"></a>
#### Пример на LMX · `pcg_output_rxs_m_xs_32_32`

Преобразуем 32-битное состояние генератора PCG со значением 42 в выходное число.

```lm2
OutputWord:
    return: uint32_t
    run:
        uint32_t: state := 42
        return: random\pcg_c\pcg_output_rxs_m_xs_32_32(state)
```

Получим 2522215345. Чтобы получить следующее число последовательности, нужно отдельно продвинуть состояние.

[`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29228789d5154372) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L67)

**Практические примеры**

- [Воспроизводимая случайная последовательность](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#scenario-pcg-repeatable-sequence)
- [Игральная кость без смещения от остатка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#scenario-pcg-six-sided-die)

<a id="family-pcg-selected-3"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2311)

  **Форма вызова [`pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2311):**

  ```lm2
  random\pcg_c\pcg_setseq_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [Адаптер LMX: random.lm2:2307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2307)

  Источник: [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [Адаптер LMX: random.lm2:2307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2307)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_386edb8b2808683a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:650 (pcg-c: pcg_setseq_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [Адаптер LMX: random.lm2:2307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2307)

- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2348)

  **Форма вызова [`pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2348):**

  ```lm2
  random\pcg_c\pcg_setseq_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [Адаптер LMX: random.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2344)

  Источник: [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [Адаптер LMX: random.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2344)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2dbdcb9375b0cf96).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:492 (pcg-c: pcg_setseq_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [Адаптер LMX: random.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2344)

- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2385)

  **Форма вызова [`pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2385):**

  ```lm2
  random\pcg_c\pcg_setseq_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [Адаптер LMX: random.lm2:2381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2381)

  Источник: [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [Адаптер LMX: random.lm2:2381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2381)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3c8105777190659a).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:540 (pcg-c: pcg_setseq_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [Адаптер LMX: random.lm2:2381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2381)

- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2432)

  **Форма вызова [`pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2432):**

  ```lm2
  random\pcg_c\pcg_setseq_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [Адаптер LMX: random.lm2:2428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2428)

  Источник: [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [Адаптер LMX: random.lm2:2428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2428)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e232ab3a1ce16dd6).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:588 (pcg-c: pcg_setseq_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [Адаптер LMX: random.lm2:2428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2428)

- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2450)

  **Форма вызова [`pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2450):**

  ```lm2
  random\pcg_c\pcg_setseq_8_step_r(input_rng)
  ```

  <a id="worked-capi_ef957a575cb0001c"></a>
  **Пример на LMX · `pcg_setseq_8_step_r`**

  Вызовем `pcg_setseq_8_step_r` только при изменении настроек.

  ```lm2
  if: settingsChanged
      random\pcg_c\pcg_setseq_8_step_r(rng)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [Адаптер LMX: random.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2446)

  Источник: [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [Адаптер LMX: random.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2446)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ef957a575cb0001c).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:444 (pcg-c: pcg_setseq_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [Адаптер LMX: random.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2446)

<a id="family-pcg-unique-3"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1956)

  **Форма вызова [`pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1956):**

  ```lm2
  random\pcg_c\pcg_unique_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

  Источник: [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c2fffa71ec2e9b86).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:633 (pcg-c: pcg_unique_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [Адаптер LMX: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2041)

  **Форма вызова [`pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2041):**

  ```lm2
  random\pcg_c\pcg_unique_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

  Источник: [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6a256a82f3f2c9d2).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:479 (pcg-c: pcg_unique_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [Адаптер LMX: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2123)

  **Форма вызова [`pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2123):**

  ```lm2
  random\pcg_c\pcg_unique_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

  Источник: [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3043c8df4332114).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:527 (pcg-c: pcg_unique_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [Адаптер LMX: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2232)

  **Форма вызова [`pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2232):**

  ```lm2
  random\pcg_c\pcg_unique_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

  Источник: [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_231b7725c74f1aaf).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:575 (pcg-c: pcg_unique_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [Адаптер LMX: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2264)

  **Форма вызова [`pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2264):**

  ```lm2
  random\pcg_c\pcg_unique_8_step_r(input_rng)
  ```

  <a id="worked-capi_582a1125e29160ce"></a>
  **Пример на LMX · `pcg_unique_8_step_r`**

  Посчитаем вызовы `pcg_unique_8_step_r` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random\pcg_c\pcg_unique_8_step_r(rng)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

  Источник: [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_582a1125e29160ce).

  **По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:432 (pcg-c: pcg_unique_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [Адаптер LMX: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

[Все группы операторов](../operators.ru.md)
