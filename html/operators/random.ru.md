# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `random`.

Для воспроизводимой последовательности подготовьте состояние генератора и начальное значение. Каждый шаг изменяет состояние; операции jump переводят его вперёд на заданный большой интервал. Криптографические байты и последовательности Sobol имеют отдельные интерфейсы.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L464) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L594) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Sobol | [Справка](../../docs/core_catalog/bindings/base_sobol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sobol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3190) | Последовательности Соболя и целочисленные операции в пространстве имён коллекции. |
| xoshiro / xoroshiro | [Справка](../../docs/core_catalog/bindings/base_xoshiro.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3414) | Псевдослучайный генератор с состоянием вызывающего, детерминированным шагом и переходами jump. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L270) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L306) | Память, строки, контейнеры, файлы и системные службы. |
| PCG | [Справка](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L765) | Воспроизводимые генераторы с явным состоянием и преобразованиями выходных значений. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L13) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L206) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3064) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
<a id="примеры-адаптеров-на-lmx"></a>

## Примеры adapters на LMX

- [Вызов `lmx_sobol_i4_bit_hi1` через именованную сигнатуру](../../docs/core_catalog/signatures/examples/usage.lm2#L4)

### Именованная сигнатура скалярного вызова

`highest` — указатель на метод adapter с именованной сигнатурой `lmx_sobol_i4_bit_hi1`. Для `n = 7` старший установленный бит имеет позицию `3`, считая с единицы.

```lm2
HighestBitExample:
    return: int
    run:
        highest :@C99Signatures_base_sobol\Facades\lmx_sobol_i4_bit_hi1 random\lmx_sobol_i4_bit_hi1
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

- [`random.srand`](../../docs/core_catalog/bindings/random.lm2#L3115)

  Заполняет генератор псевдослучайных чисел.

  **Форма вызова [`SDL_srand`](../../docs/core_catalog/bindings/random.lm2#L3115):**

  ```lm2
  random.sdl\srand(input_seed)
  ```

  <a id="worked-capi_67a88708949a8190"></a>
  **Пример на LMX · `SDL_srand`**

  Посчитаем вызовы `srand` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random.sdl\srand(seed)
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

  Источник: [SDL_stdinc.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4284) · [LMX adapter: random.lm2:3110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3110) · [SDL_stdinc.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4302) · [LMX adapter: random.lm2:3110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3110)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67a88708949a8190).

  <a id="reading-method-capi_67a88708949a8190"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`random.gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L386)

  Генерируется из многочисленных источников для создания приличного псевдослучайного начального числа.

  **Форма вызова [`gb_random_init`](../../docs/core_catalog/bindings/random.lm2#L386):**

  ```lm2
  random.gb\random_init(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8851) · [LMX adapter: random.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-381)

  Источник: [gb.h:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2135) · [LMX adapter: random.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-381) · [gb.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2136) · [LMX adapter: random.lm2:381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-381)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f6763c5bd52734f8).

  <a id="reading-method-capi_f6763c5bd52734f8"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L297)

  **Форма вызова [`lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L297):**

  ```lm2
  random.ea_libc\lmx_ea_srand(input_seed)
  ```

  **Реализация C:** [rand.c:90 (srand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-90)

  Источник: [lmx_ea_libc.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-76) · [LMX adapter: random.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-293)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_477788641df03cf1).

  <a id="reading-method-capi_477788641df03cf1"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3439)

  Семена перед первым использованием; SplitMix64 расширяет любое начальное значение 64 до допустимого состояния.

  **Форма вызова [`lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3439):**

  ```lm2
  random.xoshiro\lmx_rng_seed(input_rng input_seed)
  ```

  **Реализация C:** [scientific_rng.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-228)

  Источник: [lmx_rng.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-9) · [LMX adapter: random.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3431) · [lmx_rng.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-10) · [LMX adapter: random.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_57e95fda36331ea3).

  <a id="reading-method-capi_57e95fda36331ea3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2530)

  **Форма вызова [`pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2530):**

  ```lm2
  random.pcg_c\pcg32_srandom(input_seed input_seq)
  ```

  **Реализация C:** [pcg-global-32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-45)

  Источник: [pcg_variants.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2496) · [LMX adapter: random.lm2:2525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2525)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5971cc980d84298c).

  <a id="reading-method-capi_5971cc980d84298c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1756)

  **Форма вызова [`pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1756):**

  ```lm2
  random.pcg_c\pcg64_srandom(input_seed input_seq)
  ```

  Источник: [pcg_variants.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2502) · [LMX adapter: random.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1751)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f92079e77ad6691a).

  <a id="reading-method-capi_f92079e77ad6691a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L838)

  **Форма вызова [`pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L838):**

  ```lm2
  random.pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [LMX adapter: random.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-832)

  Источник: [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [LMX adapter: random.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_485f42077a7dbeab).

  <a id="reading-method-capi_485f42077a7dbeab"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L978)

  **Форма вызова [`pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L978):**

  ```lm2
  random.pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [LMX adapter: random.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-972)

  Источник: [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [LMX adapter: random.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-972)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fb07d877f4d21bae).

  <a id="reading-method-capi_fb07d877f4d21bae"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1160)

  **Форма вызова [`pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1160):**

  ```lm2
  random.pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [LMX adapter: random.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1154)

  Источник: [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [LMX adapter: random.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1154)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ddf27cf90bccb526).

  <a id="reading-method-capi_ddf27cf90bccb526"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1312)

  **Форма вызова [`pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1312):**

  ```lm2
  random.pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [LMX adapter: random.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1306)

  Источник: [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [LMX adapter: random.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1306)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a5e7d24f6efa6373).

  <a id="reading-method-capi_a5e7d24f6efa6373"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1368)

  **Форма вызова [`pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1368):**

  ```lm2
  random.pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [LMX adapter: random.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1362)

  Источник: [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [LMX adapter: random.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1362)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a56651c32f65409a).

  <a id="reading-method-capi_a56651c32f65409a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L844)

  **Форма вызова [`pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L844):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [LMX adapter: random.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-832)

  Источник: [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [LMX adapter: random.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ee8ebedc76a2be7b).

  <a id="reading-method-capi_ee8ebedc76a2be7b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L984)

  **Форма вызова [`pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L984):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [LMX adapter: random.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-972)

  Источник: [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [LMX adapter: random.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-972)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_75e3764763cf19fa).

  <a id="reading-method-capi_75e3764763cf19fa"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1166)

  **Форма вызова [`pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1166):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [LMX adapter: random.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1154)

  Источник: [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [LMX adapter: random.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1154)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6399f7e6ea7875bd).

  <a id="reading-method-capi_6399f7e6ea7875bd"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1318)

  **Форма вызова [`pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1318):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [LMX adapter: random.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1306)

  Источник: [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [LMX adapter: random.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1306)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e769c4bdb43fd285).

  <a id="reading-method-capi_e769c4bdb43fd285"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1376)

  function для заполнения состояния RNG, по одной версии для каждого размера и каждого стиля. В отличие от пошаговых function, эти function могут и должны вызывать обычные пользователи.

  **Форма вызова [`pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1376):**

  ```lm2
  random.pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [LMX adapter: random.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1362)

  Источник: [pcg_variants.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-665) · [LMX adapter: random.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1362) · [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [LMX adapter: random.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1362)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_93920cefc66320a8).

  <a id="reading-method-capi_93920cefc66320a8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1422)

  **Форма вызова [`pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1422):**

  ```lm2
  random.pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [LMX adapter: random.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1415)

  Источник: [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [LMX adapter: random.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1415)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4345d1718715cb60).

  <a id="reading-method-capi_4345d1718715cb60"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1486)

  **Форма вызова [`pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1486):**

  ```lm2
  random.pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [LMX adapter: random.lm2:1479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1479)

  Источник: [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [LMX adapter: random.lm2:1479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1479)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9666adc5c84cba8f).

  <a id="reading-method-capi_9666adc5c84cba8f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1568)

  **Форма вызова [`pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1568):**

  ```lm2
  random.pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [LMX adapter: random.lm2:1561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1561)

  Источник: [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [LMX adapter: random.lm2:1561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1561)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f18e28abf138b9db).

  <a id="reading-method-capi_f18e28abf138b9db"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1638)

  **Форма вызова [`pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1638):**

  ```lm2
  random.pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [LMX adapter: random.lm2:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1631)

  Источник: [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [LMX adapter: random.lm2:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1631)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_46c6b8f65765acb1).

  <a id="reading-method-capi_46c6b8f65765acb1"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1672)

  **Форма вызова [`pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1672):**

  ```lm2
  random.pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Реализация в заголовке:** [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [LMX adapter: random.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1665)

  Источник: [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [LMX adapter: random.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1665)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d93c106b0cf1558c).

  <a id="reading-method-capi_d93c106b0cf1558c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L850)

  **Форма вызова [`pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L850):**

  ```lm2
  random.pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [LMX adapter: random.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-832)

  Источник: [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [LMX adapter: random.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f19bad2b739a529).

  <a id="reading-method-capi_7f19bad2b739a529"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L990)

  **Форма вызова [`pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L990):**

  ```lm2
  random.pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [LMX adapter: random.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-972)

  Источник: [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [LMX adapter: random.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-972)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_73398861602c3366).

  <a id="reading-method-capi_73398861602c3366"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1172)

  **Форма вызова [`pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1172):**

  ```lm2
  random.pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [LMX adapter: random.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1154)

  Источник: [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [LMX adapter: random.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1154)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2f9e73c4eb0ba821).

  <a id="reading-method-capi_2f9e73c4eb0ba821"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1324)

  **Форма вызова [`pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1324):**

  ```lm2
  random.pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [LMX adapter: random.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1306)

  Источник: [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [LMX adapter: random.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1306)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2701047ef2719977).

  <a id="reading-method-capi_2701047ef2719977"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1382)

  **Форма вызова [`pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1382):**

  ```lm2
  random.pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
  ```

  **Реализация в заголовке:** [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [LMX adapter: random.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1362)

  Источник: [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [LMX adapter: random.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1362)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_64d9de1ae5a3d874).

  <a id="reading-method-capi_64d9de1ae5a3d874"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="purpose-generation"></a>
## Генерация значений


<a id="family-random-common"></a>
### Генерация чисел и идентификаторов

| Аргументы | Назначение и использование |
| --- | --- |
| `state`, `r`, `rng` | Изменяемое состояние генератора; каждый вызов продолжает его последовательность. |
| `n` | В `SDL_rand`/`SDL_rand_r` верхняя исключённая граница: результат от 0 до n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID для генерации/разбора, выходной текстовый буфер или исходная строка UUID. |

- [`random.rand`](../../docs/core_catalog/bindings/random.lm2#L3105)

  Сгенерируйте псевдослучайное число меньше n для положительного n

  **Результат:** случайное значение в диапазоне [0 .. n-1].

  **Форма вызова [`SDL_rand`](../../docs/core_catalog/bindings/random.lm2#L3105):**

  ```lm2
  random.sdl\rand(input_n)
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

  Источник: [SDL_stdinc.h:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4304) · [LMX adapter: random.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3098) · [SDL_stdinc.h:4336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4336) · [LMX adapter: random.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3098)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76264f2094f6e424).

  <a id="reading-method-capi_76264f2094f6e424"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`random.rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3140)

  Сгенерируйте псевдослучайные bit 32.

  **Результат:** случайное значение в диапазоне [0-SDL_MAX_UINT32].

  **Форма вызова [`SDL_rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3140):**

  ```lm2
  random.sdl\rand_bits()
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

  Источник: [SDL_stdinc.h:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4361) · [LMX adapter: random.lm2:3133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3133) · [SDL_stdinc.h:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4382) · [LMX adapter: random.lm2:3133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d0eed45122ffbd8a).

  <a id="reading-method-capi_d0eed45122ffbd8a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`random.rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3162)

  Сгенерируйте псевдослучайные bit 32.

  **Результат:** случайное значение в диапазоне [0-SDL_MAX_UINT32].

  **Форма вызова [`SDL_rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3162):**

  ```lm2
  random.sdl\rand_bits_r(input_state)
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

  Источник: [SDL_stdinc.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4446) · [LMX adapter: random.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3155) · [SDL_stdinc.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4469) · [LMX adapter: random.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8fb16c0c8b340b66).

  <a id="reading-method-capi_8fb16c0c8b340b66"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`random.rand_r`](../../docs/core_catalog/bindings/random.lm2#L3129)

  Сгенерируйте псевдослучайное число меньше n для положительного n

  **Результат:** случайное значение в диапазоне [0 .. n-1].

  **Форма вызова [`SDL_rand_r`](../../docs/core_catalog/bindings/random.lm2#L3129):**

  ```lm2
  random.sdl\rand_r(input_state input_n)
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

  Источник: [SDL_stdinc.h:4384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4384) · [LMX adapter: random.lm2:3120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3120) · [SDL_stdinc.h:4417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4417) · [LMX adapter: random.lm2:3120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_544f262ba894999e).

  <a id="reading-method-capi_544f262ba894999e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`random.uuid_format`](../../docs/core_catalog/bindings/random.lm2#L251)

  Отформатируйте UUID в string, следуя стандартному format.

  **Форма вызова [`apr_uuid_format`](../../docs/core_catalog/bindings/random.lm2#L251):**

  ```lm2
  random.apr_util\uuid_format(input_buffer input_uuid)
  ```

  **Реализация C:** [uuid.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-25)

  Источник: [apr_uuid.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-55) · [LMX adapter: random.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-243) · [apr_uuid.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-62) · [LMX adapter: random.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fbe994e41d96a8ff).

  <a id="reading-method-capi_fbe994e41d96a8ff"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.uuid_get`](../../docs/core_catalog/bindings/random.lm2#L261)

  Создайте и верните (новый) UUID.

  **Форма вызова [`apr_uuid_get`](../../docs/core_catalog/bindings/random.lm2#L261):**

  ```lm2
  random.apr_util\uuid_get(input_uuid)
  ```

  **Реализация C:** [getuuid.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=ru#line-175)

  Источник: [apr_uuid.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-49) · [LMX adapter: random.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-256) · [apr_uuid.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-53) · [LMX adapter: random.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_87c7ce6e046291dd).

  <a id="reading-method-capi_87c7ce6e046291dd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L238)

  Разобрать string стандартного format в UUID.

  **Форма вызова [`apr_uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L238):**

  ```lm2
  random.apr_util\uuid_parse(input_uuid input_uuid_str)
  ```

  **Реализация C:** [uuid.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-94)

  Источник: [apr_uuid.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-64) · [LMX adapter: random.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-230) · [apr_uuid.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-69) · [LMX adapter: random.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_34b97f96923644e7).

  <a id="reading-method-capi_34b97f96923644e7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L354)

  **Форма вызова [`gb_random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L354):**

  ```lm2
  random.gb\random_gen_isize(input_r)
  ```

  <a id="worked-capi_bb1d9da401702747"></a>
  **Пример на LMX · `gb_random_gen_isize`**

  Соберём входные данные для `random_gen_isize` в одном описании метода.

  ```lm2
  ReadRandomGenIsize:
      r :@random.gb\gbRandom
      return: random.gb\isize
      run:
          return: random.gb\random_gen_isize(r)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:8906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8906) · [LMX adapter: random.lm2:349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-349)

  Источник: [gb.h:2140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2140) · [LMX adapter: random.lm2:349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_bb1d9da401702747).

  <a id="reading-method-capi_bb1d9da401702747"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L363)

  **Форма вызова [`gb_random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L363):**

  ```lm2
  random.gb\random_gen_u32(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8875) · [LMX adapter: random.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-358)

  Источник: [gb.h:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2137) · [LMX adapter: random.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-358)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1540cbcf7135fecc).

  <a id="reading-method-capi_1540cbcf7135fecc"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L368)

  **Форма вызова [`gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L368):**

  ```lm2
  random.gb\random_gen_u32_unique(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8890) · [LMX adapter: random.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-358)

  Источник: [gb.h:2138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2138) · [LMX adapter: random.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-358)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dabe801b69efbeef).

  <a id="reading-method-capi_dabe801b69efbeef"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L377)

  **Форма вызова [`gb_random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L377):**

  ```lm2
  random.gb\random_gen_u64(input_r)
  ```

  **Реализация в заголовке:** [gb.h:8901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8901) · [LMX adapter: random.lm2:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-372)

  Источник: [gb.h:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2139) · [LMX adapter: random.lm2:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-372)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_078870cb0b0e5d2a).

  <a id="reading-method-capi_078870cb0b0e5d2a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L278)

  **Форма вызова [`lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L278):**

  ```lm2
  random.ea_libc\lmx_ea_rand()
  ```

  **Реализация C:** [rand.c:85 (rand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-85)

  Источник: [lmx_ea_libc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-74) · [LMX adapter: random.lm2:273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-273)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_8a0f7e5dfb168d21).

  <a id="reading-method-capi_8a0f7e5dfb168d21"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L288)

  **Форма вызова [`lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L288):**

  ```lm2
  random.ea_libc\lmx_ea_rand_r(input_state)
  ```

  **Реализация C:** [rand.c:76 (rand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-76)

  Источник: [lmx_ea_libc.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-75) · [LMX adapter: random.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7f214dd7071225bf).

  <a id="reading-method-capi_7f214dd7071225bf"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3483)

  **Форма вызова [`lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3483):**

  ```lm2
  random.xoshiro\lmx_rng_next(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-38)

  Источник: [lmx_rng.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-11) · [LMX adapter: random.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_7976a554554eb93e).

  <a id="reading-method-capi_7976a554554eb93e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="example-capi_7976a554554eb93e"></a>
#### Пример на LMX · `lmx_rng_next`

Подготовим генератор xoshiro с четырьмя словами состояния `[1, 2, 3, 4]`. Запросим первое число.

```lm2
FirstDraw:
    generator :@random.xoshiro\lmx_rng
    return: uint64_t
    run:
        return: random.xoshiro\lmx_rng_next(generator)
```

Получим 11520. Вызов меняет состояние, поэтому для повторения последовательности нужно заново установить все четыре слова.

[`lmx_rng_next`](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_7976a554554eb93e) · [Исходные данные](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L60)

**Практические примеры**

- [Повторение случайных координат](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#scenario-more_science_repeatable_uniform)

<a id="family-pcg-common"></a>
### PCG: общие преобразования

Аргументов нет: `pcg32_random` и `pcg64_random` возвращают следующее 32- или 64-битное число общего генератора и продвигают его состояние.

- [`random.pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1730)

  **Форма вызова [`pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1730):**

  ```lm2
  random.pcg_c\pcg32_random()
  ```

  <a id="worked-capi_6cacf3f78955b313"></a>
  **Пример на LMX · `pcg32_random`**

  Сверим ответ `pcg32_random` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint32_t random.pcg_c\pcg32_random()
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcg-global-32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-35)

  Источник: [pcg_variants.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2494) · [LMX adapter: random.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1725)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6cacf3f78955b313).

  <a id="reading-method-capi_6cacf3f78955b313"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1738)

  **Форма вызова [`pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1738):**

  ```lm2
  random.pcg_c\pcg64_random()
  ```

  Источник: [pcg_variants.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2500) · [LMX adapter: random.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1733)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8a8c907238750d0e).

  <a id="reading-method-capi_8a8c907238750d0e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-mcg"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random.pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1840)

  **Форма вызова [`pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1840):**

  ```lm2
  random.pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_77d9402eeed530c2).

  <a id="reading-method-capi_77d9402eeed530c2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1845)

  **Форма вызова [`pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1845):**

  ```lm2
  random.pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0aa19787a855ab51).

  <a id="reading-method-capi_0aa19787a855ab51"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1850)

  **Форма вызова [`pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1850):**

  ```lm2
  random.pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2d7001d0e0bceea0).

  <a id="reading-method-capi_2d7001d0e0bceea0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1855)

  **Форма вызова [`pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1855):**

  ```lm2
  random.pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0898f8b101e7f21f).

  <a id="reading-method-capi_0898f8b101e7f21f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1937)

  **Форма вызова [`pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1937):**

  ```lm2
  random.pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_4a0d30f716c037cc"></a>
  **Пример на LMX · `pcg_mcg_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_mcg_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_mcg_16_rxs_m_8_random_r(rng)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4a0d30f716c037cc).

  <a id="reading-method-capi_4a0d30f716c037cc"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1942)

  **Форма вызова [`pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1942):**

  ```lm2
  random.pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_abea6e4544cb03d8).

  <a id="reading-method-capi_abea6e4544cb03d8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1947)

  **Форма вызова [`pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1947):**

  ```lm2
  random.pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_533d0776b7e6f1a2).

  <a id="reading-method-capi_533d0776b7e6f1a2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008)

  **Форма вызова [`pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008):**

  ```lm2
  random.pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0ca0c5a6a34aeb81).

  <a id="reading-method-capi_0ca0c5a6a34aeb81"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2013)

  **Форма вызова [`pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2013):**

  ```lm2
  random.pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_277c72e356ecdca0).

  <a id="reading-method-capi_277c72e356ecdca0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018)

  **Форма вызова [`pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018):**

  ```lm2
  random.pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8e0a5d2e735bb2ae).

  <a id="reading-method-capi_8e0a5d2e735bb2ae"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2090)

  **Форма вызова [`pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2090):**

  ```lm2
  random.pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4eabf1e7d5578f80).

  <a id="reading-method-capi_4eabf1e7d5578f80"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2095)

  **Форма вызова [`pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2095):**

  ```lm2
  random.pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0af115dece32ab23).

  <a id="reading-method-capi_0af115dece32ab23"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2100)

  **Форма вызова [`pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2100):**

  ```lm2
  random.pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c16a08d7e41b3471).

  <a id="reading-method-capi_c16a08d7e41b3471"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2105)

  **Форма вызова [`pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2105):**

  ```lm2
  random.pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2848bb94cae716e0).

  <a id="reading-method-capi_2848bb94cae716e0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-single"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random.pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1860)

  **Форма вызова [`pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1860):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f2900f5154f6f48d).

  <a id="reading-method-capi_f2900f5154f6f48d"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1816)

  **Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1816):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  Источник: [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9e567e940e19edf3).

  <a id="reading-method-capi_9e567e940e19edf3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1865)

  **Форма вызова [`pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1865):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b6bec9dc7cf062b1).

  <a id="reading-method-capi_b6bec9dc7cf062b1"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1870)

  **Форма вызова [`pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1870):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2fb1a8894ec065ae).

  <a id="reading-method-capi_2fb1a8894ec065ae"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1875)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1875):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fde3e0f255b24e15).

  <a id="reading-method-capi_fde3e0f255b24e15"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1821)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1821):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  Источник: [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_de869eca00a8218c).

  <a id="reading-method-capi_de869eca00a8218c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1953)

  function генерации для RXS M

  **Форма вызова [`pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1953):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_501cd816b56f49a3"></a>
  **Пример на LMX · `pcg_oneseq_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_oneseq_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_oneseq_16_rxs_m_8_random_r(rng)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1774) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932) · [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_501cd816b56f49a3).

  <a id="reading-method-capi_501cd816b56f49a3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923)

  **Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [LMX adapter: random.lm2:1918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1918)

  Источник: [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [LMX adapter: random.lm2:1918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1918)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_69c1e0ffad3a33d4).

  <a id="reading-method-capi_69c1e0ffad3a33d4"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1959)

  function генерации для XSH RR

  **Форма вызова [`pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1959):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1181) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932) · [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2c3feb7e0607a66a).

  <a id="reading-method-capi_2c3feb7e0607a66a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1965)

  function генерации для XSH RS

  **Форма вызова [`pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1965):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-870) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932) · [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fd3bdc617da22ae2).

  <a id="reading-method-capi_fd3bdc617da22ae2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023)

  **Форма вызова [`pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bde30eabd2d27980).

  <a id="reading-method-capi_bde30eabd2d27980"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2057)

  **Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2057):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [LMX adapter: random.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2052)

  Источник: [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [LMX adapter: random.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2052)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_71be1db371407af7).

  <a id="reading-method-capi_71be1db371407af7"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2028)

  **Форма вызова [`pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2028):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ecbe551e0259cbd6).

  <a id="reading-method-capi_ecbe551e0259cbd6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2033)

  **Форма вызова [`pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2033):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_764b87aac1d83311).

  <a id="reading-method-capi_764b87aac1d83311"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2110)

  **Форма вызова [`pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2110):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9847527ac1a0e84e).

  <a id="reading-method-capi_9847527ac1a0e84e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2155)

  **Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2155):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  Источник: [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ea996d9a1817be5d).

  <a id="reading-method-capi_ea996d9a1817be5d"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2115)

  **Форма вызова [`pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2115):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a77e639a6f13317a).

  <a id="reading-method-capi_a77e639a6f13317a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2120)

  **Форма вызова [`pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2120):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0da45422c6fc092c).

  <a id="reading-method-capi_0da45422c6fc092c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2126)

  function генерации для XSL RR ( определены только для type "large")

  **Форма вызова [`pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2126):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2081) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085) · [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f87796dc209ed7c).

  <a id="reading-method-capi_0f87796dc209ed7c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2161)

  function генерации для XSL RR RR ( определены только для type "large")

  **Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2161):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  Источник: [pcg_variants.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2245) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150) · [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_77a2737c374e2d80).

  <a id="reading-method-capi_77a2737c374e2d80"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2201)

  function генерации для RXS M XS (нет версий MCG, поскольку они не имеют смысла, если вы хотите использовать все состояние)

  **Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2201):**

  ```lm2
  random.pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [LMX adapter: random.lm2:2194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2194)

  Источник: [pcg_variants.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1492) · [LMX adapter: random.lm2:2194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2194) · [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [LMX adapter: random.lm2:2194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2194)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b2c1e9fde94e9d79).

  <a id="reading-method-capi_b2c1e9fde94e9d79"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-selected"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random.pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2245)

  **Форма вызова [`pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2245):**

  ```lm2
  random.pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  Источник: [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e3ad047327b06f9).

  <a id="reading-method-capi_1e3ad047327b06f9"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2231)

  **Форма вызова [`pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2231):**

  ```lm2
  random.pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [LMX adapter: random.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2226)

  Источник: [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [LMX adapter: random.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2226)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d6593826ea017c60).

  <a id="reading-method-capi_d6593826ea017c60"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2250)

  **Форма вызова [`pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2250):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  Источник: [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d9da785e03a8d3d0).

  <a id="reading-method-capi_d9da785e03a8d3d0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2255)

  **Форма вызова [`pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2255):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  Источник: [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7bb626169480575f).

  <a id="reading-method-capi_7bb626169480575f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2260)

  **Форма вызова [`pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2260):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  Источник: [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [LMX adapter: random.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2240)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c7a03c1ec5b081a6).

  <a id="reading-method-capi_c7a03c1ec5b081a6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2236)

  **Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2236):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [LMX adapter: random.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2226)

  Источник: [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [LMX adapter: random.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2226)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1ce9daa6b8d090b5).

  <a id="reading-method-capi_1ce9daa6b8d090b5"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2287)

  **Форма вызова [`pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2287):**

  ```lm2
  random.pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_db8d67e833c630e5"></a>
  **Пример на LMX · `pcg_setseq_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_setseq_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_setseq_16_rxs_m_8_random_r(rng)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [LMX adapter: random.lm2:2282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2282)

  Источник: [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [LMX adapter: random.lm2:2282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2282)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_db8d67e833c630e5).

  <a id="reading-method-capi_db8d67e833c630e5"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2278)

  **Форма вызова [`pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2278):**

  ```lm2
  random.pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [LMX adapter: random.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2273)

  Источник: [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [LMX adapter: random.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2273)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9917aa21848abd92).

  <a id="reading-method-capi_9917aa21848abd92"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2292)

  **Форма вызова [`pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2292):**

  ```lm2
  random.pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [LMX adapter: random.lm2:2282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2282)

  Источник: [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [LMX adapter: random.lm2:2282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2282)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_36c6e3955e48cd84).

  <a id="reading-method-capi_36c6e3955e48cd84"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2297)

  **Форма вызова [`pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2297):**

  ```lm2
  random.pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [LMX adapter: random.lm2:2282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2282)

  Источник: [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [LMX adapter: random.lm2:2282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2282)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_828aa695ecd56059).

  <a id="reading-method-capi_828aa695ecd56059"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2315)

  **Форма вызова [`pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2315):**

  ```lm2
  random.pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [LMX adapter: random.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2310)

  Источник: [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [LMX adapter: random.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2310)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1aae5abebec41f39).

  <a id="reading-method-capi_1aae5abebec41f39"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2334)

  **Форма вызова [`pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2334):**

  ```lm2
  random.pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [LMX adapter: random.lm2:2329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2329)

  Источник: [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [LMX adapter: random.lm2:2329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2329)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f8b5b23420d6496a).

  <a id="reading-method-capi_f8b5b23420d6496a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2320)

  **Форма вызова [`pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2320):**

  ```lm2
  random.pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [LMX adapter: random.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2310)

  Источник: [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [LMX adapter: random.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2310)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_be263e99412a18e7).

  <a id="reading-method-capi_be263e99412a18e7"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2325)

  **Форма вызова [`pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2325):**

  ```lm2
  random.pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [LMX adapter: random.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2310)

  Источник: [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [LMX adapter: random.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2310)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9758ef78d9119c61).

  <a id="reading-method-capi_9758ef78d9119c61"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2352)

  **Форма вызова [`pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2352):**

  ```lm2
  random.pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  Источник: [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e892625cefd4c06).

  <a id="reading-method-capi_1e892625cefd4c06"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2376)

  **Форма вызова [`pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2376):**

  ```lm2
  random.pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [LMX adapter: random.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2371)

  Источник: [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [LMX adapter: random.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f124a7d240347c6).

  <a id="reading-method-capi_0f124a7d240347c6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2357)

  **Форма вызова [`pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2357):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  Источник: [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f3ece29f5af3379).

  <a id="reading-method-capi_7f3ece29f5af3379"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

  <a id="scenario-pcg-repeatable-sequence"></a>
  **Воспроизводимая случайная последовательность**

  Два генератора PCG получают одинаковое начальное состояние 42 и номер последовательности 54. Получим по шесть 32-битных чисел от каждого и проверим совпадение. Отдельно сверим первые два числа с фиксированными эталонами.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  PcgRepeatableSequence:
      return: int
      run:
          random.pcg_c\struct_pcg_state_setseq_64: first second
          sequence :[6]uint32_t
          random.pcg_setseq_64_srandom_r(@first 42 54)
          random.pcg_setseq_64_srandom_r(@second 42 54)
          i :int 0
          while: i < 6
              sequence[i] := random.pcg_setseq_64_xsh_rr_32_random_r(@first)
              Standard\assert(sequence[i] = random.pcg_setseq_64_xsh_rr_32_random_r(@second))
              i := i + 1
          Standard\assert(sequence[0] = 2707161783)
          Standard\assert(sequence[1] = 2068313097)
          Standard\puts("repeatable prefix = 2707161783, 2068313097")
          return: 0
  ```

  Оба генератора выдают одну последовательность, начинающуюся с 2 707 161 783 и 2 068 313 097. Сохранённая пара начальных параметров позволяет повторить случайный эксперимент.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.lm3&lang=ru&ref=main#line-1)

- [`random.pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2362)

  **Форма вызова [`pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2362):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  Источник: [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_42ab6e6f1c355ff0).

  <a id="reading-method-capi_42ab6e6f1c355ff0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2367)

  **Форма вызова [`pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2367):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  Источник: [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [LMX adapter: random.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29ca632a6853e939).

  <a id="reading-method-capi_29ca632a6853e939"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2381)

  **Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2381):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [LMX adapter: random.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2371)

  Источник: [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [LMX adapter: random.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_598626ceda32126a).

  <a id="reading-method-capi_598626ceda32126a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2399)

  **Форма вызова [`pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2399):**

  ```lm2
  random.pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [LMX adapter: random.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2394)

  Источник: [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [LMX adapter: random.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2394)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8e1987c97a9fcb15).

  <a id="reading-method-capi_8e1987c97a9fcb15"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-unique"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random.pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1880)

  **Форма вызова [`pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1880):**

  ```lm2
  random.pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ace26f722be6be78).

  <a id="reading-method-capi_ace26f722be6be78"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1826)

  **Форма вызова [`pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1826):**

  ```lm2
  random.pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  Источник: [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_687725c376c067dd).

  <a id="reading-method-capi_687725c376c067dd"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1885)

  **Форма вызова [`pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1885):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a2a3164ab737df18).

  <a id="reading-method-capi_a2a3164ab737df18"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1890)

  **Форма вызова [`pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1890):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_343d22021f071ed6).

  <a id="reading-method-capi_343d22021f071ed6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1895)

  **Форма вызова [`pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1895):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  Источник: [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [LMX adapter: random.lm2:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1835)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_21f5ebf28e82bc49).

  <a id="reading-method-capi_21f5ebf28e82bc49"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1831)

  **Форма вызова [`pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1831):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  Источник: [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [LMX adapter: random.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1811)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41b45c27e0f3708b).

  <a id="reading-method-capi_41b45c27e0f3708b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1970)

  **Форма вызова [`pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1970):**

  ```lm2
  random.pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_0fb0e028e13e6874"></a>
  **Пример на LMX · `pcg_unique_16_rxs_m_8_random_r`**

  Сверим ответ `pcg_unique_16_rxs_m_8_random_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_unique_16_rxs_m_8_random_r(rng)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0fb0e028e13e6874).

  <a id="reading-method-capi_0fb0e028e13e6874"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928)

  **Форма вызова [`pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928):**

  ```lm2
  random.pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [LMX adapter: random.lm2:1918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1918)

  Источник: [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [LMX adapter: random.lm2:1918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1918)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7fd1b4c759f962f3).

  <a id="reading-method-capi_7fd1b4c759f962f3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1975)

  **Форма вызова [`pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1975):**

  ```lm2
  random.pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41925012425037b2).

  <a id="reading-method-capi_41925012425037b2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1980)

  **Форма вызова [`pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1980):**

  ```lm2
  random.pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  Источник: [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [LMX adapter: random.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b253331a369dae01).

  <a id="reading-method-capi_b253331a369dae01"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2038)

  **Форма вызова [`pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2038):**

  ```lm2
  random.pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5ffe36aabe0f37a9).

  <a id="reading-method-capi_5ffe36aabe0f37a9"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2062)

  **Форма вызова [`pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2062):**

  ```lm2
  random.pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [LMX adapter: random.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2052)

  Источник: [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [LMX adapter: random.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2052)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_200e15fa28cc0978).

  <a id="reading-method-capi_200e15fa28cc0978"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043)

  **Форма вызова [`pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043):**

  ```lm2
  random.pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c754f0c1421617b6).

  <a id="reading-method-capi_c754f0c1421617b6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2048)

  **Форма вызова [`pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2048):**

  ```lm2
  random.pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  Источник: [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [LMX adapter: random.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0003c362653ff32c).

  <a id="reading-method-capi_0003c362653ff32c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2131)

  **Форма вызова [`pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2131):**

  ```lm2
  random.pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a0e836d96266bb17).

  <a id="reading-method-capi_a0e836d96266bb17"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2166)

  **Форма вызова [`pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2166):**

  ```lm2
  random.pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  Источник: [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2ed62443c2af5792).

  <a id="reading-method-capi_2ed62443c2af5792"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2136)

  **Форма вызова [`pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2136):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f6085746025dfd64).

  <a id="reading-method-capi_f6085746025dfd64"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2141)

  **Форма вызова [`pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2141):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_dfb0c29775d6ec81).

  <a id="reading-method-capi_dfb0c29775d6ec81"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2146)

  **Форма вызова [`pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2146):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  Источник: [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [LMX adapter: random.lm2:2085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2085)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_492c61ae407faf76).

  <a id="reading-method-capi_492c61ae407faf76"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2171)

  **Форма вызова [`pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2171):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  Источник: [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [LMX adapter: random.lm2:2150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2150)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3e9c4cccb29354b5).

  <a id="reading-method-capi_3e9c4cccb29354b5"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

Генератор ограниченного диапазона принимает его границу или параметры распределения. Выберите этот интерфейс, когда результат должен удовлетворять заданному диапазону.


<a id="family-random-bounded"></a>
### Значения в заданном диапазоне

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `rng`, `state` | Изменяемое состояние генератора; формы без аргумента используют общее состояние. |
| `lower_inc`, `higher_inc` | Нижняя и верхняя границы `gb_random_range_*`. Формы uniform/SDL_randf возвращают число в [0, 1). |

- [`random.randf`](../../docs/core_catalog/bindings/random.lm2#L3150)

  Сгенерируйте однородное псевдослучайное число с плавающей запятой меньше 1.0.

  **Результат:** случайное значение в диапазоне [0.0, 1.0).

  **Форма вызова [`SDL_randf`](../../docs/core_catalog/bindings/random.lm2#L3150):**

  ```lm2
  random.sdl\randf()
  ```

  <a id="worked-capi_fa146755d939bb57"></a>
  **Пример на LMX · `SDL_randf`**

  Измерим отклонение результата `randf` от опорного значения `reference`.

  ```lm2
  float: observed := random.sdl\randf(), difference := observed - reference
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

  Источник: [SDL_stdinc.h:4338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4338) · [LMX adapter: random.lm2:3143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3143) · [SDL_stdinc.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4359) · [LMX adapter: random.lm2:3143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa146755d939bb57).

  <a id="reading-method-capi_fa146755d939bb57"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`random.randf_r`](../../docs/core_catalog/bindings/random.lm2#L3173)

  Сгенерируйте однородное псевдослучайное число с плавающей запятой меньше 1.0.

  **Результат:** случайное значение в диапазоне [0.0, 1.0).

  **Форма вызова [`SDL_randf_r`](../../docs/core_catalog/bindings/random.lm2#L3173):**

  ```lm2
  random.sdl\randf_r(input_state)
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

  Источник: [SDL_stdinc.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4419) · [LMX adapter: random.lm2:3166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3166) · [SDL_stdinc.h:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4444) · [LMX adapter: random.lm2:3166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7795d9c5525cde1).

  <a id="reading-method-capi_d7795d9c5525cde1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`random.c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3466)

  Включено по умолчанию в полной математической цели. При этом используются текущие разрешающие реализации, выбранные вместо GPL Cubature.

  **Форма вызова [`c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3466):**

  ```lm2
  random.xoshiro\c99_gsl_rng_uniform(input_rng)
  ```

  **Реализация в заголовке:** [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34) · [LMX adapter: random.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3458)

  Источник: [c99_gsl.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-27) · [LMX adapter: random.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3458) · [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34) · [LMX adapter: random.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3458)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_f2f92e1e72142ad3).

  <a id="reading-method-capi_f2f92e1e72142ad3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L318)

  **Форма вызова [`gb_random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L318):**

  ```lm2
  random.gb\random_range_f64(input_r input_lower_inc input_higher_inc)
  ```

  **Реализация в заголовке:** [gb.h:8959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8959) · [LMX adapter: random.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-310)

  Источник: [gb.h:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2143) · [LMX adapter: random.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-310)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ccf0940d17054247).

  <a id="reading-method-capi_ccf0940d17054247"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L331)

  **Форма вызова [`gb_random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L331):**

  ```lm2
  random.gb\random_range_i64(input_r input_lower_inc input_higher_inc)
  ```

  **Реализация в заголовке:** [gb.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8914) · [LMX adapter: random.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-323)

  Источник: [gb.h:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2141) · [LMX adapter: random.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-323)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_278c8e3b0a9f02d2).

  <a id="reading-method-capi_278c8e3b0a9f02d2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L344)

  **Форма вызова [`gb_random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L344):**

  ```lm2
  random.gb\random_range_isize(input_r input_lower_inc input_higher_inc)
  ```

  **Реализация в заголовке:** [gb.h:8923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8923) · [LMX adapter: random.lm2:336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-336)

  Источник: [gb.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2142) · [LMX adapter: random.lm2:336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-336)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_532176c5187f581a).

  <a id="reading-method-capi_532176c5187f581a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3473)

  Равномерный двоичный double в [0, 1),  с использованием старших bit 53.

  **Форма вызова [`lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3473):**

  ```lm2
  random.xoshiro\lmx_rng_uniform(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-232)

  Источник: [lmx_rng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-16) · [LMX adapter: random.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3458) · [lmx_rng.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-17) · [LMX adapter: random.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3458)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_134ad63c085e06c4).

  <a id="reading-method-capi_134ad63c085e06c4"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

  <a id="scenario-more_science_repeatable_uniform"></a>
  **Повторение случайных координат**

  Два генератора xoshiro256** получат одно и то же зерно 2026. Сравним восемь равномерных координат в полуинтервале [0,1).

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  RepeatableUniform:
      return: int
      run:
          random.xoshiro\lmx_rng: a b
          random.lmx_rng_seed(@a 2026)
          random.lmx_rng_seed(@b 2026)
          first :double 0
          i :int 0
          while: i < 8
              double:
                  x := random.lmx_rng_uniform(@a)
                  y := random.lmx_rng_uniform(@b)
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

- [`random.pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2462)

  **Форма вызова [`pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2462):**

  ```lm2
  random.pcg_c\pcg32_boundedrand(input_bound)
  ```

  <a id="worked-capi_e504df620dea81e7"></a>
  **Пример на LMX · `pcg32_boundedrand`**

  Получим номер грани игрального кубика.

  ```lm2
  uint32_t: sides := 6, face := random.pcg_c\pcg32_boundedrand(sides) + 1
  ```

  Вызов даёт число от 0 до 5. После прибавления единицы доступны грани 1–6.

  **Реализация C:** [pcg-global-32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-40)

  Источник: [pcg_variants.h:2495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2495) · [LMX adapter: random.lm2:2457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2457)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e504df620dea81e7).

  <a id="reading-method-capi_e504df620dea81e7"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2513)

  **Форма вызова [`pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2513):**

  ```lm2
  random.pcg_c\pcg64_boundedrand(input_bound)
  ```

  Источник: [pcg_variants.h:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2501) · [LMX adapter: random.lm2:2508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2508)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ee018d3b2a88ffb2).

  <a id="reading-method-capi_ee018d3b2a88ffb2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-mcg-2"></a>
### PCG: мультипликативный генератор

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random.pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L862)

  **Форма вызова [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L862):**

  ```lm2
  random.pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4e620ae50ec0a2a3).

  <a id="reading-method-capi_4e620ae50ec0a2a3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L868)

  **Форма вызова [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L868):**

  ```lm2
  random.pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e011c8c5d78fca7c).

  <a id="reading-method-capi_e011c8c5d78fca7c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L874)

  **Форма вызова [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L874):**

  ```lm2
  random.pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_481a05759909255e).

  <a id="reading-method-capi_481a05759909255e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L880)

  **Форма вызова [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L880):**

  ```lm2
  random.pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a09850d8391e1f73).

  <a id="reading-method-capi_a09850d8391e1f73"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1002)

  **Форма вызова [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1002):**

  ```lm2
  random.pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_384b5e895951fe18"></a>
  **Пример на LMX · `pcg_mcg_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_mcg_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(rng bound)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_384b5e895951fe18).

  <a id="reading-method-capi_384b5e895951fe18"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1008)

  **Форма вызова [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1008):**

  ```lm2
  random.pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_58a5d7e9a6f8b73b).

  <a id="reading-method-capi_58a5d7e9a6f8b73b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1014)

  **Форма вызова [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1014):**

  ```lm2
  random.pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1253f0c848c86fef).

  <a id="reading-method-capi_1253f0c848c86fef"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1062)

  **Форма вызова [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1062):**

  ```lm2
  random.pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c2232d81c13ec2d6).

  <a id="reading-method-capi_c2232d81c13ec2d6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1068)

  **Форма вызова [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1068):**

  ```lm2
  random.pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f2a5d2e6d270736a).

  <a id="reading-method-capi_f2a5d2e6d270736a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1074)

  **Форма вызова [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1074):**

  ```lm2
  random.pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_87bc803d70e66f80).

  <a id="reading-method-capi_87bc803d70e66f80"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1184)

  **Форма вызова [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1184):**

  ```lm2
  random.pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bb976145bbab438d).

  <a id="reading-method-capi_bb976145bbab438d"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1190)

  **Форма вызова [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1190):**

  ```lm2
  random.pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_71d47cccf9a07b6f).

  <a id="reading-method-capi_71d47cccf9a07b6f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1196)

  **Форма вызова [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1196):**

  ```lm2
  random.pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f11aa83b64a612f3).

  <a id="reading-method-capi_f11aa83b64a612f3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1202)

  **Форма вызова [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1202):**

  ```lm2
  random.pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_eff099859e59ff83).

  <a id="reading-method-capi_eff099859e59ff83"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-single-2"></a>
### PCG: общий параметр потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random.pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L886)

  **Форма вызова [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L886):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4b06a58d11c610b5).

  <a id="reading-method-capi_4b06a58d11c610b5"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L788)

  **Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L788):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  Источник: [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d1e139d4cafa5abb).

  <a id="reading-method-capi_d1e139d4cafa5abb"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L892)

  **Форма вызова [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L892):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_41828eb97a01a35d).

  <a id="reading-method-capi_41828eb97a01a35d"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L898)

  **Форма вызова [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L898):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9e4a0170375de54b).

  <a id="reading-method-capi_9e4a0170375de54b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L904)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L904):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_39f119b0afdb77f5).

  <a id="reading-method-capi_39f119b0afdb77f5"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L794)

  **Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L794):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  Источник: [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3ca2055211e8cd1).

  <a id="reading-method-capi_f3ca2055211e8cd1"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1020)

  **Форма вызова [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1020):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_97bfb1fd1d0e92c1"></a>
  **Пример на LMX · `pcg_oneseq_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_oneseq_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(rng bound)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_97bfb1fd1d0e92c1).

  <a id="reading-method-capi_97bfb1fd1d0e92c1"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L940)

  **Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L940):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [LMX adapter: random.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-933)

  Источник: [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [LMX adapter: random.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-933)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_98df24e0a4a0672a).

  <a id="reading-method-capi_98df24e0a4a0672a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1026)

  **Форма вызова [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1026):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4edc5709be983b83).

  <a id="reading-method-capi_4edc5709be983b83"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1032)

  **Форма вызова [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1032):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_34f7bac947f1ce0b).

  <a id="reading-method-capi_34f7bac947f1ce0b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1080)

  **Форма вызова [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1080):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_caf983b07d91275e).

  <a id="reading-method-capi_caf983b07d91275e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1122)

  **Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1122):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [LMX adapter: random.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1115)

  Источник: [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [LMX adapter: random.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_06cb0d49ee1593be).

  <a id="reading-method-capi_06cb0d49ee1593be"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1086)

  **Форма вызова [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1086):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1ddc73ea577e45cc).

  <a id="reading-method-capi_1ddc73ea577e45cc"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1092)

  **Форма вызова [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1092):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3f367bcec7a5febd).

  <a id="reading-method-capi_3f367bcec7a5febd"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1208)

  **Форма вызова [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1208):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_94c4431a0cbfb22a).

  <a id="reading-method-capi_94c4431a0cbfb22a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1262)

  **Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1262):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  Источник: [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_976f47f7cd46e142).

  <a id="reading-method-capi_976f47f7cd46e142"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1214)

  **Форма вызова [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1214):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a02c6db75b7a7d7d).

  <a id="reading-method-capi_a02c6db75b7a7d7d"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1220)

  **Форма вызова [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1220):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cdb85f61eb9afb9b).

  <a id="reading-method-capi_cdb85f61eb9afb9b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1226)

  **Форма вызова [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1226):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8f02453f3820eabd).

  <a id="reading-method-capi_8f02453f3820eabd"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1268)

  **Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1268):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  Источник: [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_90e6cf3d9c7d4335).

  <a id="reading-method-capi_90e6cf3d9c7d4335"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1336)

  **Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1336):**

  ```lm2
  random.pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [LMX adapter: random.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1329)

  Источник: [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [LMX adapter: random.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1329)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b9573cac2996157a).

  <a id="reading-method-capi_b9573cac2996157a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-selected-2"></a>
### PCG: выбор потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random.pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1434)

  **Форма вызова [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1434):**

  ```lm2
  random.pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  Источник: [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1074f7f1a48f2ea6).

  <a id="reading-method-capi_1074f7f1a48f2ea6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1394)

  **Форма вызова [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1394):**

  ```lm2
  random.pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [LMX adapter: random.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1387)

  Источник: [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [LMX adapter: random.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1387)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_36fe166bf0766b61).

  <a id="reading-method-capi_36fe166bf0766b61"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1440)

  **Форма вызова [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1440):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  Источник: [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_44af70dac4e90a67).

  <a id="reading-method-capi_44af70dac4e90a67"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1446)

  **Форма вызова [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1446):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  Источник: [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7310bb1a8058bac8).

  <a id="reading-method-capi_7310bb1a8058bac8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1452)

  **Форма вызова [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1452):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  Источник: [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [LMX adapter: random.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1427)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c58a2a71bd63f583).

  <a id="reading-method-capi_c58a2a71bd63f583"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1400)

  **Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1400):**

  ```lm2
  random.pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [LMX adapter: random.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1387)

  Источник: [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [LMX adapter: random.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1387)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a7f1ebc8b6bea40a).

  <a id="reading-method-capi_a7f1ebc8b6bea40a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1498)

  **Форма вызова [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1498):**

  ```lm2
  random.pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_0f74905c382ddc8b"></a>
  **Пример на LMX · `pcg_setseq_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_setseq_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(rng bound)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [LMX adapter: random.lm2:1491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1491)

  Источник: [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [LMX adapter: random.lm2:1491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0f74905c382ddc8b).

  <a id="reading-method-capi_0f74905c382ddc8b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1464)

  **Форма вызова [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1464):**

  ```lm2
  random.pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [LMX adapter: random.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1457)

  Источник: [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [LMX adapter: random.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1457)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3cc90009c1248fae).

  <a id="reading-method-capi_3cc90009c1248fae"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1504)

  **Форма вызова [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1504):**

  ```lm2
  random.pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [LMX adapter: random.lm2:1491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1491)

  Источник: [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [LMX adapter: random.lm2:1491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d8c302c078c50d78).

  <a id="reading-method-capi_d8c302c078c50d78"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1510)

  **Форма вызова [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1510):**

  ```lm2
  random.pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [LMX adapter: random.lm2:1491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1491)

  Источник: [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [LMX adapter: random.lm2:1491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1115b67dc4f4daf6).

  <a id="reading-method-capi_1115b67dc4f4daf6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1522)

  **Форма вызова [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1522):**

  ```lm2
  random.pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [LMX adapter: random.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1515)

  Источник: [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [LMX adapter: random.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0977ea334dbdc8bf).

  <a id="reading-method-capi_0977ea334dbdc8bf"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1546)

  **Форма вызова [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1546):**

  ```lm2
  random.pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [LMX adapter: random.lm2:1539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1539)

  Источник: [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [LMX adapter: random.lm2:1539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1539)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e60e5e0bff393dff).

  <a id="reading-method-capi_e60e5e0bff393dff"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1528)

  **Форма вызова [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1528):**

  ```lm2
  random.pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [LMX adapter: random.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1515)

  Источник: [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [LMX adapter: random.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c5525100d130cb68).

  <a id="reading-method-capi_c5525100d130cb68"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1534)

  **Форма вызова [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1534):**

  ```lm2
  random.pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [LMX adapter: random.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1515)

  Источник: [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [LMX adapter: random.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c515d2fbd2c59c89).

  <a id="reading-method-capi_c515d2fbd2c59c89"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1580)

  **Форма вызова [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1580):**

  ```lm2
  random.pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  Источник: [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_de7fbee6a5ef8cb0).

  <a id="reading-method-capi_de7fbee6a5ef8cb0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1610)

  **Форма вызова [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1610):**

  ```lm2
  random.pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [LMX adapter: random.lm2:1603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1603)

  Источник: [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [LMX adapter: random.lm2:1603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1603)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7f160badbf351733).

  <a id="reading-method-capi_7f160badbf351733"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1586)

  **Форма вызова [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1586):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  Источник: [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f0d444d7d4a762b2).

  <a id="reading-method-capi_f0d444d7d4a762b2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

  <a id="scenario-pcg-six-sided-die"></a>
  **Игральная кость без смещения от остатка**

  Сымитируем шесть бросков кости генератором PCG с начальным состоянием 42 и номером последовательности 54. boundedrand_r выбирает число от 0 до 5, отбрасывая лишнюю часть исходного диапазона; прибавление единицы даёт грани от 1 до 6.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  PcgSixSidedDie:
      return: int
      run:
          generator :random.pcg_c\struct_pcg_state_setseq_64
          expected :[6]uint32_t [4, 4, 3, 2, 2, 5]
          random.pcg_setseq_64_srandom_r(@generator 42 54)
          i :int 0
          while: i < 6
              face :uint32_t (1 + random.pcg_setseq_64_xsh_rr_32_boundedrand_r(@generator 6))
              Standard\assert(face >= 1)
              Standard\assert(face <= 6)
              Standard\assert(face = expected[i])
              i := i + 1
          Standard\puts("die rolls = 4, 4, 3, 2, 2, 5")
          return: 0
  ```

  В этом воспроизводимом опыте выпадают 4,4,3,2,2,5. Проверка фиксирует последовательность и одновременно подтверждает, что все значения лежат в пределах кости.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.lm3&lang=ru&ref=main#line-1)

- [`random.pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1592)

  **Форма вызова [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1592):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  Источник: [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9ecd49ff11f185a4).

  <a id="reading-method-capi_9ecd49ff11f185a4"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1598)

  **Форма вызова [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1598):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  Источник: [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [LMX adapter: random.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1187d13081d675ec).

  <a id="reading-method-capi_1187d13081d675ec"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1616)

  **Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1616):**

  ```lm2
  random.pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [LMX adapter: random.lm2:1603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1603)

  Источник: [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [LMX adapter: random.lm2:1603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1603)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6522081f0390abed).

  <a id="reading-method-capi_6522081f0390abed"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1650)

  **Форма вызова [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1650):**

  ```lm2
  random.pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [LMX adapter: random.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1643)

  Источник: [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [LMX adapter: random.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1643)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5afe2d7bd8862f41).

  <a id="reading-method-capi_5afe2d7bd8862f41"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-unique-2"></a>
### PCG: поток экземпляра

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random.pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L910)

  **Форма вызова [`pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L910):**

  ```lm2
  random.pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b3926941df6583a1).

  <a id="reading-method-capi_b3926941df6583a1"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L800)

  **Форма вызова [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L800):**

  ```lm2
  random.pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  Источник: [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_b1749c95b267bf05).

  <a id="reading-method-capi_b1749c95b267bf05"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L916)

  **Форма вызова [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L916):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_48953b1ad160dd24).

  <a id="reading-method-capi_48953b1ad160dd24"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L922)

  **Форма вызова [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L922):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_07f0d0750f8328ef).

  <a id="reading-method-capi_07f0d0750f8328ef"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L928)

  **Форма вызова [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L928):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  Источник: [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [LMX adapter: random.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e125e4e3b8c89c8c).

  <a id="reading-method-capi_e125e4e3b8c89c8c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L806)

  **Форма вызова [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L806):**

  ```lm2
  random.pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  Источник: [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [LMX adapter: random.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-781)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4a766cefb7bebd84).

  <a id="reading-method-capi_4a766cefb7bebd84"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1038)

  **Форма вызова [`pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1038):**

  ```lm2
  random.pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_1e5d955c16e22d2a"></a>
  **Пример на LMX · `pcg_unique_16_rxs_m_8_boundedrand_r`**

  Сверим ответ `pcg_unique_16_rxs_m_8_boundedrand_r` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(rng bound)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_1e5d955c16e22d2a).

  <a id="reading-method-capi_1e5d955c16e22d2a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L946)

  **Форма вызова [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L946):**

  ```lm2
  random.pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [LMX adapter: random.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-933)

  Источник: [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [LMX adapter: random.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-933)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_5aa23bf7b163f1ea).

  <a id="reading-method-capi_5aa23bf7b163f1ea"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1044)

  **Форма вызова [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1044):**

  ```lm2
  random.pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_606957d4d1bf22b4).

  <a id="reading-method-capi_606957d4d1bf22b4"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1050)

  **Форма вызова [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1050):**

  ```lm2
  random.pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  Источник: [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [LMX adapter: random.lm2:995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-995)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4231db207c6da996).

  <a id="reading-method-capi_4231db207c6da996"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1098)

  **Форма вызова [`pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1098):**

  ```lm2
  random.pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d305b0cbd0455956).

  <a id="reading-method-capi_d305b0cbd0455956"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1128)

  **Форма вызова [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1128):**

  ```lm2
  random.pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [LMX adapter: random.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1115)

  Источник: [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [LMX adapter: random.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_668eda75048321f9).

  <a id="reading-method-capi_668eda75048321f9"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1104)

  **Форма вызова [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1104):**

  ```lm2
  random.pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d41b02514baf51e7).

  <a id="reading-method-capi_d41b02514baf51e7"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1110)

  **Форма вызова [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1110):**

  ```lm2
  random.pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  Источник: [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [LMX adapter: random.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_81d93aa7abd3d269).

  <a id="reading-method-capi_81d93aa7abd3d269"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1232)

  **Форма вызова [`pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1232):**

  ```lm2
  random.pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_181149d1bb34a207).

  <a id="reading-method-capi_181149d1bb34a207"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1274)

  **Форма вызова [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1274):**

  ```lm2
  random.pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  Источник: [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bccbdb40d991011f).

  <a id="reading-method-capi_bccbdb40d991011f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1238)

  **Форма вызова [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1238):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_20bf3fc909614362).

  <a id="reading-method-capi_20bf3fc909614362"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1244)

  **Форма вызова [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1244):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_eab368e6577f7a93).

  <a id="reading-method-capi_eab368e6577f7a93"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1250)

  **Форма вызова [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1250):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  Источник: [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [LMX adapter: random.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_daea004da0a17b21).

  <a id="reading-method-capi_daea004da0a17b21"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1280)

  **Форма вызова [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1280):**

  ```lm2
  random.pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Реализация в заголовке:** [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  Источник: [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [LMX adapter: random.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1255)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_21511586ac55e9c2).

  <a id="reading-method-capi_21511586ac55e9c2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="purpose-jump"></a>
## Переходы и независимые потоки

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `state` | Состояние, которое переносится вперёд по последовательности; xoshiro хранит четыре 64-битных слова. |
| `delta` | Число шагов перехода PCG. |
| `cur_mult`, `cur_plus` | Множитель и прибавляемая константа линейного перехода состояния. |
| `jump` | Полином перехода xoshiro для выбора далёкого участка последовательности. |

- [`random.lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3492)

  **Форма вызова [`lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3492):**

  ```lm2
  random.xoshiro\lmx_rng_jump(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-61)

  Источник: [lmx_rng.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-12) · [LMX adapter: random.lm2:3487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_f2777f54811d33f3).

  <a id="reading-method-capi_f2777f54811d33f3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3453)

  **Форма вызова [`lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3453):**

  ```lm2
  random.xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
  ```

  **Реализация C:** [scientific_rng.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-164)

  Источник: [lmx_rng.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-14) · [LMX adapter: random.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3444)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_00e5ef6fcc01711f).

  <a id="reading-method-capi_00e5ef6fcc01711f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3426)

  **Форма вызова [`lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3426):**

  ```lm2
  random.xoshiro\lmx_rng_jump_n(input_rng input_jump)
  ```

  **Реализация C:** [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

  Источник: [lmx_rng.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-15) · [LMX adapter: random.lm2:3418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3418) · [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_6c3cf423212f5210).

  <a id="reading-method-capi_6c3cf423212f5210"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3498)

  **Форма вызова [`lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3498):**

  ```lm2
  random.xoshiro\lmx_rng_long_jump(input_rng)
  ```

  **Реализация C:** [scientific_rng.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-93)

  Источник: [lmx_rng.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-13) · [LMX adapter: random.lm2:3487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_xoshiro.ru.md#method-capi_ad1bf3aec6be9f2e).

  <a id="reading-method-capi_ad1bf3aec6be9f2e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2521)

  **Форма вызова [`pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2521):**

  ```lm2
  random.pcg_c\pcg32_advance(input_delta)
  ```

  <a id="worked-capi_a81c2d614052124c"></a>
  **Пример на LMX · `pcg32_advance`**

  Посчитаем вызовы `pcg32_advance` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random.pcg_c\pcg32_advance(delta)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [pcg-global-32.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-50)

  Источник: [pcg_variants.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2497) · [LMX adapter: random.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2517)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_a81c2d614052124c).

  <a id="reading-method-capi_a81c2d614052124c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1747)

  **Форма вызова [`pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1747):**

  ```lm2
  random.pcg_c\pcg64_advance(input_delta)
  ```

  Источник: [pcg_variants.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2503) · [LMX adapter: random.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1743)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_74bbb2706c65b166).

  <a id="reading-method-capi_74bbb2706c65b166"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1782)

  **Форма вызова [`pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1782):**

  ```lm2
  random.pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Источник: [pcg_variants.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-400) · [LMX adapter: random.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1774)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6ccb3ebc25abf562).

  <a id="reading-method-capi_6ccb3ebc25abf562"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2430)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2430):**

  ```lm2
  random.pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-44)

  Источник: [pcg-advance-16.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-33) · [pcg_variants.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-392) · [LMX adapter: random.lm2:2421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2421)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_952fea5211ca5731).

  <a id="reading-method-capi_952fea5211ca5731"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2484)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2484):**

  ```lm2
  random.pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-44)

  Источник: [pcg-advance-32.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-33) · [pcg_variants.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-394) · [LMX adapter: random.lm2:2475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2475)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e000c6683127fa83).

  <a id="reading-method-capi_e000c6683127fa83"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2558)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2558):**

  ```lm2
  random.pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-44)

  Источник: [pcg-advance-64.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-33) · [pcg_variants.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-396) · [LMX adapter: random.lm2:2549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2549)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ca9649cb98eec0d8).

  <a id="reading-method-capi_ca9649cb98eec0d8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2607)

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  **Форма вызова [`pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2607):**

  ```lm2
  random.pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Многоступенчатые function продвижения (переход вперед, возврат назад)

  Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

  Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

  </details>

  **Реализация C:** [pcg-advance-8.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-44)

  Источник: [pcg-advance-8.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-33) · [pcg_variants.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-388) · [LMX adapter: random.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2598)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_99c5fdabb60cd9ad).

  <a id="reading-method-capi_99c5fdabb60cd9ad"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L816)

  **Форма вызова [`pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L816):**

  ```lm2
  random.pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [LMX adapter: random.lm2:810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-810)

  Источник: [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [LMX adapter: random.lm2:810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-810)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_315539de2b3d6c0e).

  <a id="reading-method-capi_315539de2b3d6c0e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L956)

  **Форма вызова [`pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L956):**

  ```lm2
  random.pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [LMX adapter: random.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-950)

  Источник: [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [LMX adapter: random.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-950)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8b99675462eb5062).

  <a id="reading-method-capi_8b99675462eb5062"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1138)

  **Форма вызова [`pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1138):**

  ```lm2
  random.pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [LMX adapter: random.lm2:1132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1132)

  Источник: [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [LMX adapter: random.lm2:1132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4ba60886e68d39f8).

  <a id="reading-method-capi_4ba60886e68d39f8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1290)

  **Форма вызова [`pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1290):**

  ```lm2
  random.pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [LMX adapter: random.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1284)

  Источник: [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [LMX adapter: random.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1284)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_20d8d9d15e88695b).

  <a id="reading-method-capi_20d8d9d15e88695b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1346)

  **Форма вызова [`pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1346):**

  ```lm2
  random.pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [LMX adapter: random.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1340)

  Источник: [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [LMX adapter: random.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_deffe3a4bada7f8c).

  <a id="reading-method-capi_deffe3a4bada7f8c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L822)

  **Форма вызова [`pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L822):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [LMX adapter: random.lm2:810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-810)

  Источник: [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [LMX adapter: random.lm2:810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-810)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d897b771ec04af1f).

  <a id="reading-method-capi_d897b771ec04af1f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L962)

  **Форма вызова [`pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L962):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [LMX adapter: random.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-950)

  Источник: [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [LMX adapter: random.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-950)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e53e067c7ea173f5).

  <a id="reading-method-capi_e53e067c7ea173f5"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1144)

  **Форма вызова [`pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1144):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [LMX adapter: random.lm2:1132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1132)

  Источник: [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [LMX adapter: random.lm2:1132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_bb4ecf84019e8676).

  <a id="reading-method-capi_bb4ecf84019e8676"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1296)

  **Форма вызова [`pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1296):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [LMX adapter: random.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1284)

  Источник: [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [LMX adapter: random.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1284)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_96fbdbd062a37cb8).

  <a id="reading-method-capi_96fbdbd062a37cb8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1352)

  **Форма вызова [`pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1352):**

  ```lm2
  random.pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [LMX adapter: random.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1340)

  Источник: [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [LMX adapter: random.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_12f80f2164a8f7ef).

  <a id="reading-method-capi_12f80f2164a8f7ef"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1410)

  **Форма вызова [`pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1410):**

  ```lm2
  random.pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [LMX adapter: random.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1404)

  Источник: [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [LMX adapter: random.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_fb6f0fc357e43c28).

  <a id="reading-method-capi_fb6f0fc357e43c28"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1474)

  **Форма вызова [`pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1474):**

  ```lm2
  random.pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [LMX adapter: random.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1468)

  Источник: [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [LMX adapter: random.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1468)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3b806ff95a1aed8).

  <a id="reading-method-capi_f3b806ff95a1aed8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1556)

  **Форма вызова [`pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1556):**

  ```lm2
  random.pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [LMX adapter: random.lm2:1550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1550)

  Источник: [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [LMX adapter: random.lm2:1550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1550)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f6815fc60ccf204c).

  <a id="reading-method-capi_f6815fc60ccf204c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1626)

  **Форма вызова [`pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1626):**

  ```lm2
  random.pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [LMX adapter: random.lm2:1620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1620)

  Источник: [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [LMX adapter: random.lm2:1620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1620)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_567e0a12ff144f9b).

  <a id="reading-method-capi_567e0a12ff144f9b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1660)

  **Форма вызова [`pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1660):**

  ```lm2
  random.pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [LMX adapter: random.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1654)

  Источник: [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [LMX adapter: random.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1654)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ba3a420e673fe4d9).

  <a id="reading-method-capi_ba3a420e673fe4d9"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L828)

  **Форма вызова [`pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L828):**

  ```lm2
  random.pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [LMX adapter: random.lm2:810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-810)

  Источник: [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [LMX adapter: random.lm2:810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-810)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_69deb3aedcc47a74).

  <a id="reading-method-capi_69deb3aedcc47a74"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L968)

  **Форма вызова [`pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L968):**

  ```lm2
  random.pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [LMX adapter: random.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-950)

  Источник: [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [LMX adapter: random.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-950)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c1e9a8ea276336ee).

  <a id="reading-method-capi_c1e9a8ea276336ee"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1150)

  **Форма вызова [`pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1150):**

  ```lm2
  random.pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [LMX adapter: random.lm2:1132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1132)

  Источник: [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [LMX adapter: random.lm2:1132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f540f6cf940007db).

  <a id="reading-method-capi_f540f6cf940007db"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1302)

  **Форма вызова [`pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1302):**

  ```lm2
  random.pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [LMX adapter: random.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1284)

  Источник: [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [LMX adapter: random.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1284)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_39209439ad62d786).

  <a id="reading-method-capi_39209439ad62d786"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1358)

  **Форма вызова [`pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1358):**

  ```lm2
  random.pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
  ```

  **Реализация в заголовке:** [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [LMX adapter: random.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1340)

  Источник: [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [LMX adapter: random.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e2a529dfc44bc698).

  <a id="reading-method-capi_e2a529dfc44bc698"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

Последовательность Sobol используется для равномерного покрытия многомерной области. Размерность и состояние последовательности задаются явно; целочисленные вспомогательные операции описаны рядом.

| Аргументы | Назначение и использование |
| --- | --- |
| `dim_num`, `m`, `quasi` | Размерность последовательности и выходной вектор с одной координатой на измерение. |
| `seed`, `skip` | Изменяемый номер точки либо число пропускаемых начальных точек. |
| `n`, `table` | Число точек и таблица результата размерности dim×n. |
| `i1`, `i2`, `b`, `c` | Целые аргументы вспомогательных битовых/арифметических операций. |

- [`random.lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3251)

  **Пример LMX:**

  ```lm2
  random.sobol\lmx_sobol_i4_bit_hi1(1024)
  ```

  Ожидаемый результат — `11`.

  **Форма вызова [`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3251):**

  ```lm2
  random.sobol\lmx_sobol_i4_bit_hi1(input_n)
  ```

  **Реализация C:** [sobol_c99.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-36)

  Источник: [lmx_sobol.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-8) · [LMX adapter: random.lm2:3245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3245) · [sobol_c99.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_e2f2b23ce8df5e52).

  <a id="reading-method-capi_e2f2b23ce8df5e52"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3256)

  **Форма вызова [`lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3256):**

  ```lm2
  random.sobol\lmx_sobol_i4_bit_lo0(input_n)
  ```

  **Реализация C:** [sobol_c99.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-105)

  Источник: [lmx_sobol.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-9) · [LMX adapter: random.lm2:3245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3245) · [sobol_c99.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_4293619bb2990ed0).

  <a id="reading-method-capi_4293619bb2990ed0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3328)

  **Форма вызова [`lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3328):**

  ```lm2
  random.sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
  ```

  **Реализация C:** [sobol_c99.c:28523](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28523)

  Источник: [lmx_sobol.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-10) · [LMX adapter: random.lm2:3319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_21a3a5887bf50a42).

  <a id="reading-method-capi_21a3a5887bf50a42"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

  <a id="scenario-more_science_sobol_square_samples"></a>
  **Первые точки последовательности Соболя**

  Построим четыре двумерные точки Соболя для воспроизводимого обхода единичного квадрата. Начальный индекс 0 включает начало координат.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  SobolSquareSamples:
      return: int
      run:
          seed :int 0
          point :[2]float
          expected :[8]float [0, 0, 0.5, 0.5, 0.75, 0.25, 0.25, 0.75]
          i :int 0
          while: i < 4
              random.lmx_sobol_i4_sobol(2 @seed @point[0])
              Standard\assert(point[0] = expected[2 * i] && point[1] = expected[2 * i + 1])
              i := i + 1
          Standard\assert(seed = 4)
          Standard\puts("Sobol points = (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75)")
          return: 0
  ```

  Последовательность начинается точками (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75); индекс следующей точки равен 4.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.lm3&lang=ru&ref=main#line-1)

- [`random.lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3241)

  **Форма вызова [`lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3241):**

  ```lm2
  random.sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
  ```

  <a id="worked-capi_eaecd999e5c8238f"></a>
  **Пример на LMX · `lmx_sobol_i4_sobol_generate`**

  Сохраним адрес, возвращённый `lmx_sobol_i4_sobol_generate`, и проверим его перед обращением к данным.

  ```lm2
  address :@float random.sobol\lmx_sobol_i4_sobol_generate(m n skip)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [sobol_c99.c:28537](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28537)

  Источник: [lmx_sobol.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-11) · [LMX adapter: random.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_eaecd999e5c8238f).

  <a id="reading-method-capi_eaecd999e5c8238f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3314)

  **Форма вызова [`lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3314):**

  ```lm2
  random.sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
  ```

  **Реализация C:** [sobol_c99.c:13893](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13893)

  Источник: [lmx_sobol.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-12) · [LMX adapter: random.lm2:3306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3306) · [sobol_c99.c:13944](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_1bb9e7eb8ef21eb4).

  <a id="reading-method-capi_1bb9e7eb8ef21eb4"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3282)

  **Форма вызова [`lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3282):**

  ```lm2
  random.sobol\lmx_sobol_i8_bit_hi1(input_n)
  ```

  **Реализация C:** [sobol_c99.c:13991](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13991)

  Источник: [lmx_sobol.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-14) · [LMX adapter: random.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_4bf5803722066863).

  <a id="reading-method-capi_4bf5803722066863"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3287)

  **Форма вызова [`lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3287):**

  ```lm2
  random.sobol\lmx_sobol_i8_bit_lo0(input_n)
  ```

  **Реализация C:** [sobol_c99.c:14060](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-14060)

  Источник: [lmx_sobol.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-15) · [LMX adapter: random.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_6aec9f78144493d4).

  <a id="reading-method-capi_6aec9f78144493d4"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3267)

  **Форма вызова [`lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3267):**

  ```lm2
  random.sobol\lmx_sobol_i8_max(input_i1 input_i2)
  ```

  **Реализация C:** [sobol_c99.c:27858](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27858)

  Источник: [lmx_sobol.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-16) · [LMX adapter: random.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_5d89d35b53330372).

  <a id="reading-method-capi_5d89d35b53330372"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3273)

  **Форма вызова [`lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3273):**

  ```lm2
  random.sobol\lmx_sobol_i8_min(input_i1 input_i2)
  ```

  **Реализация C:** [sobol_c99.c:27897](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27897)

  Источник: [lmx_sobol.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-17) · [LMX adapter: random.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_c7432dabe4d0b62b).

  <a id="reading-method-capi_c7432dabe4d0b62b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3342)

  **Форма вызова [`lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3342):**

  ```lm2
  random.sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
  ```

  **Реализация C:** [sobol_c99.c:28530](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28530)

  Источник: [lmx_sobol.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-18) · [LMX adapter: random.lm2:3333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_ecc1af41f18c7ad4).

  <a id="reading-method-capi_ecc1af41f18c7ad4"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3230)

  **Форма вызова [`lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3230):**

  ```lm2
  random.sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
  ```

  **Реализация C:** [sobol_c99.c:28546](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28546)

  Источник: [lmx_sobol.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-19) · [LMX adapter: random.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_a3d3f56dd0689856).

  <a id="reading-method-capi_a3d3f56dd0689856"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3357)

  **Форма вызова [`lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3357):**

  ```lm2
  random.sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
  ```

  **Реализация C:** [sobol_c99.c:27936](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27936)

  Источник: [lmx_sobol.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-20) · [LMX adapter: random.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3347) · [sobol_c99.c:27989](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_1fb22e8da2737599).

  <a id="reading-method-capi_1fb22e8da2737599"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3209)

  **Форма вызова [`lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3209):**

  ```lm2
  random.sobol\lmx_sobol_r4_nint(input_x)
  ```

  **Реализация C:** [sobol_c99.c:28034](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28034)

  Источник: [lmx_sobol.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-22) · [LMX adapter: random.lm2:3204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3204) · [sobol_c99.c:28069](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28069)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_ee6516435c4caafb).

  <a id="reading-method-capi_ee6516435c4caafb"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3378)

  **Форма вызова [`lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3378):**

  ```lm2
  random.sobol\lmx_sobol_r4_uniform_01(input_seed)
  ```

  **Реализация C:** [sobol_c99.c:28089](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28089)

  Источник: [lmx_sobol.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-23) · [LMX adapter: random.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3372) · [sobol_c99.c:28154](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_7b372a982e3c3a3b).

  <a id="reading-method-capi_7b372a982e3c3a3b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3199)

  **Форма вызова [`lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3199):**

  ```lm2
  random.sobol\lmx_sobol_r8_nint(input_x)
  ```

  **Реализация C:** [sobol_c99.c:28190](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28190)

  Источник: [lmx_sobol.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-25) · [LMX adapter: random.lm2:3194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3194) · [sobol_c99.c:28225](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_9703ea58babe1d68).

  <a id="reading-method-capi_9703ea58babe1d68"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3368)

  **Форма вызова [`lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3368):**

  ```lm2
  random.sobol\lmx_sobol_r8_uniform_01(input_seed)
  ```

  **Реализация C:** [sobol_c99.c:28245](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28245)

  Источник: [lmx_sobol.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-26) · [LMX adapter: random.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3362) · [sobol_c99.c:28310](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_0de5ce3d6c26ad63).

  <a id="reading-method-capi_0de5ce3d6c26ad63"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3301)

  **Форма вызова [`lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3301):**

  ```lm2
  random.sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
  ```

  **Реализация C:** [sobol_c99.c:28346](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28346)

  Источник: [lmx_sobol.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-28) · [LMX adapter: random.lm2:3292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3292) · [sobol_c99.c:28374](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_31fbb99a05d7ccf8).

  <a id="reading-method-capi_31fbb99a05d7ccf8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3219)

  **Форма вызова [`lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3219):**

  ```lm2
  random.sobol\lmx_sobol_tau_sobol(input_dim_num)
  ```

  **Реализация C:** [sobol_c99.c:28398](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28398)

  Источник: [lmx_sobol.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-30) · [LMX adapter: random.lm2:3214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3214) · [sobol_c99.c:28468](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_336debb95638c716).

  <a id="reading-method-capi_336debb95638c716"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Пример на LMX · `lmx_sobol_i4_bit_hi1`

Сколько двоичных разрядов нужно для числа 1024? Позиции считаются с единицы от младшего разряда.

```lm2
BitWidth:
    return: int
    run:
        number :int 1024
        return: random.sobol\lmx_sobol_i4_bit_hi1(number)
```

1024 равно двум в десятой степени, поэтому старшая единица находится на позиции 11. Для нуля функция возвращает 0.

[`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/help/base_sobol.ru.md#method-capi_e2f2b23ce8df5e52) · [Исходные данные](../../docs/core_catalog/bindings/base_sobol.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/base_sobol.help.lm2#L54)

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

- [`random.crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L136)

  Выделите и инициализируйте context SHA-256 .

  **Форма вызова [`apr_crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L136):**

  ```lm2
  random.apr\crypto_sha256_new(input_p)
  ```

  **Реализация C:** [sha2_glue.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fsha2_glue.c&lang=ru#line-38)

  Источник: [apr_random.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-56) · [LMX adapter: random.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-130) · [apr_random.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-60) · [LMX adapter: random.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2138d1aa91721d2c).

  <a id="reading-method-capi_2138d1aa91721d2c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L86)

  Смешайте пулы случайностей.

  **Форма вызова [`apr_random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L86):**

  ```lm2
  random.apr\random_add_entropy(input_g input_entropy_ input_bytes)
  ```

  **Реализация C:** [apr_random.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-226)

  Источник: [apr_random.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-83) · [LMX adapter: random.lm2:77](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-77) · [apr_random.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-89) · [LMX adapter: random.lm2:77](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-77)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4a8a1d1159d364bb).

  <a id="reading-method-capi_4a8a1d1159d364bb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L159)

  Смешайте пулы случайностей после разветвления. Вызовите это в дочернем элементе после разветвления, чтобы смешать пулы случайности. Обратите внимание, что, как правило, плохая идея разветвлять процесс с настоящим PRNG — лучше иметь PRNG снаружи и получать случайность оттуда. Однако, если вам действительно необходимо это сделать, вам следует передать всю свою энтропию всем PRNG — не волнуйтесь, они не будут давать одинаковый результат. Обратите внимание, что apr_proc_fork() вызывает это за вас, поэтому только странные приложения могут вызывать его сами.

  **Форма вызова [`apr_random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L159):**

  ```lm2
  random.apr\random_after_fork(input_proc)
  ```

  **Реализация C:** [apr_random.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-175)

  Источник: [apr_random.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-132) · [LMX adapter: random.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-151) · [apr_random.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-145) · [LMX adapter: random.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2a4868e783cf5acd).

  <a id="reading-method-capi_2a4868e783cf5acd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_barrier`](../../docs/core_catalog/bindings/random.lm2#L169)

  Гарантирует, что E bit условной энтропии смешиваются с PRNG перед извлечением дальнейшей случайности.

  **Форма вызова [`apr_random_barrier`](../../docs/core_catalog/bindings/random.lm2#L169):**

  ```lm2
  random.apr\random_barrier(input_g)
  ```

  **Реализация C:** [apr_random.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-308)

  Источник: [apr_random.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-111) · [LMX adapter: random.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-164) · [apr_random.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-116) · [LMX adapter: random.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8359bf13a12286fe).

  <a id="reading-method-capi_8359bf13a12286fe"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_init`](../../docs/core_catalog/bindings/random.lm2#L125)

  Инициализируйте состояние PRNG.

  **Форма вызова [`apr_random_init`](../../docs/core_catalog/bindings/random.lm2#L125):**

  ```lm2
  random.apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
  ```

  **Реализация C:** [apr_random.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-106)

  Источник: [apr_random.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-65) · [LMX adapter: random.lm2:114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-114) · [apr_random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-73) · [LMX adapter: random.lm2:114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9d1d43dd36251ef3).

  <a id="reading-method-capi_9d1d43dd36251ef3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L101)

  Генерировать криптографически небезопасные случайные byte.

  **Форма вызова [`apr_random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L101):**

  ```lm2
  random.apr\random_insecure_bytes(input_g input_random input_bytes)
  ```

  **Реализация C:** [apr_random.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-298)

  Источник: [apr_random.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-92) · [LMX adapter: random.lm2:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-91) · [apr_random.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-98) · [LMX adapter: random.lm2:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_943dbc67fa2274c0).

  <a id="reading-method-capi_943dbc67fa2274c0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L179)

  Верните APR_SUCCESS, если PRNG заполнен достаточным количеством данных, и APR_ENOTENOUGHENTROPY в противном случае.

  **Форма вызова [`apr_random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L179):**

  ```lm2
  random.apr\random_insecure_ready(input_r)
  ```

  **Реализация C:** [apr_random.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-321)

  Источник: [apr_random.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-125) · [LMX adapter: random.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-173) · [apr_random.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-130) · [LMX adapter: random.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7097c4b924104409).

  <a id="reading-method-capi_7097c4b924104409"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`random.random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L109)

  Генерируйте криптографически безопасные случайные byte.

  **Форма вызова [`apr_random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L109):**

  ```lm2
  random.apr\random_secure_bytes(input_g input_random input_bytes)
  ```

  **Реализация C:** [apr_random.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-288)

  Источник: [apr_random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-102) · [LMX adapter: random.lm2:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-91) · [apr_random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-108) · [LMX adapter: random.lm2:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7326c957fecf2a12).

  <a id="reading-method-capi_7326c957fecf2a12"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L185)

  Верните APR_SUCCESS, если криптографический PRNG заполнен достаточным количеством данных, в противном случае — APR_ENOTENOUGHENTROPY.

  **Форма вызова [`apr_random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L185):**

  ```lm2
  random.apr\random_secure_ready(input_r)
  ```

  **Реализация C:** [apr_random.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-314)

  Источник: [apr_random.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-118) · [LMX adapter: random.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-173) · [apr_random.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-123) · [LMX adapter: random.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_17be0c1ef0ac75b6).

  <a id="reading-method-capi_17be0c1ef0ac75b6"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`random.random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L146)

  Выделите и инициализируйте (apr_crypto_sha256_new) новое состояние PRNG.

  **Форма вызова [`apr_random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L146):**

  ```lm2
  random.apr\random_standard_new(input_p)
  ```

  **Реализация C:** [apr_random.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=ru#line-188)

  Источник: [apr_random.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-77) · [LMX adapter: random.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-140) · [apr_random.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=ru#line-81) · [LMX adapter: random.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4ea98b6c7ecb778).

  <a id="reading-method-capi_f4ea98b6c7ecb778"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`random.mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L690)

  Добавляет источник энтропии в опрос (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_MAX_SOURCES.

  **Форма вызова [`mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L690):**

  ```lm2
  random.mbedtls\mbedtls_entropy_add_source(input_ctx input_f_source input_p_source input_threshold input_strong)
  ```

  **Реализация C:** [entropy.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-86)

  Источник: [entropy.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-144) · [LMX adapter: random.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-673) · [entropy.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-161) · [LMX adapter: random.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-673)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d3d17acfdede26c4).

  <a id="reading-method-capi_d3d17acfdede26c4"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L718)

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

  **Форма вызова [`mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L718):**

  ```lm2
  random.mbedtls\mbedtls_entropy_free(input_ctx)
  ```

  **Реализация C:** [entropy.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-62)

  Источник: [entropy.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-137) · [LMX adapter: random.lm2:713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-713) · [entropy.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-142) · [LMX adapter: random.lm2:713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-713)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec8c19fe5c92e88d).

  <a id="reading-method-capi_ec8c19fe5c92e88d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L629)

  Извлечение энтропии из аккумулятора (максимальная длина: MBEDTLS_ENTROPY_BLOCK_SIZE) (thread-safe, если MBEDTLS_THREADING_C включен)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L629):**

  ```lm2
  random.mbedtls\mbedtls_entropy_func(input_data input_output input_len)
  ```

  **Реализация C:** [entropy.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-270)

  Источник: [entropy.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-175) · [LMX adapter: random.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-617) · [entropy.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-186) · [LMX adapter: random.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97ebd74f82ebc8e2).

  <a id="reading-method-capi_97ebd74f82ebc8e2"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L702)

  Запустить дополнительный опрос сбора данных для аккумулятора (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L702):**

  ```lm2
  random.mbedtls\mbedtls_entropy_gather(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe оболочка для entropy_gather_internal()

  </details>

  **Реализация C:** [entropy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-249)

  Источник: [entropy.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-246) · [entropy.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-165) · [LMX adapter: random.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_50add35ac93435e8).

  <a id="reading-method-capi_50add35ac93435e8"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L724)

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

  **Форма вызова [`mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L724):**

  ```lm2
  random.mbedtls\mbedtls_entropy_init(input_ctx)
  ```

  **Реализация C:** [entropy.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-27)

  Источник: [entropy.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-130) · [LMX adapter: random.lm2:713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-713) · [entropy.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-135) · [LMX adapter: random.lm2:713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-713)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_966a304ceb121f16).

  <a id="reading-method-capi_966a304ceb121f16"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L605)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L605):**

  ```lm2
  random.mbedtls\mbedtls_entropy_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот модуль самотестирования также вызывает энтропийное самотестирование mbedtls_entropy_source_self_test();

  Фактическое качество энтропии сложно проверить, но мы можем, по крайней мере, проверить, что function не вызывают ошибок и записывают в buffer правильный объем данных.

  </details>

  **Реализация C:** [entropy.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-603)

  Источник: [entropy.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-598) · [entropy.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-242) · [LMX adapter: random.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_568c5855cf473421).

  <a id="reading-method-capi_568c5855cf473421"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L612)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L612):**

  ```lm2
  random.mbedtls\mbedtls_entropy_source_self_test(input_verbose)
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

  Источник: [entropy.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-539) · [entropy.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-253) · [LMX adapter: random.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_579e218801dfb961).

  <a id="reading-method-capi_579e218801dfb961"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L668)

  Добавьте данные в аккумулятор вручную (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L668):**

  ```lm2
  random.mbedtls\mbedtls_entropy_update_manual(input_ctx input_data input_len)
  ```

  **Реализация C:** [entropy.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-173)

  Источник: [entropy.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-188) · [LMX adapter: random.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-657) · [entropy.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-198) · [LMX adapter: random.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_089ed8b52c65daa4).

  <a id="reading-method-capi_089ed8b52c65daa4"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L709)

  Запустите обновление начального файла в NV, используя текущий пул энтропии.

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L709):**

  ```lm2
  random.mbedtls\mbedtls_entropy_update_nv_seed(input_ctx)
  ```

  **Реализация C:** [entropy.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-383)

  Источник: [entropy.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-202) · [LMX adapter: random.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-695) · [entropy.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-210) · [LMX adapter: random.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0a373dd05bf750d8).

  <a id="reading-method-capi_0a373dd05bf750d8"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L644)

  Прочитайте и обновите исходный файл. К этому instance добавляется начальное значение. Из исходного файла считывается не более MBEDTLS_ENTROPY_MAX_SEED_SIZE byte. Остальное игнорируется.

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR в случае ошибки файла, MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Форма вызова [`mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L644):**

  ```lm2
  random.mbedtls\mbedtls_entropy_update_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [entropy.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-442)

  Источник: [entropy.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-226) · [LMX adapter: random.lm2:634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-634) · [entropy.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-238) · [LMX adapter: random.lm2:634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-634)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_12f632056d46028a).

  <a id="reading-method-capi_12f632056d46028a"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L652)

  Написать исходный файл

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR в случае ошибки файла или MBEDTLS_ERR_ENTROPY_SOURCE_FAILED.

  **Форма вызова [`mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L652):**

  ```lm2
  random.mbedtls\mbedtls_entropy_write_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [entropy.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=ru#line-406)

  Источник: [entropy.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-214) · [LMX adapter: random.lm2:634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-634) · [entropy.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-224) · [LMX adapter: random.lm2:634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-634)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e23c84f9aa8139a6).

  <a id="reading-method-capi_e23c84f9aa8139a6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`random.randombytes`](../../docs/core_catalog/bindings/random.lm2#L485)

  -- Интерфейс совместимости с NaCl --

  **Форма вызова [`randombytes`](../../docs/core_catalog/bindings/random.lm2#L485):**

  ```lm2
  random.libsodium\randombytes(input_buf input_buf_len)
  ```

  **Реализация C:** [randombytes.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-194)

  Источник: [randombytes.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-62) · [LMX adapter: random.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-478) · [randombytes.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-65) · [LMX adapter: random.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7b510d3d3aada5a0).

  <a id="reading-method-capi_7b510d3d3aada5a0"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L496)

  **Форма вызова [`randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L496):**

  ```lm2
  random.libsodium\randombytes_buf(input_buf input_size)
  ```

  <a id="worked-capi_74b85365313baa3d"></a>
  **Пример на LMX · `randombytes_buf`**

  Фрагмент инициализирует libsodium и заполняет key тридцатью двумя bytes.

  ```lm2
  crypto.libsodium\init()
  key :[32]uchar
  random.libsodium\randombytes_buf(@key[0] 32)
  ```

  Library заполняет buffer непредсказуемыми bytes. Вводить собственный seed из времени или номера процесса для этой операции не требуется.

  **Реализация C:** [randombytes.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-151)

  Источник: [randombytes.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-35) · [LMX adapter: random.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-490)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_74b85365313baa3d).

  <a id="reading-method-capi_74b85365313baa3d"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L510)

  **Форма вызова [`randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L510):**

  ```lm2
  random.libsodium\randombytes_buf_deterministic(input_buf input_size input_seed)
  ```

  **Реализация C:** [randombytes.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-160)

  Источник: [randombytes.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-39) · [LMX adapter: random.lm2:501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fc17fa4684b3cc68).

  <a id="reading-method-capi_fc17fa4684b3cc68"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L527)

  **Форма вызова [`randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L527):**

  ```lm2
  random.libsodium\randombytes_close()
  ```

  **Реализация C:** [randombytes.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-185)

  Источник: [randombytes.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-53) · [LMX adapter: random.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b7ffeccd4b7a8b99).

  <a id="reading-method-capi_b7ffeccd4b7a8b99"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L519)

  **Форма вызова [`randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L519):**

  ```lm2
  random.libsodium\randombytes_implementation_name()
  ```

  **Реализация C:** [randombytes.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-105)

  Источник: [randombytes.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-60) · [LMX adapter: random.lm2:514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cb11e2acdde2aa59).

  <a id="reading-method-capi_cb11e2acdde2aa59"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L543)

  **Форма вызова [`randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L543):**

  ```lm2
  random.libsodium\randombytes_random()
  ```

  **Реализация C:** [randombytes.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-112)

  Источник: [randombytes.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-44) · [LMX adapter: random.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7bc7907883e6a844).

  <a id="reading-method-capi_7bc7907883e6a844"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L535)

  **Форма вызова [`randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L535):**

  ```lm2
  random.libsodium\randombytes_seedbytes()
  ```

  **Реализация C:** [randombytes.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-179)

  Источник: [randombytes.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-32) · [LMX adapter: random.lm2:530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f32bb24173b1fc87).

  <a id="reading-method-capi_f32bb24173b1fc87"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L561)

  **Форма вызова [`randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L561):**

  ```lm2
  random.libsodium\randombytes_set_implementation(input_impl)
  ```

  **Реализация C:** [randombytes.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-98)

  Источник: [randombytes.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-56) · [LMX adapter: random.lm2:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-555)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f6d31744785b325a).

  <a id="reading-method-capi_f6d31744785b325a"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L550)

  **Форма вызова [`randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L550):**

  ```lm2
  random.libsodium\randombytes_stir()
  ```

  **Реализация C:** [randombytes.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-119)

  Источник: [randombytes.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-50) · [LMX adapter: random.lm2:546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48a83c6137a1c246).

  <a id="reading-method-capi_48a83c6137a1c246"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`random.randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L473)

  **Форма вызова [`randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L473):**

  ```lm2
  random.libsodium\randombytes_uniform(input_upper_bound)
  ```

  <a id="worked-capi_3e4b0ab1000ae1ad"></a>
  **Пример на LMX · `randombytes_uniform`**

  Выберем случайный номер места в ряду из двенадцати кресел. Нумерация начинается с единицы.

  ```lm2
  uint32_t:
      seats := 12
      index := random.libsodium\randombytes_uniform(seats)
      seat := index + 1
  ```

  Верхняя граница исключена, поэтому `index` лежит между 0 и 11. После прибавления единицы получим номер от 1 до 12.

  **Реализация C:** [randombytes.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=ru#line-128)

  Источник: [randombytes.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=ru#line-47) · [LMX adapter: random.lm2:468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e4b0ab1000ae1ad).

  <a id="reading-method-capi_3e4b0ab1000ae1ad"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

<a id="purpose-state"></a>
## Преобразования состояния

Здесь преобразуется код состояния или выходное слово генератора. Чистое выходное преобразование принимает значение состояния и возвращает число; продвижение генератора выполняют отдельные методы шага.


<a id="family-pcg-mcg-3"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random.pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1903)

  **Форма вызова [`pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1903):**

  ```lm2
  random.pcg_c\pcg_mcg_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [LMX adapter: random.lm2:1899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1899)

  Источник: [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [LMX adapter: random.lm2:1899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1899)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2ea24c83e6ecc7c5).

  <a id="reading-method-capi_2ea24c83e6ecc7c5"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1988)

  **Форма вызова [`pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1988):**

  ```lm2
  random.pcg_c\pcg_mcg_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [LMX adapter: random.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1984)

  Источник: [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [LMX adapter: random.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1984)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cf7c92c6cc9c9138).

  <a id="reading-method-capi_cf7c92c6cc9c9138"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2070)

  **Форма вызова [`pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2070):**

  ```lm2
  random.pcg_c\pcg_mcg_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [LMX adapter: random.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2066)

  Источник: [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [LMX adapter: random.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2066)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_d590edc412813fd1).

  <a id="reading-method-capi_d590edc412813fd1"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2179)

  **Форма вызова [`pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2179):**

  ```lm2
  random.pcg_c\pcg_mcg_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [LMX adapter: random.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2175)

  Источник: [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [LMX adapter: random.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2175)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_af098140c81eb9d2).

  <a id="reading-method-capi_af098140c81eb9d2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2209)

  **Форма вызова [`pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2209):**

  ```lm2
  random.pcg_c\pcg_mcg_8_step_r(input_rng)
  ```

  <a id="worked-capi_f45dd730f271d06a"></a>
  **Пример на LMX · `pcg_mcg_8_step_r`**

  Посчитаем вызовы `pcg_mcg_8_step_r` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random.pcg_c\pcg_mcg_8_step_r(rng)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [LMX adapter: random.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2205)

  Источник: [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [LMX adapter: random.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2205)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f45dd730f271d06a).

  <a id="reading-method-capi_f45dd730f271d06a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-single-3"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random.pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1908)

  **Форма вызова [`pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1908):**

  ```lm2
  random.pcg_c\pcg_oneseq_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [LMX adapter: random.lm2:1899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1899)

  Источник: [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [LMX adapter: random.lm2:1899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1899)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_271d42e3b592bafb).

  <a id="reading-method-capi_271d42e3b592bafb"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1993)

  **Форма вызова [`pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1993):**

  ```lm2
  random.pcg_c\pcg_oneseq_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [LMX adapter: random.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1984)

  Источник: [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [LMX adapter: random.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1984)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_0560a6c6972facd6).

  <a id="reading-method-capi_0560a6c6972facd6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2075)

  **Форма вызова [`pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2075):**

  ```lm2
  random.pcg_c\pcg_oneseq_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [LMX adapter: random.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2066)

  Источник: [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [LMX adapter: random.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2066)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_40441bda36c931a8).

  <a id="reading-method-capi_40441bda36c931a8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2184)

  **Форма вызова [`pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2184):**

  ```lm2
  random.pcg_c\pcg_oneseq_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [LMX adapter: random.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2175)

  Источник: [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [LMX adapter: random.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2175)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9aab5cfec310b5c3).

  <a id="reading-method-capi_9aab5cfec310b5c3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2216)

  function для развития базового LCG, по одной версии для каждого размера и каждого стиля. Эти function считаются получастными. Редко есть веская причина позвонить им напрямую.

  **Форма вызова [`pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2216):**

  ```lm2
  random.pcg_c\pcg_oneseq_8_step_r(input_rng)
  ```

  <a id="worked-capi_6f62801bec8a7cc0"></a>
  **Пример на LMX · `pcg_oneseq_8_step_r`**

  Посчитаем вызовы `pcg_oneseq_8_step_r` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random.pcg_c\pcg_oneseq_8_step_r(rng)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [LMX adapter: random.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2205)

  Источник: [pcg_variants.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-404) · [LMX adapter: random.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2205) · [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [LMX adapter: random.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2205)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6f62801bec8a7cc0).

  <a id="reading-method-capi_6f62801bec8a7cc0"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-common-3"></a>
### PCG: общие преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `state` | Числовое состояние, преобразуемое output-функцией PCG; оно передаётся значением. |
| `value`, `rot` | Битовое слово и число позиций циклического вращения. |

- [`random.pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1791)

  **Форма вызова [`pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1791):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  Источник: [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_18c52caf12dae04a).

  <a id="reading-method-capi_18c52caf12dae04a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2440)

  RXS М

  **Форма вызова [`pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2440):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_16_8(input_state)
  ```

  <a id="worked-capi_91cf6ca547688e22"></a>
  **Пример на LMX · `pcg_output_rxs_m_16_8`**

  Сверим ответ `pcg_output_rxs_m_16_8` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint8_t random.pcg_c\pcg_output_rxs_m_16_8(state)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434)

  Источник: [pcg_variants.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-206) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434) · [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_91cf6ca547688e22).

  <a id="reading-method-capi_91cf6ca547688e22"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2493)

  **Форма вызова [`pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2493):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_32_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [LMX adapter: random.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2488)

  Источник: [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [LMX adapter: random.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2488)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7100709028e7f878).

  <a id="reading-method-capi_7100709028e7f878"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2567)

  **Форма вызова [`pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2567):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  Источник: [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c37a96102b2e7d45).

  <a id="reading-method-capi_c37a96102b2e7d45"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1765)

  **Форма вызова [`pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1765):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [LMX adapter: random.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1760)

  Источник: [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [LMX adapter: random.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1760)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_76431fc0c0fa7b9e).

  <a id="reading-method-capi_76431fc0c0fa7b9e"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2417)

  **Форма вызова [`pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2417):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [LMX adapter: random.lm2:2412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2412)

  Источник: [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [LMX adapter: random.lm2:2412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2412)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9ededd30c47967fe).

  <a id="reading-method-capi_9ededd30c47967fe"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2471)

  **Форма вызова [`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2471):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [LMX adapter: random.lm2:2466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2466)

  Источник: [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [LMX adapter: random.lm2:2466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2466)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29228789d5154372).

  <a id="reading-method-capi_29228789d5154372"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2539)

  **Форма вызова [`pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2539):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [LMX adapter: random.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2534)

  Источник: [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [LMX adapter: random.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2534)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3bd9cf6d602ee7f).

  <a id="reading-method-capi_f3bd9cf6d602ee7f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2594)

  RXS М XS

  **Форма вызова [`pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2594):**

  ```lm2
  random.pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [LMX adapter: random.lm2:2588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2588)

  Источник: [pcg_variants.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-168) · [LMX adapter: random.lm2:2588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2588) · [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [LMX adapter: random.lm2:2588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2588)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_cbf4b3b1f4a1a21c).

  <a id="reading-method-capi_cbf4b3b1f4a1a21c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1796)

  **Форма вызова [`pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1796):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rr_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  Источник: [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_626247e930ffe1e3).

  <a id="reading-method-capi_626247e930ffe1e3"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2446)

  XSH RR

  **Форма вызова [`pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2446):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rr_16_8(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434)

  Источник: [pcg_variants.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-144) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434) · [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_8b03f2d50c489aff).

  <a id="reading-method-capi_8b03f2d50c489aff"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2498)

  **Форма вызова [`pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2498):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rr_32_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [LMX adapter: random.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2488)

  Источник: [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [LMX adapter: random.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2488)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3db0da1708211245).

  <a id="reading-method-capi_3db0da1708211245"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2572)

  **Форма вызова [`pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2572):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rr_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  Источник: [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_08b3bd63c21be8b8).

  <a id="reading-method-capi_08b3bd63c21be8b8"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1801)

  **Форма вызова [`pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1801):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rs_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  Источник: [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_939e7300341cad1b).

  <a id="reading-method-capi_939e7300341cad1b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2452)

  XSH RS

  **Форма вызова [`pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2452):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rs_16_8(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434)

  Источник: [pcg_variants.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-119) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434) · [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [LMX adapter: random.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2434)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_da6e315c62fef63b).

  <a id="reading-method-capi_da6e315c62fef63b"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2503)

  **Форма вызова [`pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2503):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rs_32_16(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [LMX adapter: random.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2488)

  Источник: [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [LMX adapter: random.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2488)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_defddfcd18dc2c4f).

  <a id="reading-method-capi_defddfcd18dc2c4f"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2577)

  **Форма вызова [`pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2577):**

  ```lm2
  random.pcg_c\pcg_output_xsh_rs_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  Источник: [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_db76e632941d62d6).

  <a id="reading-method-capi_db76e632941d62d6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1806)

  **Форма вызова [`pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1806):**

  ```lm2
  random.pcg_c\pcg_output_xsl_rr_128_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  Источник: [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e2eb4f9fe839ea5a).

  <a id="reading-method-capi_e2eb4f9fe839ea5a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2583)

  XSL RR (определен только для >= bit 64)

  **Форма вызова [`pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2583):**

  ```lm2
  random.pcg_c\pcg_output_xsl_rr_64_32(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  Источник: [pcg_variants.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-234) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562) · [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [LMX adapter: random.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2562)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_465cc051c3a7faf9).

  <a id="reading-method-capi_465cc051c3a7faf9"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1770)

  **Форма вызова [`pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1770):**

  ```lm2
  random.pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [LMX adapter: random.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1760)

  Источник: [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [LMX adapter: random.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1760)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_df650bdff5ac8312).

  <a id="reading-method-capi_df650bdff5ac8312"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2545)

  XSL RR RR (определен только для >= bit 64)

  **Форма вызова [`pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2545):**

  ```lm2
  random.pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
  ```

  **Реализация в заголовке:** [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [LMX adapter: random.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2534)

  Источник: [pcg_variants.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-250) · [LMX adapter: random.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2534) · [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [LMX adapter: random.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2534)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_26d668aa85cf7482).

  <a id="reading-method-capi_26d668aa85cf7482"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L776)

  **Форма вызова [`pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L776):**

  ```lm2
  random.pcg_c\pcg_rotr_128(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [LMX adapter: random.lm2:769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-769)

  Источник: [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [LMX adapter: random.lm2:769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-769)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_9c57dc7331564dea).

  <a id="reading-method-capi_9c57dc7331564dea"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1684)

  **Форма вызова [`pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1684):**

  ```lm2
  random.pcg_c\pcg_rotr_16(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [LMX adapter: random.lm2:1677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1677)

  Источник: [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [LMX adapter: random.lm2:1677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1677)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_62d6371796764174).

  <a id="reading-method-capi_62d6371796764174"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1696)

  **Форма вызова [`pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1696):**

  ```lm2
  random.pcg_c\pcg_rotr_32(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [LMX adapter: random.lm2:1689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1689)

  Источник: [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [LMX adapter: random.lm2:1689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1689)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4f29a9cd2f2ca546).

  <a id="reading-method-capi_4f29a9cd2f2ca546"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1708)

  **Форма вызова [`pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1708):**

  ```lm2
  random.pcg_c\pcg_rotr_64(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [LMX adapter: random.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1701)

  Источник: [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [LMX adapter: random.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1701)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_7249e14e362ba561).

  <a id="reading-method-capi_7249e14e362ba561"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1721)

  Поворот вспомогательных function.

  **Форма вызова [`pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1721):**

  ```lm2
  random.pcg_c\pcg_rotr_8(input_value input_rot)
  ```

  **Реализация в заголовке:** [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [LMX adapter: random.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1713)

  Источник: [pcg_variants.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-58) · [LMX adapter: random.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1713) · [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [LMX adapter: random.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1713)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_4f1b77aa4f1093d9).

  <a id="reading-method-capi_4f1b77aa4f1093d9"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="example-capi_29228789d5154372"></a>
#### Пример на LMX · `pcg_output_rxs_m_xs_32_32`

Преобразуем 32-битное состояние генератора PCG со значением 42 в выходное число.

```lm2
OutputWord:
    return: uint32_t
    run:
        state :uint32_t 42
        return: random.pcg_c\pcg_output_rxs_m_xs_32_32(state)
```

Получим 2522215345. Чтобы получить следующее число последовательности, нужно отдельно продвинуть состояние.

[`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_29228789d5154372) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L60)

**Практические примеры**

- [Воспроизводимая случайная последовательность](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#scenario-pcg-repeatable-sequence)
- [Игральная кость без смещения от остатка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#scenario-pcg-six-sided-die)

<a id="family-pcg-selected-3"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random.pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2268)

  **Форма вызова [`pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2268):**

  ```lm2
  random.pcg_c\pcg_setseq_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [LMX adapter: random.lm2:2264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2264)

  Источник: [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [LMX adapter: random.lm2:2264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2264)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_386edb8b2808683a).

  <a id="reading-method-capi_386edb8b2808683a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2305)

  **Форма вызова [`pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2305):**

  ```lm2
  random.pcg_c\pcg_setseq_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [LMX adapter: random.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2301)

  Источник: [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [LMX adapter: random.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_2dbdcb9375b0cf96).

  <a id="reading-method-capi_2dbdcb9375b0cf96"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2342)

  **Форма вызова [`pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2342):**

  ```lm2
  random.pcg_c\pcg_setseq_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [LMX adapter: random.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2338)

  Источник: [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [LMX adapter: random.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2338)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_3c8105777190659a).

  <a id="reading-method-capi_3c8105777190659a"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2389)

  **Форма вызова [`pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2389):**

  ```lm2
  random.pcg_c\pcg_setseq_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [LMX adapter: random.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2385)

  Источник: [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [LMX adapter: random.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2385)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_e232ab3a1ce16dd6).

  <a id="reading-method-capi_e232ab3a1ce16dd6"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2407)

  **Форма вызова [`pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2407):**

  ```lm2
  random.pcg_c\pcg_setseq_8_step_r(input_rng)
  ```

  <a id="worked-capi_ef957a575cb0001c"></a>
  **Пример на LMX · `pcg_setseq_8_step_r`**

  Вызовем `pcg_setseq_8_step_r` только при изменении настроек.

  ```lm2
  if: settingsChanged
      random.pcg_c\pcg_setseq_8_step_r(rng)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [LMX adapter: random.lm2:2403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2403)

  Источник: [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [LMX adapter: random.lm2:2403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2403)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_ef957a575cb0001c).

  <a id="reading-method-capi_ef957a575cb0001c"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="family-pcg-unique-3"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random.pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1913)

  **Форма вызова [`pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1913):**

  ```lm2
  random.pcg_c\pcg_unique_128_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [LMX adapter: random.lm2:1899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1899)

  Источник: [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [LMX adapter: random.lm2:1899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1899)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_c2fffa71ec2e9b86).

  <a id="reading-method-capi_c2fffa71ec2e9b86"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1998)

  **Форма вызова [`pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1998):**

  ```lm2
  random.pcg_c\pcg_unique_16_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [LMX adapter: random.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1984)

  Источник: [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [LMX adapter: random.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1984)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_6a256a82f3f2c9d2).

  <a id="reading-method-capi_6a256a82f3f2c9d2"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2080)

  **Форма вызова [`pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2080):**

  ```lm2
  random.pcg_c\pcg_unique_32_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [LMX adapter: random.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2066)

  Источник: [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [LMX adapter: random.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2066)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_f3043c8df4332114).

  <a id="reading-method-capi_f3043c8df4332114"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2189)

  **Форма вызова [`pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2189):**

  ```lm2
  random.pcg_c\pcg_unique_64_step_r(input_rng)
  ```

  **Реализация в заголовке:** [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [LMX adapter: random.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2175)

  Источник: [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [LMX adapter: random.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2175)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_231b7725c74f1aaf).

  <a id="reading-method-capi_231b7725c74f1aaf"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

- [`random.pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2221)

  **Форма вызова [`pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2221):**

  ```lm2
  random.pcg_c\pcg_unique_8_step_r(input_rng)
  ```

  <a id="worked-capi_582a1125e29160ce"></a>
  **Пример на LMX · `pcg_unique_8_step_r`**

  Посчитаем вызовы `pcg_unique_8_step_r` при обработке очередного элемента.

  ```lm2
  if: hasItem
      random.pcg_c\pcg_unique_8_step_r(rng)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [LMX adapter: random.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2205)

  Источник: [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [LMX adapter: random.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2205)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#method-capi_582a1125e29160ce).

  <a id="reading-method-capi_582a1125e29160ce"></a>

  [По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
