# numeric_extra:pcg-c — справка по методам

Закреплённая версия исходников: `snapshot 83252d9c23df`. Лицензия: Apache-2.0 OR MIT.

<a id="example"></a>
## Пример на LMX · `pcg_output_rxs_m_xs_32_32`

Преобразуем 32-битное состояние генератора PCG со значением 42 в выходное число.

```lm2
OutputWord:
    return: uint32_t
    run:
        state :uint32_t 42
        return: random.pcg_c\pcg_output_rxs_m_xs_32_32(state)
```

Получим 2522215345. Чтобы получить следующее число последовательности, нужно отдельно продвинуть состояние.

[`pcg_output_rxs_m_xs_32_32`](#method-capi_29228789d5154372)

## Практические примеры

- [Воспроизводимая случайная последовательность](#scenario-pcg-repeatable-sequence)
- [Игральная кость без смещения от остатка](#scenario-pcg-six-sided-die)

## Примеры вызовов

[`pcg32_advance`](#worked-capi_a81c2d614052124c) · [`pcg32_boundedrand`](#worked-capi_e504df620dea81e7) · [`pcg32_random`](#worked-capi_6cacf3f78955b313) · [`pcg_mcg_16_rxs_m_8_boundedrand_r`](#worked-capi_384b5e895951fe18)

[`pcg_mcg_16_rxs_m_8_random_r`](#worked-capi_4a0d30f716c037cc) · [`pcg_mcg_8_step_r`](#worked-capi_f45dd730f271d06a) · [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](#worked-capi_97bfb1fd1d0e92c1) · [`pcg_oneseq_16_rxs_m_8_random_r`](#worked-capi_501cd816b56f49a3)

[`pcg_oneseq_8_step_r`](#worked-capi_6f62801bec8a7cc0) · [`pcg_output_rxs_m_16_8`](#worked-capi_91cf6ca547688e22) · [`pcg_setseq_16_rxs_m_8_boundedrand_r`](#worked-capi_0f74905c382ddc8b) · [`pcg_setseq_16_rxs_m_8_random_r`](#worked-capi_db8d67e833c630e5)

[`pcg_setseq_8_step_r`](#worked-capi_ef957a575cb0001c) · [`pcg_unique_16_rxs_m_8_boundedrand_r`](#worked-capi_1e5d955c16e22d2a) · [`pcg_unique_16_rxs_m_8_random_r`](#worked-capi_0fb0e028e13e6874) · [`pcg_unique_8_step_r`](#worked-capi_582a1125e29160ce)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a81c2d614052124c"></a>
## `pcg32_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `delta` | `uint64_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
extern void pcg32_advance ( uint64_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg32_advance`](../random.lm2#L2520):**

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

**Реализация C:** [pcg-global-32.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-50)

Источник: [pcg_variants.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2497) · [LMX adapter: random.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2516)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e504df620dea81e7"></a>
## `pcg32_boundedrand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t pcg32_boundedrand ( uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg32_boundedrand`](../random.lm2#L2461):**

```lm2
random.pcg_c\pcg32_boundedrand(input_bound)
```

<a id="worked-capi_e504df620dea81e7"></a>
**Пример на LMX · `pcg32_boundedrand`**

Получим номер грани игрального кубика.

```lm2
uint32_t:
    sides := 6, face := random.pcg_c\pcg32_boundedrand(sides) + 1
```

Вызов даёт число от 0 до 5. После прибавления единицы доступны грани 1–6.

**Реализация C:** [pcg-global-32.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-40)

Источник: [pcg_variants.h:2495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2495) · [LMX adapter: random.lm2:2456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2456)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_6cacf3f78955b313"></a>
## `pcg32_random`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t pcg32_random ( void )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg32_random`](../random.lm2#L1729):**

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

**Реализация C:** [pcg-global-32.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-35)

Источник: [pcg_variants.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2494) · [LMX adapter: random.lm2:1724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1724)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_5971cc980d84298c"></a>
## `pcg32_srandom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |
| `seq` | `uint64_t` | Селектор последовательности PCG, выбирающий поток независимо от начального значения состояния. † |

```c
extern void pcg32_srandom ( uint64_t seed , uint64_t seq )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg32_srandom`](../random.lm2#L2529):**

```lm2
random.pcg_c\pcg32_srandom(input_seed input_seq)
```

**Реализация C:** [pcg-global-32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-45)

Источник: [pcg_variants.h:2496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2496) · [LMX adapter: random.lm2:2524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2524)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_74bbb2706c65b166"></a>
## `pcg64_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `delta` | `pcg128_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
extern void pcg64_advance ( pcg128_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg64_advance`](../random.lm2#L1746):**

```lm2
random.pcg_c\pcg64_advance(input_delta)
```

Источник: [pcg_variants.h:2503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2503) · [LMX adapter: random.lm2:1742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1742)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ee018d3b2a88ffb2"></a>
## `pcg64_boundedrand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t pcg64_boundedrand ( uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg64_boundedrand`](../random.lm2#L2512):**

```lm2
random.pcg_c\pcg64_boundedrand(input_bound)
```

Источник: [pcg_variants.h:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2501) · [LMX adapter: random.lm2:2507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2507)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_8a8c907238750d0e"></a>
## `pcg64_random`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t pcg64_random ( void )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg64_random`](../random.lm2#L1737):**

```lm2
random.pcg_c\pcg64_random()
```

Источник: [pcg_variants.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2500) · [LMX adapter: random.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1732)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f92079e77ad6691a"></a>
## `pcg64_srandom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `pcg128_t` | Начальное значение состояния генератора псевдослучайных чисел. † |
| `seq` | `pcg128_t` | Селектор последовательности PCG, выбирающий поток независимо от начального значения состояния. † |

```c
extern void pcg64_srandom ( pcg128_t seed , pcg128_t seq )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg64_srandom`](../random.lm2#L1755):**

```lm2
random.pcg_c\pcg64_srandom(input_seed input_seq)
```

Источник: [pcg_variants.h:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2502) · [LMX adapter: random.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1750)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_6ccb3ebc25abf562"></a>
## `pcg_advance_lcg_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `pcg128_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |
| `delta` | `pcg128_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |
| `cur_mult` | `pcg128_t` | Текущий множитель рекуррентного перехода состояния генератора. † |
| `cur_plus` | `pcg128_t` | Текущее слагаемое рекуррентного перехода состояния генератора. † |

**Тип результата LMX:** `pcg128_t`.

```c
extern pcg128_t pcg_advance_lcg_128 ( pcg128_t state , pcg128_t delta , pcg128_t cur_mult , pcg128_t cur_plus )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_advance_lcg_128`](../random.lm2#L1781):**

```lm2
random.pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
```

Источник: [pcg_variants.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-400) · [LMX adapter: random.lm2:1773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1773)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_952fea5211ca5731"></a>
## `pcg_advance_lcg_16`

Многоступенчатые function продвижения (переход вперед, возврат назад)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint16_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |
| `delta` | `uint16_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |
| `cur_mult` | `uint16_t` | Текущий множитель рекуррентного перехода состояния генератора. † |
| `cur_plus` | `uint16_t` | Текущее слагаемое рекуррентного перехода состояния генератора. † |

**Тип результата LMX:** `uint16_t`.

```c
extern uint16_t pcg_advance_lcg_16 ( uint16_t state , uint16_t delta , uint16_t cur_mult , uint16_t cur_plus )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_advance_lcg_16`](../random.lm2#L2429):**

```lm2
random.pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-44)

Источник: [pcg-advance-16.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-33) · [pcg_variants.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-392) · [LMX adapter: random.lm2:2420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2420)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e000c6683127fa83"></a>
## `pcg_advance_lcg_32`

Многоступенчатые function продвижения (переход вперед, возврат назад)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint32_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |
| `delta` | `uint32_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |
| `cur_mult` | `uint32_t` | Текущий множитель рекуррентного перехода состояния генератора. † |
| `cur_plus` | `uint32_t` | Текущее слагаемое рекуррентного перехода состояния генератора. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t pcg_advance_lcg_32 ( uint32_t state , uint32_t delta , uint32_t cur_mult , uint32_t cur_plus )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_advance_lcg_32`](../random.lm2#L2483):**

```lm2
random.pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-44)

Источник: [pcg-advance-32.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-33) · [pcg_variants.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-394) · [LMX adapter: random.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2474)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ca9649cb98eec0d8"></a>
## `pcg_advance_lcg_64`

Многоступенчатые function продвижения (переход вперед, возврат назад)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint64_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |
| `delta` | `uint64_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |
| `cur_mult` | `uint64_t` | Текущий множитель рекуррентного перехода состояния генератора. † |
| `cur_plus` | `uint64_t` | Текущее слагаемое рекуррентного перехода состояния генератора. † |

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t pcg_advance_lcg_64 ( uint64_t state , uint64_t delta , uint64_t cur_mult , uint64_t cur_plus )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_advance_lcg_64`](../random.lm2#L2557):**

```lm2
random.pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-44)

Источник: [pcg-advance-64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-33) · [pcg_variants.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-396) · [LMX adapter: random.lm2:2548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2548)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_99c5fdabb60cd9ad"></a>
## `pcg_advance_lcg_8`

Многоступенчатые function продвижения (переход вперед, возврат назад)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint8_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |
| `delta` | `uint8_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |
| `cur_mult` | `uint8_t` | Текущий множитель рекуррентного перехода состояния генератора. † |
| `cur_plus` | `uint8_t` | Текущее слагаемое рекуррентного перехода состояния генератора. † |

**Тип результата LMX:** `uint8_t`.

```c
extern uint8_t pcg_advance_lcg_8 ( uint8_t state , uint8_t delta , uint8_t cur_mult , uint8_t cur_plus )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_advance_lcg_8`](../random.lm2#L2606):**

```lm2
random.pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Многоступенчатые function продвижения (переход вперед, возврат назад)

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-8.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-44)

Источник: [pcg-advance-8.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-33) · [pcg_variants.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-388) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597) · [pcg_variants.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-390) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_315539de2b3d6c0e"></a>
## `pcg_mcg_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `pcg128_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_mcg_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_128_advance_r`](../random.lm2#L815):**

```lm2
random.pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [LMX adapter: random.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-809)

Источник: [pcg_variants.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [LMX adapter: random.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-809)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4e620ae50ec0a2a3"></a>
## `pcg_mcg_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../random.lm2#L861):**

```lm2
random.pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_77d9402eeed530c2"></a>
## `pcg_mcg_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_rxs_m_64_random_r`](../random.lm2#L1839):**

```lm2
random.pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_485f42077a7dbeab"></a>
## `pcg_mcg_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `pcg128_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_mcg_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_128_srandom_r`](../random.lm2#L837):**

```lm2
random.pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [LMX adapter: random.lm2:831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-831)

Источник: [pcg_variants.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [LMX adapter: random.lm2:831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-831)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2ea24c83e6ecc7c5"></a>
## `pcg_mcg_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_mcg_128_step_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_128_step_r`](../random.lm2#L1902):**

```lm2
random.pcg_c\pcg_mcg_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [LMX adapter: random.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1898)

Источник: [pcg_variants.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [LMX adapter: random.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1898)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e011c8c5d78fca7c"></a>
## `pcg_mcg_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../random.lm2#L867):**

```lm2
random.pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0aa19787a855ab51"></a>
## `pcg_mcg_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rr_64_random_r`](../random.lm2#L1844):**

```lm2
random.pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_481a05759909255e"></a>
## `pcg_mcg_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../random.lm2#L873):**

```lm2
random.pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2d7001d0e0bceea0"></a>
## `pcg_mcg_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsh_rs_64_random_r`](../random.lm2#L1849):**

```lm2
random.pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a09850d8391e1f73"></a>
## `pcg_mcg_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../random.lm2#L879):**

```lm2
random.pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0898f8b101e7f21f"></a>
## `pcg_mcg_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_mcg_128_xsl_rr_64_random_r`](../random.lm2#L1854):**

```lm2
random.pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_8b99675462eb5062"></a>
## `pcg_mcg_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint16_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_mcg_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_16_advance_r`](../random.lm2#L955):**

```lm2
random.pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [LMX adapter: random.lm2:949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-949)

Источник: [pcg_variants.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [LMX adapter: random.lm2:949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-949)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_384b5e895951fe18"></a>
## `pcg_mcg_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../random.lm2#L1001):**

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

**Реализация в заголовке:** [pcg_variants.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4a0d30f716c037cc"></a>
## `pcg_mcg_16_rxs_m_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_rxs_m_8_random_r`](../random.lm2#L1936):**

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

**Реализация в заголовке:** [pcg_variants.h:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_fb07d877f4d21bae"></a>
## `pcg_mcg_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint16_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_mcg_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_16_srandom_r`](../random.lm2#L977):**

```lm2
random.pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [LMX adapter: random.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-971)

Источник: [pcg_variants.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [LMX adapter: random.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-971)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_cf7c92c6cc9c9138"></a>
## `pcg_mcg_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_mcg_16_step_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_16_step_r`](../random.lm2#L1987):**

```lm2
random.pcg_c\pcg_mcg_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [LMX adapter: random.lm2:1983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1983)

Источник: [pcg_variants.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [LMX adapter: random.lm2:1983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1983)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_58a5d7e9a6f8b73b"></a>
## `pcg_mcg_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1007):**

```lm2
random.pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_abea6e4544cb03d8"></a>
## `pcg_mcg_16_xsh_rr_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rr_8_random_r`](../random.lm2#L1941):**

```lm2
random.pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1253f0c848c86fef"></a>
## `pcg_mcg_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1013):**

```lm2
random.pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_533d0776b7e6f1a2"></a>
## `pcg_mcg_16_xsh_rs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_mcg_16_xsh_rs_8_random_r`](../random.lm2#L1946):**

```lm2
random.pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4ba60886e68d39f8"></a>
## `pcg_mcg_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint32_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_mcg_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_32_advance_r`](../random.lm2#L1137):**

```lm2
random.pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [LMX adapter: random.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1131)

Источник: [pcg_variants.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [LMX adapter: random.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1131)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c2232d81c13ec2d6"></a>
## `pcg_mcg_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../random.lm2#L1061):**

```lm2
random.pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0ca0c5a6a34aeb81"></a>
## `pcg_mcg_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_rxs_m_16_random_r`](../random.lm2#L2007):**

```lm2
random.pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ddf27cf90bccb526"></a>
## `pcg_mcg_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint32_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_mcg_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_32_srandom_r`](../random.lm2#L1159):**

```lm2
random.pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [LMX adapter: random.lm2:1153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1153)

Источник: [pcg_variants.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [LMX adapter: random.lm2:1153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1153)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d590edc412813fd1"></a>
## `pcg_mcg_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_mcg_32_step_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_32_step_r`](../random.lm2#L2069):**

```lm2
random.pcg_c\pcg_mcg_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [LMX adapter: random.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2065)

Источник: [pcg_variants.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [LMX adapter: random.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2065)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f2a5d2e6d270736a"></a>
## `pcg_mcg_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1067):**

```lm2
random.pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_277c72e356ecdca0"></a>
## `pcg_mcg_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rr_16_random_r`](../random.lm2#L2012):**

```lm2
random.pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_87bc803d70e66f80"></a>
## `pcg_mcg_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1073):**

```lm2
random.pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_8e0a5d2e735bb2ae"></a>
## `pcg_mcg_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_mcg_32_xsh_rs_16_random_r`](../random.lm2#L2017):**

```lm2
random.pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_20d8d9d15e88695b"></a>
## `pcg_mcg_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint64_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_mcg_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_64_advance_r`](../random.lm2#L1289):**

```lm2
random.pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [LMX adapter: random.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1283)

Источник: [pcg_variants.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [LMX adapter: random.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1283)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_bb976145bbab438d"></a>
## `pcg_mcg_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../random.lm2#L1183):**

```lm2
random.pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4eabf1e7d5578f80"></a>
## `pcg_mcg_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_rxs_m_32_random_r`](../random.lm2#L2089):**

```lm2
random.pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a5e7d24f6efa6373"></a>
## `pcg_mcg_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint64_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_mcg_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_64_srandom_r`](../random.lm2#L1311):**

```lm2
random.pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [LMX adapter: random.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1305)

Источник: [pcg_variants.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [LMX adapter: random.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1305)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_af098140c81eb9d2"></a>
## `pcg_mcg_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_mcg_64_step_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_64_step_r`](../random.lm2#L2178):**

```lm2
random.pcg_c\pcg_mcg_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [LMX adapter: random.lm2:2174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2174)

Источник: [pcg_variants.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [LMX adapter: random.lm2:2174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2174)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_71d47cccf9a07b6f"></a>
## `pcg_mcg_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1189):**

```lm2
random.pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0af115dece32ab23"></a>
## `pcg_mcg_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rr_32_random_r`](../random.lm2#L2094):**

```lm2
random.pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f11aa83b64a612f3"></a>
## `pcg_mcg_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1195):**

```lm2
random.pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c16a08d7e41b3471"></a>
## `pcg_mcg_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsh_rs_32_random_r`](../random.lm2#L2099):**

```lm2
random.pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_eff099859e59ff83"></a>
## `pcg_mcg_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1201):**

```lm2
random.pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2848bb94cae716e0"></a>
## `pcg_mcg_64_xsl_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_mcg_64_xsl_rr_32_random_r`](../random.lm2#L2104):**

```lm2
random.pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_deffe3a4bada7f8c"></a>
## `pcg_mcg_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint8_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_mcg_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_8_advance_r`](../random.lm2#L1345):**

```lm2
random.pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [LMX adapter: random.lm2:1339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1339)

Источник: [pcg_variants.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [LMX adapter: random.lm2:1339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1339)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a56651c32f65409a"></a>
## `pcg_mcg_8_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint8_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_mcg_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_8_srandom_r`](../random.lm2#L1367):**

```lm2
random.pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [LMX adapter: random.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1361)

Источник: [pcg_variants.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [LMX adapter: random.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1361)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f45dd730f271d06a"></a>
## `pcg_mcg_8_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_mcg_8_step_r ( struct pcg_state_8 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_mcg_8_step_r`](../random.lm2#L2208):**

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

**Реализация в заголовке:** [pcg_variants.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [LMX adapter: random.lm2:2204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2204)

Источник: [pcg_variants.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [LMX adapter: random.lm2:2204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2204)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d897b771ec04af1f"></a>
## `pcg_oneseq_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `pcg128_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_oneseq_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_128_advance_r`](../random.lm2#L821):**

```lm2
random.pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [LMX adapter: random.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-809)

Источник: [pcg_variants.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [LMX adapter: random.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-809)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4b06a58d11c610b5"></a>
## `pcg_oneseq_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L885):**

```lm2
random.pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f2900f5154f6f48d"></a>
## `pcg_oneseq_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_64_random_r`](../random.lm2#L1859):**

```lm2
random.pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d1e139d4cafa5abb"></a>
## `pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `pcg128_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L787):**

```lm2
random.pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

Источник: [pcg_variants.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9e567e940e19edf3"></a>
## `pcg_oneseq_128_rxs_m_xs_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../random.lm2#L1815):**

```lm2
random.pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

Источник: [pcg_variants.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ee8ebedc76a2be7b"></a>
## `pcg_oneseq_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `pcg128_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_oneseq_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_128_srandom_r`](../random.lm2#L843):**

```lm2
random.pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [LMX adapter: random.lm2:831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-831)

Источник: [pcg_variants.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [LMX adapter: random.lm2:831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-831)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_271d42e3b592bafb"></a>
## `pcg_oneseq_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_oneseq_128_step_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_128_step_r`](../random.lm2#L1907):**

```lm2
random.pcg_c\pcg_oneseq_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [LMX adapter: random.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1898)

Источник: [pcg_variants.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [LMX adapter: random.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1898)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_41828eb97a01a35d"></a>
## `pcg_oneseq_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L891):**

```lm2
random.pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_b6bec9dc7cf062b1"></a>
## `pcg_oneseq_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rr_64_random_r`](../random.lm2#L1864):**

```lm2
random.pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9e4a0170375de54b"></a>
## `pcg_oneseq_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L897):**

```lm2
random.pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2fb1a8894ec065ae"></a>
## `pcg_oneseq_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsh_rs_64_random_r`](../random.lm2#L1869):**

```lm2
random.pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_39f119b0afdb77f5"></a>
## `pcg_oneseq_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L903):**

```lm2
random.pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_fde3e0f255b24e15"></a>
## `pcg_oneseq_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_64_random_r`](../random.lm2#L1874):**

```lm2
random.pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f3ca2055211e8cd1"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `pcg128_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L793):**

```lm2
random.pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

Источник: [pcg_variants.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_de869eca00a8218c"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L1820):**

```lm2
random.pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

Источник: [pcg_variants.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e53e067c7ea173f5"></a>
## `pcg_oneseq_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint16_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_oneseq_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_16_advance_r`](../random.lm2#L961):**

```lm2
random.pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [LMX adapter: random.lm2:949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-949)

Источник: [pcg_variants.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [LMX adapter: random.lm2:949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-949)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_97bfb1fd1d0e92c1"></a>
## `pcg_oneseq_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1019):**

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

**Реализация в заголовке:** [pcg_variants.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_501cd816b56f49a3"></a>
## `pcg_oneseq_16_rxs_m_8_random_r`

function генерации для RXS M

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_8_random_r`](../random.lm2#L1952):**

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

**Реализация в заголовке:** [pcg_variants.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:1774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1774) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931) · [pcg_variants.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_98df24e0a4a0672a"></a>
## `pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L939):**

```lm2
random.pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [LMX adapter: random.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-932)

Источник: [pcg_variants.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [LMX adapter: random.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-932)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_69c1e0ffad3a33d4"></a>
## `pcg_oneseq_16_rxs_m_xs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../random.lm2#L1922):**

```lm2
random.pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [LMX adapter: random.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1917)

Источник: [pcg_variants.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [LMX adapter: random.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1917)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_75e3764763cf19fa"></a>
## `pcg_oneseq_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint16_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_oneseq_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_16_srandom_r`](../random.lm2#L983):**

```lm2
random.pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [LMX adapter: random.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-971)

Источник: [pcg_variants.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [LMX adapter: random.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-971)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0560a6c6972facd6"></a>
## `pcg_oneseq_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_oneseq_16_step_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_16_step_r`](../random.lm2#L1992):**

```lm2
random.pcg_c\pcg_oneseq_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [LMX adapter: random.lm2:1983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1983)

Источник: [pcg_variants.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [LMX adapter: random.lm2:1983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1983)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4edc5709be983b83"></a>
## `pcg_oneseq_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1025):**

```lm2
random.pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2c3feb7e0607a66a"></a>
## `pcg_oneseq_16_xsh_rr_8_random_r`

function генерации для XSH RR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rr_8_random_r`](../random.lm2#L1958):**

```lm2
random.pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1181) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931) · [pcg_variants.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_34f7bac947f1ce0b"></a>
## `pcg_oneseq_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1031):**

```lm2
random.pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_fd3bdc617da22ae2"></a>
## `pcg_oneseq_16_xsh_rs_8_random_r`

function генерации для XSH RS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_16_xsh_rs_8_random_r`](../random.lm2#L1964):**

```lm2
random.pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-870) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931) · [pcg_variants.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_bb4ecf84019e8676"></a>
## `pcg_oneseq_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint32_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_oneseq_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_32_advance_r`](../random.lm2#L1143):**

```lm2
random.pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [LMX adapter: random.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1131)

Источник: [pcg_variants.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [LMX adapter: random.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1131)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_caf983b07d91275e"></a>
## `pcg_oneseq_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1079):**

```lm2
random.pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_bde30eabd2d27980"></a>
## `pcg_oneseq_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_16_random_r`](../random.lm2#L2022):**

```lm2
random.pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_06cb0d49ee1593be"></a>
## `pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1121):**

```lm2
random.pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [LMX adapter: random.lm2:1114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1114)

Источник: [pcg_variants.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [LMX adapter: random.lm2:1114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1114)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_71be1db371407af7"></a>
## `pcg_oneseq_32_rxs_m_xs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2056):**

```lm2
random.pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [LMX adapter: random.lm2:2051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2051)

Источник: [pcg_variants.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [LMX adapter: random.lm2:2051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2051)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_6399f7e6ea7875bd"></a>
## `pcg_oneseq_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint32_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_oneseq_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_32_srandom_r`](../random.lm2#L1165):**

```lm2
random.pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [LMX adapter: random.lm2:1153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1153)

Источник: [pcg_variants.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [LMX adapter: random.lm2:1153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1153)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_40441bda36c931a8"></a>
## `pcg_oneseq_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_oneseq_32_step_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_32_step_r`](../random.lm2#L2074):**

```lm2
random.pcg_c\pcg_oneseq_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [LMX adapter: random.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2065)

Источник: [pcg_variants.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [LMX adapter: random.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2065)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1ddc73ea577e45cc"></a>
## `pcg_oneseq_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1085):**

```lm2
random.pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ecbe551e0259cbd6"></a>
## `pcg_oneseq_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rr_16_random_r`](../random.lm2#L2027):**

```lm2
random.pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_3f367bcec7a5febd"></a>
## `pcg_oneseq_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1091):**

```lm2
random.pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_764b87aac1d83311"></a>
## `pcg_oneseq_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_oneseq_32_xsh_rs_16_random_r`](../random.lm2#L2032):**

```lm2
random.pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_96fbdbd062a37cb8"></a>
## `pcg_oneseq_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint64_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_oneseq_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_64_advance_r`](../random.lm2#L1295):**

```lm2
random.pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [LMX adapter: random.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1283)

Источник: [pcg_variants.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [LMX adapter: random.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1283)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_94c4431a0cbfb22a"></a>
## `pcg_oneseq_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1207):**

```lm2
random.pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9847527ac1a0e84e"></a>
## `pcg_oneseq_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_32_random_r`](../random.lm2#L2109):**

```lm2
random.pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_976f47f7cd46e142"></a>
## `pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1261):**

```lm2
random.pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

Источник: [pcg_variants.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ea996d9a1817be5d"></a>
## `pcg_oneseq_64_rxs_m_xs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2154):**

```lm2
random.pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

Источник: [pcg_variants.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e769c4bdb43fd285"></a>
## `pcg_oneseq_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint64_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_oneseq_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_64_srandom_r`](../random.lm2#L1317):**

```lm2
random.pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [LMX adapter: random.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1305)

Источник: [pcg_variants.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [LMX adapter: random.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1305)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9aab5cfec310b5c3"></a>
## `pcg_oneseq_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_oneseq_64_step_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_64_step_r`](../random.lm2#L2183):**

```lm2
random.pcg_c\pcg_oneseq_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [LMX adapter: random.lm2:2174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2174)

Источник: [pcg_variants.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [LMX adapter: random.lm2:2174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2174)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a02c6db75b7a7d7d"></a>
## `pcg_oneseq_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1213):**

```lm2
random.pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a77e639a6f13317a"></a>
## `pcg_oneseq_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rr_32_random_r`](../random.lm2#L2114):**

```lm2
random.pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_cdb85f61eb9afb9b"></a>
## `pcg_oneseq_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1219):**

```lm2
random.pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0da45422c6fc092c"></a>
## `pcg_oneseq_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsh_rs_32_random_r`](../random.lm2#L2119):**

```lm2
random.pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_8f02453f3820eabd"></a>
## `pcg_oneseq_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1225):**

```lm2
random.pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0f87796dc209ed7c"></a>
## `pcg_oneseq_64_xsl_rr_32_random_r`

function генерации для XSL RR ( определены только для type "large")

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_32_random_r`](../random.lm2#L2125):**

```lm2
random.pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:2081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2081) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084) · [pcg_variants.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_90e6cf3d9c7d4335"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1267):**

```lm2
random.pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

Источник: [pcg_variants.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_77a2737c374e2d80"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_random_r`

function генерации для XSL RR RR ( определены только для type "large")

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2160):**

```lm2
random.pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

Источник: [pcg_variants.h:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2245) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149) · [pcg_variants.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_12f80f2164a8f7ef"></a>
## `pcg_oneseq_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint8_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_oneseq_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_8_advance_r`](../random.lm2#L1351):**

```lm2
random.pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [LMX adapter: random.lm2:1339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1339)

Источник: [pcg_variants.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [LMX adapter: random.lm2:1339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1339)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_b9573cac2996157a"></a>
## `pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_8 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1335):**

```lm2
random.pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [LMX adapter: random.lm2:1328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1328)

Источник: [pcg_variants.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [LMX adapter: random.lm2:1328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1328)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_b2c1e9fde94e9d79"></a>
## `pcg_oneseq_8_rxs_m_xs_8_random_r`

function генерации для RXS M XS (нет версий MCG, поскольку они не имеют смысла, если вы хотите использовать все состояние)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_random_r ( struct pcg_state_8 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2200):**

```lm2
random.pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

Источник: [pcg_variants.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1492) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193) · [pcg_variants.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_93920cefc66320a8"></a>
## `pcg_oneseq_8_srandom_r`

function для заполнения состояния RNG, по одной версии для каждого размера и каждого стиля. В отличие от пошаговых function, эти function могут и должны вызывать обычные пользователи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint8_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_oneseq_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_8_srandom_r`](../random.lm2#L1375):**

```lm2
random.pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [LMX adapter: random.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1361)

Источник: [pcg_variants.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-665) · [LMX adapter: random.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1361) · [pcg_variants.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [LMX adapter: random.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1361)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_6f62801bec8a7cc0"></a>
## `pcg_oneseq_8_step_r`

function для развития базового LCG, по одной версии для каждого размера и каждого стиля. Эти function считаются получастными. Редко есть веская причина позвонить им напрямую.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_oneseq_8_step_r ( struct pcg_state_8 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_oneseq_8_step_r`](../random.lm2#L2215):**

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

**Реализация в заголовке:** [pcg_variants.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [LMX adapter: random.lm2:2204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2204)

Источник: [pcg_variants.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-404) · [LMX adapter: random.lm2:2204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2204) · [pcg_variants.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [LMX adapter: random.lm2:2204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2204)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_18c52caf12dae04a"></a>
## `pcg_output_rxs_m_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `pcg128_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_output_rxs_m_128_64 ( pcg128_t state )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_output_rxs_m_128_64`](../random.lm2#L1790):**

```lm2
random.pcg_c\pcg_output_rxs_m_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

Источник: [pcg_variants.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_91cf6ca547688e22"></a>
## `pcg_output_rxs_m_16_8`

RXS М

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint16_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_output_rxs_m_16_8 ( uint16_t state )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_output_rxs_m_16_8`](../random.lm2#L2439):**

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

**Реализация в заголовке:** [pcg_variants.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433)

Источник: [pcg_variants.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-206) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433) · [pcg_variants.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_7100709028e7f878"></a>
## `pcg_output_rxs_m_32_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint32_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_output_rxs_m_32_16 ( uint32_t state )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_output_rxs_m_32_16`](../random.lm2#L2492):**

```lm2
random.pcg_c\pcg_output_rxs_m_32_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [LMX adapter: random.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2487)

Источник: [pcg_variants.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [LMX adapter: random.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2487)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c37a96102b2e7d45"></a>
## `pcg_output_rxs_m_64_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint64_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_output_rxs_m_64_32 ( uint64_t state )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_output_rxs_m_64_32`](../random.lm2#L2566):**

```lm2
random.pcg_c\pcg_output_rxs_m_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

Источник: [pcg_variants.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_76431fc0c0fa7b9e"></a>
## `pcg_output_rxs_m_xs_128_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `pcg128_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_output_rxs_m_xs_128_128 ( pcg128_t state )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_output_rxs_m_xs_128_128`](../random.lm2#L1764):**

```lm2
random.pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [LMX adapter: random.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1759)

Источник: [pcg_variants.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [LMX adapter: random.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1759)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9ededd30c47967fe"></a>
## `pcg_output_rxs_m_xs_16_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint16_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_output_rxs_m_xs_16_16 ( uint16_t state )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_output_rxs_m_xs_16_16`](../random.lm2#L2416):**

```lm2
random.pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [LMX adapter: random.lm2:2411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2411)

Источник: [pcg_variants.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [LMX adapter: random.lm2:2411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2411)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_29228789d5154372"></a>
## `pcg_output_rxs_m_xs_32_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint32_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_output_rxs_m_xs_32_32 ( uint32_t state )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_output_rxs_m_xs_32_32`](../random.lm2#L2470):**

```lm2
random.pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [LMX adapter: random.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2465)

Источник: [pcg_variants.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [LMX adapter: random.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2465)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f3bd9cf6d602ee7f"></a>
## `pcg_output_rxs_m_xs_64_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint64_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_output_rxs_m_xs_64_64 ( uint64_t state )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_output_rxs_m_xs_64_64`](../random.lm2#L2538):**

```lm2
random.pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [LMX adapter: random.lm2:2533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2533)

Источник: [pcg_variants.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [LMX adapter: random.lm2:2533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2533)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_cbf4b3b1f4a1a21c"></a>
## `pcg_output_rxs_m_xs_8_8`

RXS М XS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint8_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_output_rxs_m_xs_8_8 ( uint8_t state )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_output_rxs_m_xs_8_8`](../random.lm2#L2593):**

```lm2
random.pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [LMX adapter: random.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2587)

Источник: [pcg_variants.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-168) · [LMX adapter: random.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2587) · [pcg_variants.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [LMX adapter: random.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2587)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_626247e930ffe1e3"></a>
## `pcg_output_xsh_rr_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `pcg128_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_output_xsh_rr_128_64 ( pcg128_t state )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_output_xsh_rr_128_64`](../random.lm2#L1795):**

```lm2
random.pcg_c\pcg_output_xsh_rr_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

Источник: [pcg_variants.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_8b03f2d50c489aff"></a>
## `pcg_output_xsh_rr_16_8`

XSH RR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint16_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_output_xsh_rr_16_8 ( uint16_t state )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_output_xsh_rr_16_8`](../random.lm2#L2445):**

```lm2
random.pcg_c\pcg_output_xsh_rr_16_8(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433)

Источник: [pcg_variants.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-144) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433) · [pcg_variants.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_3db0da1708211245"></a>
## `pcg_output_xsh_rr_32_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint32_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_output_xsh_rr_32_16 ( uint32_t state )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_output_xsh_rr_32_16`](../random.lm2#L2497):**

```lm2
random.pcg_c\pcg_output_xsh_rr_32_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [LMX adapter: random.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2487)

Источник: [pcg_variants.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [LMX adapter: random.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2487)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_08b3bd63c21be8b8"></a>
## `pcg_output_xsh_rr_64_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint64_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_output_xsh_rr_64_32 ( uint64_t state )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_output_xsh_rr_64_32`](../random.lm2#L2571):**

```lm2
random.pcg_c\pcg_output_xsh_rr_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

Источник: [pcg_variants.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_939e7300341cad1b"></a>
## `pcg_output_xsh_rs_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `pcg128_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_output_xsh_rs_128_64 ( pcg128_t state )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_output_xsh_rs_128_64`](../random.lm2#L1800):**

```lm2
random.pcg_c\pcg_output_xsh_rs_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

Источник: [pcg_variants.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_da6e315c62fef63b"></a>
## `pcg_output_xsh_rs_16_8`

XSH RS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint16_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_output_xsh_rs_16_8 ( uint16_t state )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_output_xsh_rs_16_8`](../random.lm2#L2451):**

```lm2
random.pcg_c\pcg_output_xsh_rs_16_8(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433)

Источник: [pcg_variants.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-119) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433) · [pcg_variants.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [LMX adapter: random.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2433)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_defddfcd18dc2c4f"></a>
## `pcg_output_xsh_rs_32_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint32_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_output_xsh_rs_32_16 ( uint32_t state )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_output_xsh_rs_32_16`](../random.lm2#L2502):**

```lm2
random.pcg_c\pcg_output_xsh_rs_32_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [LMX adapter: random.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2487)

Источник: [pcg_variants.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [LMX adapter: random.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2487)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_db76e632941d62d6"></a>
## `pcg_output_xsh_rs_64_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint64_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_output_xsh_rs_64_32 ( uint64_t state )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_output_xsh_rs_64_32`](../random.lm2#L2576):**

```lm2
random.pcg_c\pcg_output_xsh_rs_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

Источник: [pcg_variants.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e2eb4f9fe839ea5a"></a>
## `pcg_output_xsl_rr_128_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `pcg128_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_output_xsl_rr_128_64 ( pcg128_t state )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_output_xsl_rr_128_64`](../random.lm2#L1805):**

```lm2
random.pcg_c\pcg_output_xsl_rr_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

Источник: [pcg_variants.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [LMX adapter: random.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1785)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_465cc051c3a7faf9"></a>
## `pcg_output_xsl_rr_64_32`

XSL RR (определен только для >= bit 64)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint64_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_output_xsl_rr_64_32 ( uint64_t state )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_output_xsl_rr_64_32`](../random.lm2#L2582):**

```lm2
random.pcg_c\pcg_output_xsl_rr_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

Источник: [pcg_variants.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-234) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561) · [pcg_variants.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [LMX adapter: random.lm2:2561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2561)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_df650bdff5ac8312"></a>
## `pcg_output_xsl_rr_rr_128_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `pcg128_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_output_xsl_rr_rr_128_128 ( pcg128_t state )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_output_xsl_rr_rr_128_128`](../random.lm2#L1769):**

```lm2
random.pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [LMX adapter: random.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1759)

Источник: [pcg_variants.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [LMX adapter: random.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1759)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_26d668aa85cf7482"></a>
## `pcg_output_xsl_rr_rr_64_64`

XSL RR RR (определен только для >= bit 64)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `uint64_t` | Значение состояния PCG, преобразуемое функцией вывода или перехода. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_output_xsl_rr_rr_64_64 ( uint64_t state )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_output_xsl_rr_rr_64_64`](../random.lm2#L2544):**

```lm2
random.pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [LMX adapter: random.lm2:2533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2533)

Источник: [pcg_variants.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-250) · [LMX adapter: random.lm2:2533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2533) · [pcg_variants.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [LMX adapter: random.lm2:2533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2533)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9c57dc7331564dea"></a>
## `pcg_rotr_128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `pcg128_t` | Беззнаковое слово, биты которого циклически сдвигаются вправо. † |
| `rot` | `uint` | Число битовых позиций вращения в перестановке вывода PCG. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_rotr_128 ( pcg128_t value , unsigned int rot )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_rotr_128`](../random.lm2#L775):**

```lm2
random.pcg_c\pcg_rotr_128(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [LMX adapter: random.lm2:768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-768)

Источник: [pcg_variants.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [LMX adapter: random.lm2:768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-768)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_62d6371796764174"></a>
## `pcg_rotr_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint16_t` | Беззнаковое слово, биты которого циклически сдвигаются вправо. † |
| `rot` | `uint` | Число битовых позиций вращения в перестановке вывода PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_rotr_16 ( uint16_t value , unsigned int rot )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_rotr_16`](../random.lm2#L1683):**

```lm2
random.pcg_c\pcg_rotr_16(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [LMX adapter: random.lm2:1676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1676)

Источник: [pcg_variants.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [LMX adapter: random.lm2:1676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1676)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4f29a9cd2f2ca546"></a>
## `pcg_rotr_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint32_t` | Беззнаковое слово, биты которого циклически сдвигаются вправо. † |
| `rot` | `uint` | Число битовых позиций вращения в перестановке вывода PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_rotr_32 ( uint32_t value , unsigned int rot )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_rotr_32`](../random.lm2#L1695):**

```lm2
random.pcg_c\pcg_rotr_32(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [LMX adapter: random.lm2:1688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1688)

Источник: [pcg_variants.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [LMX adapter: random.lm2:1688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1688)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_7249e14e362ba561"></a>
## `pcg_rotr_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint64_t` | Беззнаковое слово, биты которого циклически сдвигаются вправо. † |
| `rot` | `uint` | Число битовых позиций вращения в перестановке вывода PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_rotr_64 ( uint64_t value , unsigned int rot )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_rotr_64`](../random.lm2#L1707):**

```lm2
random.pcg_c\pcg_rotr_64(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [LMX adapter: random.lm2:1700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1700)

Источник: [pcg_variants.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [LMX adapter: random.lm2:1700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1700)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4f1b77aa4f1093d9"></a>
## `pcg_rotr_8`

Поворот вспомогательных function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint8_t` | Беззнаковое слово, биты которого циклически сдвигаются вправо. † |
| `rot` | `uint` | Число битовых позиций вращения в перестановке вывода PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_rotr_8 ( uint8_t value , unsigned int rot )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_rotr_8`](../random.lm2#L1720):**

```lm2
random.pcg_c\pcg_rotr_8(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [LMX adapter: random.lm2:1712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1712)

Источник: [pcg_variants.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-58) · [LMX adapter: random.lm2:1712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1712) · [pcg_variants.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [LMX adapter: random.lm2:1712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1712)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_fb6f0fc357e43c28"></a>
## `pcg_setseq_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `pcg128_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_setseq_128_advance_r ( struct pcg_state_setseq_128 * rng , pcg128_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_128_advance_r`](../random.lm2#L1409):**

```lm2
random.pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [LMX adapter: random.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1403)

Источник: [pcg_variants.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [LMX adapter: random.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1403)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1074f7f1a48f2ea6"></a>
## `pcg_setseq_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L1433):**

```lm2
random.pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

Источник: [pcg_variants.h:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1e3ad047327b06f9"></a>
## `pcg_setseq_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_rxs_m_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_64_random_r`](../random.lm2#L2244):**

```lm2
random.pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

Источник: [pcg_variants.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_36fe166bf0766b61"></a>
## `pcg_setseq_128_rxs_m_xs_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `pcg128_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L1393):**

```lm2
random.pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [LMX adapter: random.lm2:1386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1386)

Источник: [pcg_variants.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [LMX adapter: random.lm2:1386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1386)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d6593826ea017c60"></a>
## `pcg_setseq_128_rxs_m_xs_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_rxs_m_xs_128_random_r`](../random.lm2#L2230):**

```lm2
random.pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [LMX adapter: random.lm2:2225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2225)

Источник: [pcg_variants.h:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [LMX adapter: random.lm2:2225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2225)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4345d1718715cb60"></a>
## `pcg_setseq_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `pcg128_t` | Начальное значение состояния генератора PCG. † |
| `initseq` | `pcg128_t` | Начальный выбор последовательности генератора PCG. † |

```c
inline void pcg_setseq_128_srandom_r ( struct pcg_state_setseq_128 * rng , pcg128_t initstate , pcg128_t initseq )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_128_srandom_r`](../random.lm2#L1421):**

```lm2
random.pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [LMX adapter: random.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1414)

Источник: [pcg_variants.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [LMX adapter: random.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1414)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_386edb8b2808683a"></a>
## `pcg_setseq_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_setseq_128_step_r ( struct pcg_state_setseq_128 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_128_step_r`](../random.lm2#L2267):**

```lm2
random.pcg_c\pcg_setseq_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [LMX adapter: random.lm2:2263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2263)

Источник: [pcg_variants.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [LMX adapter: random.lm2:2263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2263)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_44af70dac4e90a67"></a>
## `pcg_setseq_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L1439):**

```lm2
random.pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

Источник: [pcg_variants.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d9da785e03a8d3d0"></a>
## `pcg_setseq_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rr_64_random_r`](../random.lm2#L2249):**

```lm2
random.pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

Источник: [pcg_variants.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_7310bb1a8058bac8"></a>
## `pcg_setseq_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L1445):**

```lm2
random.pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

Источник: [pcg_variants.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_7bb626169480575f"></a>
## `pcg_setseq_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsh_rs_64_random_r`](../random.lm2#L2254):**

```lm2
random.pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

Источник: [pcg_variants.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c58a2a71bd63f583"></a>
## `pcg_setseq_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L1451):**

```lm2
random.pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

Источник: [pcg_variants.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [LMX adapter: random.lm2:1426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1426)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c7a03c1ec5b081a6"></a>
## `pcg_setseq_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_64_random_r`](../random.lm2#L2259):**

```lm2
random.pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

Источник: [pcg_variants.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [LMX adapter: random.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2239)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a7f1ebc8b6bea40a"></a>
## `pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `pcg128_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L1399):**

```lm2
random.pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [LMX adapter: random.lm2:1386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1386)

Источник: [pcg_variants.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [LMX adapter: random.lm2:1386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1386)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1ce9daa6b8d090b5"></a>
## `pcg_setseq_128_xsl_rr_rr_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L2235):**

```lm2
random.pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [LMX adapter: random.lm2:2225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2225)

Источник: [pcg_variants.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [LMX adapter: random.lm2:2225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2225)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f3b806ff95a1aed8"></a>
## `pcg_setseq_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint16_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_setseq_16_advance_r ( struct pcg_state_setseq_16 * rng , uint16_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_16_advance_r`](../random.lm2#L1473):**

```lm2
random.pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [LMX adapter: random.lm2:1467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1467)

Источник: [pcg_variants.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [LMX adapter: random.lm2:1467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1467)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0f74905c382ddc8b"></a>
## `pcg_setseq_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1497):**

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

**Реализация в заголовке:** [pcg_variants.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [LMX adapter: random.lm2:1490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1490)

Источник: [pcg_variants.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [LMX adapter: random.lm2:1490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1490)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_db8d67e833c630e5"></a>
## `pcg_setseq_16_rxs_m_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_rxs_m_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_8_random_r`](../random.lm2#L2286):**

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

**Реализация в заголовке:** [pcg_variants.h:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [LMX adapter: random.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2281)

Источник: [pcg_variants.h:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [LMX adapter: random.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2281)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_3cc90009c1248fae"></a>
## `pcg_setseq_16_rxs_m_xs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L1463):**

```lm2
random.pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [LMX adapter: random.lm2:1456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1456)

Источник: [pcg_variants.h:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [LMX adapter: random.lm2:1456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1456)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9917aa21848abd92"></a>
## `pcg_setseq_16_rxs_m_xs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_random_r ( struct pcg_state_setseq_16 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_16_rxs_m_xs_16_random_r`](../random.lm2#L2277):**

```lm2
random.pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [LMX adapter: random.lm2:2272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2272)

Источник: [pcg_variants.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [LMX adapter: random.lm2:2272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2272)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9666adc5c84cba8f"></a>
## `pcg_setseq_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint16_t` | Начальное значение состояния генератора PCG. † |
| `initseq` | `uint16_t` | Начальный выбор последовательности генератора PCG. † |

```c
inline void pcg_setseq_16_srandom_r ( struct pcg_state_setseq_16 * rng , uint16_t initstate , uint16_t initseq )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_16_srandom_r`](../random.lm2#L1485):**

```lm2
random.pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [LMX adapter: random.lm2:1478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1478)

Источник: [pcg_variants.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [LMX adapter: random.lm2:1478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1478)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2dbdcb9375b0cf96"></a>
## `pcg_setseq_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_setseq_16_step_r ( struct pcg_state_setseq_16 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_16_step_r`](../random.lm2#L2304):**

```lm2
random.pcg_c\pcg_setseq_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [LMX adapter: random.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2300)

Источник: [pcg_variants.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [LMX adapter: random.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2300)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d8c302c078c50d78"></a>
## `pcg_setseq_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1503):**

```lm2
random.pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [LMX adapter: random.lm2:1490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1490)

Источник: [pcg_variants.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [LMX adapter: random.lm2:1490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1490)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_36c6e3955e48cd84"></a>
## `pcg_setseq_16_xsh_rr_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rr_8_random_r`](../random.lm2#L2291):**

```lm2
random.pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [LMX adapter: random.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2281)

Источник: [pcg_variants.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [LMX adapter: random.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2281)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1115b67dc4f4daf6"></a>
## `pcg_setseq_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1509):**

```lm2
random.pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [LMX adapter: random.lm2:1490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1490)

Источник: [pcg_variants.h:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [LMX adapter: random.lm2:1490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1490)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_828aa695ecd56059"></a>
## `pcg_setseq_16_xsh_rs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_16_xsh_rs_8_random_r`](../random.lm2#L2296):**

```lm2
random.pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [LMX adapter: random.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2281)

Источник: [pcg_variants.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [LMX adapter: random.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2281)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f6815fc60ccf204c"></a>
## `pcg_setseq_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint32_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_setseq_32_advance_r ( struct pcg_state_setseq_32 * rng , uint32_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_32_advance_r`](../random.lm2#L1555):**

```lm2
random.pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [LMX adapter: random.lm2:1549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1549)

Источник: [pcg_variants.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [LMX adapter: random.lm2:1549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1549)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0977ea334dbdc8bf"></a>
## `pcg_setseq_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1521):**

```lm2
random.pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [LMX adapter: random.lm2:1514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1514)

Источник: [pcg_variants.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [LMX adapter: random.lm2:1514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1514)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1aae5abebec41f39"></a>
## `pcg_setseq_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_rxs_m_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_16_random_r`](../random.lm2#L2314):**

```lm2
random.pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [LMX adapter: random.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2309)

Источник: [pcg_variants.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [LMX adapter: random.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2309)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e60e5e0bff393dff"></a>
## `pcg_setseq_32_rxs_m_xs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1545):**

```lm2
random.pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [LMX adapter: random.lm2:1538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1538)

Источник: [pcg_variants.h:1720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [LMX adapter: random.lm2:1538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1538)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f8b5b23420d6496a"></a>
## `pcg_setseq_32_rxs_m_xs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_random_r ( struct pcg_state_setseq_32 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2333):**

```lm2
random.pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [LMX adapter: random.lm2:2328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2328)

Источник: [pcg_variants.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [LMX adapter: random.lm2:2328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2328)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f18e28abf138b9db"></a>
## `pcg_setseq_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint32_t` | Начальное значение состояния генератора PCG. † |
| `initseq` | `uint32_t` | Начальный выбор последовательности генератора PCG. † |

```c
inline void pcg_setseq_32_srandom_r ( struct pcg_state_setseq_32 * rng , uint32_t initstate , uint32_t initseq )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_32_srandom_r`](../random.lm2#L1567):**

```lm2
random.pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [LMX adapter: random.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1560)

Источник: [pcg_variants.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [LMX adapter: random.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1560)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_3c8105777190659a"></a>
## `pcg_setseq_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_setseq_32_step_r ( struct pcg_state_setseq_32 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_32_step_r`](../random.lm2#L2341):**

```lm2
random.pcg_c\pcg_setseq_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [LMX adapter: random.lm2:2337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2337)

Источник: [pcg_variants.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [LMX adapter: random.lm2:2337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2337)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c5525100d130cb68"></a>
## `pcg_setseq_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1527):**

```lm2
random.pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [LMX adapter: random.lm2:1514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1514)

Источник: [pcg_variants.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [LMX adapter: random.lm2:1514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1514)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_be263e99412a18e7"></a>
## `pcg_setseq_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rr_16_random_r`](../random.lm2#L2319):**

```lm2
random.pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [LMX adapter: random.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2309)

Источник: [pcg_variants.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [LMX adapter: random.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2309)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c515d2fbd2c59c89"></a>
## `pcg_setseq_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1533):**

```lm2
random.pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [LMX adapter: random.lm2:1514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1514)

Источник: [pcg_variants.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [LMX adapter: random.lm2:1514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1514)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_9758ef78d9119c61"></a>
## `pcg_setseq_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_setseq_32_xsh_rs_16_random_r`](../random.lm2#L2324):**

```lm2
random.pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [LMX adapter: random.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2309)

Источник: [pcg_variants.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [LMX adapter: random.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2309)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_567e0a12ff144f9b"></a>
## `pcg_setseq_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint64_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_setseq_64_advance_r ( struct pcg_state_setseq_64 * rng , uint64_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_64_advance_r`](../random.lm2#L1625):**

```lm2
random.pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [LMX adapter: random.lm2:1619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1619)

Источник: [pcg_variants.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [LMX adapter: random.lm2:1619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1619)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_de7fbee6a5ef8cb0"></a>
## `pcg_setseq_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1579):**

```lm2
random.pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

Источник: [pcg_variants.h:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1e892625cefd4c06"></a>
## `pcg_setseq_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_rxs_m_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_32_random_r`](../random.lm2#L2351):**

```lm2
random.pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

Источник: [pcg_variants.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_7f160badbf351733"></a>
## `pcg_setseq_64_rxs_m_xs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1609):**

```lm2
random.pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [LMX adapter: random.lm2:1602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1602)

Источник: [pcg_variants.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [LMX adapter: random.lm2:1602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1602)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0f124a7d240347c6"></a>
## `pcg_setseq_64_rxs_m_xs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2375):**

```lm2
random.pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [LMX adapter: random.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2370)

Источник: [pcg_variants.h:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [LMX adapter: random.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2370)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_46c6b8f65765acb1"></a>
## `pcg_setseq_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint64_t` | Начальное значение состояния генератора PCG. † |
| `initseq` | `uint64_t` | Начальный выбор последовательности генератора PCG. † |

```c
inline void pcg_setseq_64_srandom_r ( struct pcg_state_setseq_64 * rng , uint64_t initstate , uint64_t initseq )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_64_srandom_r`](../random.lm2#L1637):**

```lm2
random.pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [LMX adapter: random.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1630)

Источник: [pcg_variants.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [LMX adapter: random.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1630)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e232ab3a1ce16dd6"></a>
## `pcg_setseq_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_setseq_64_step_r ( struct pcg_state_setseq_64 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_64_step_r`](../random.lm2#L2388):**

```lm2
random.pcg_c\pcg_setseq_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [LMX adapter: random.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2384)

Источник: [pcg_variants.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [LMX adapter: random.lm2:2384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2384)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f0d444d7d4a762b2"></a>
## `pcg_setseq_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1585):**

```lm2
random.pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

Источник: [pcg_variants.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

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
            standard.assert(face >= 1)
            standard.assert(face <= 6)
            standard.assert(face = expected[i])
            i := i + 1
        standard.puts("die rolls = 4, 4, 3, 2, 2, 5")
        return: 0
```

В этом воспроизводимом опыте выпадают 4,4,3,2,2,5. Проверка фиксирует последовательность и одновременно подтверждает, что все значения лежат в пределах кости.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7f3ece29f5af3379"></a>
## `pcg_setseq_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rr_32_random_r`](../random.lm2#L2356):**

```lm2
random.pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

Источник: [pcg_variants.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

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
            standard.assert(sequence[i] = random.pcg_setseq_64_xsh_rr_32_random_r(@second))
            i := i + 1
        standard.assert(sequence[0] = 2707161783)
        standard.assert(sequence[1] = 2068313097)
        standard.puts("repeatable prefix = 2707161783, 2068313097")
        return: 0
```

Оба генератора выдают одну последовательность, начинающуюся с 2 707 161 783 и 2 068 313 097. Сохранённая пара начальных параметров позволяет повторить случайный эксперимент.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_9ecd49ff11f185a4"></a>
## `pcg_setseq_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1591):**

```lm2
random.pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

Источник: [pcg_variants.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_42ab6e6f1c355ff0"></a>
## `pcg_setseq_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsh_rs_32_random_r`](../random.lm2#L2361):**

```lm2
random.pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

Источник: [pcg_variants.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1187d13081d675ec"></a>
## `pcg_setseq_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1597):**

```lm2
random.pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

Источник: [pcg_variants.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [LMX adapter: random.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1572)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_29ca632a6853e939"></a>
## `pcg_setseq_64_xsl_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_32_random_r`](../random.lm2#L2366):**

```lm2
random.pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

Источник: [pcg_variants.h:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [LMX adapter: random.lm2:2346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2346)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_6522081f0390abed"></a>
## `pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1615):**

```lm2
random.pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [LMX adapter: random.lm2:1602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1602)

Источник: [pcg_variants.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [LMX adapter: random.lm2:1602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1602)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_598626ceda32126a"></a>
## `pcg_setseq_64_xsl_rr_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2380):**

```lm2
random.pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [LMX adapter: random.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2370)

Источник: [pcg_variants.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [LMX adapter: random.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2370)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ba3a420e673fe4d9"></a>
## `pcg_setseq_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint8_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_setseq_8_advance_r ( struct pcg_state_setseq_8 * rng , uint8_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_8_advance_r`](../random.lm2#L1659):**

```lm2
random.pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [LMX adapter: random.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1653)

Источник: [pcg_variants.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [LMX adapter: random.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1653)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_5afe2d7bd8862f41"></a>
## `pcg_setseq_8_rxs_m_xs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_setseq_8 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1649):**

```lm2
random.pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [LMX adapter: random.lm2:1642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1642)

Источник: [pcg_variants.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [LMX adapter: random.lm2:1642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1642)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_8e1987c97a9fcb15"></a>
## `pcg_setseq_8_rxs_m_xs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_random_r ( struct pcg_state_setseq_8 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_setseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2398):**

```lm2
random.pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [LMX adapter: random.lm2:2393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2393)

Источник: [pcg_variants.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [LMX adapter: random.lm2:2393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2393)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d93c106b0cf1558c"></a>
## `pcg_setseq_8_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint8_t` | Начальное значение состояния генератора PCG. † |
| `initseq` | `uint8_t` | Начальный выбор последовательности генератора PCG. † |

```c
inline void pcg_setseq_8_srandom_r ( struct pcg_state_setseq_8 * rng , uint8_t initstate , uint8_t initseq )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_8_srandom_r`](../random.lm2#L1671):**

```lm2
random.pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [LMX adapter: random.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1664)

Источник: [pcg_variants.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [LMX adapter: random.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1664)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ef957a575cb0001c"></a>
## `pcg_setseq_8_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_setseq_8_step_r ( struct pcg_state_setseq_8 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_setseq_8_step_r`](../random.lm2#L2406):**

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

**Реализация в заголовке:** [pcg_variants.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [LMX adapter: random.lm2:2402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2402)

Источник: [pcg_variants.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [LMX adapter: random.lm2:2402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2402)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_69deb3aedcc47a74"></a>
## `pcg_unique_128_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `pcg128_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_unique_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_128_advance_r`](../random.lm2#L827):**

```lm2
random.pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [LMX adapter: random.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-809)

Источник: [pcg_variants.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [LMX adapter: random.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-809)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_b3926941df6583a1"></a>
## `pcg_unique_128_rxs_m_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_rxs_m_64_boundedrand_r`](../random.lm2#L909):**

```lm2
random.pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_ace26f722be6be78"></a>
## `pcg_unique_128_rxs_m_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_rxs_m_64_random_r`](../random.lm2#L1879):**

```lm2
random.pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_b1749c95b267bf05"></a>
## `pcg_unique_128_rxs_m_xs_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `pcg128_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L799):**

```lm2
random.pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

Источник: [pcg_variants.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_687725c376c067dd"></a>
## `pcg_unique_128_rxs_m_xs_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_rxs_m_xs_128_random_r`](../random.lm2#L1825):**

```lm2
random.pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

Источник: [pcg_variants.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_7f19bad2b739a529"></a>
## `pcg_unique_128_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `pcg128_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_unique_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_128_srandom_r`](../random.lm2#L849):**

```lm2
random.pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [LMX adapter: random.lm2:831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-831)

Источник: [pcg_variants.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [LMX adapter: random.lm2:831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-831)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c2fffa71ec2e9b86"></a>
## `pcg_unique_128_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_unique_128_step_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_128_step_r`](../random.lm2#L1912):**

```lm2
random.pcg_c\pcg_unique_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [LMX adapter: random.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1898)

Источник: [pcg_variants.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [LMX adapter: random.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1898)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_48953b1ad160dd24"></a>
## `pcg_unique_128_xsh_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../random.lm2#L915):**

```lm2
random.pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a2a3164ab737df18"></a>
## `pcg_unique_128_xsh_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rr_64_random_r`](../random.lm2#L1884):**

```lm2
random.pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_07f0d0750f8328ef"></a>
## `pcg_unique_128_xsh_rs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../random.lm2#L921):**

```lm2
random.pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_343d22021f071ed6"></a>
## `pcg_unique_128_xsh_rs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsh_rs_64_random_r`](../random.lm2#L1889):**

```lm2
random.pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e125e4e3b8c89c8c"></a>
## `pcg_unique_128_xsl_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../random.lm2#L927):**

```lm2
random.pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

Источник: [pcg_variants.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [LMX adapter: random.lm2:854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-854)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_21f5ebf28e82bc49"></a>
## `pcg_unique_128_xsl_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_64_random_r`](../random.lm2#L1894):**

```lm2
random.pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

Источник: [pcg_variants.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [LMX adapter: random.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1834)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4a766cefb7bebd84"></a>
## `pcg_unique_128_xsl_rr_rr_128_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `pcg128_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L805):**

```lm2
random.pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

Источник: [pcg_variants.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [LMX adapter: random.lm2:780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-780)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_41b45c27e0f3708b"></a>
## `pcg_unique_128_xsl_rr_rr_128_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Нативный результат:** `pcg128_t`.

**Форма вызова [`pcg_unique_128_xsl_rr_rr_128_random_r`](../random.lm2#L1830):**

```lm2
random.pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

Источник: [pcg_variants.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [LMX adapter: random.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1810)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c1e9a8ea276336ee"></a>
## `pcg_unique_16_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint16_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_unique_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_16_advance_r`](../random.lm2#L967):**

```lm2
random.pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [LMX adapter: random.lm2:949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-949)

Источник: [pcg_variants.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [LMX adapter: random.lm2:949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-949)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_1e5d955c16e22d2a"></a>
## `pcg_unique_16_rxs_m_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_unique_16_rxs_m_8_boundedrand_r`](../random.lm2#L1037):**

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

**Реализация в заголовке:** [pcg_variants.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0fb0e028e13e6874"></a>
## `pcg_unique_16_rxs_m_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_unique_16_rxs_m_8_random_r`](../random.lm2#L1969):**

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

**Реализация в заголовке:** [pcg_variants.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_5aa23bf7b163f1ea"></a>
## `pcg_unique_16_rxs_m_xs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L945):**

```lm2
random.pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [LMX adapter: random.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-932)

Источник: [pcg_variants.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [LMX adapter: random.lm2:932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-932)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_7fd1b4c759f962f3"></a>
## `pcg_unique_16_rxs_m_xs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_16_rxs_m_xs_16_random_r`](../random.lm2#L1927):**

```lm2
random.pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [LMX adapter: random.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1917)

Источник: [pcg_variants.h:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [LMX adapter: random.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1917)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_73398861602c3366"></a>
## `pcg_unique_16_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint16_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_unique_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_16_srandom_r`](../random.lm2#L989):**

```lm2
random.pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [LMX adapter: random.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-971)

Источник: [pcg_variants.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [LMX adapter: random.lm2:971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-971)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_6a256a82f3f2c9d2"></a>
## `pcg_unique_16_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_unique_16_step_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_16_step_r`](../random.lm2#L1997):**

```lm2
random.pcg_c\pcg_unique_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [LMX adapter: random.lm2:1983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1983)

Источник: [pcg_variants.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [LMX adapter: random.lm2:1983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1983)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_606957d4d1bf22b4"></a>
## `pcg_unique_16_xsh_rr_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1043):**

```lm2
random.pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_41925012425037b2"></a>
## `pcg_unique_16_xsh_rr_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rr_8_random_r`](../random.lm2#L1974):**

```lm2
random.pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_4231db207c6da996"></a>
## `pcg_unique_16_xsh_rs_8_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint8_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1049):**

```lm2
random.pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

Источник: [pcg_variants.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [LMX adapter: random.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-994)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_b253331a369dae01"></a>
## `pcg_unique_16_xsh_rs_8_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`pcg_unique_16_xsh_rs_8_random_r`](../random.lm2#L1979):**

```lm2
random.pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

Источник: [pcg_variants.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [LMX adapter: random.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1931)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f540f6cf940007db"></a>
## `pcg_unique_32_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint32_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_unique_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_32_advance_r`](../random.lm2#L1149):**

```lm2
random.pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [LMX adapter: random.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1131)

Источник: [pcg_variants.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [LMX adapter: random.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1131)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d305b0cbd0455956"></a>
## `pcg_unique_32_rxs_m_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_32_rxs_m_16_boundedrand_r`](../random.lm2#L1097):**

```lm2
random.pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_5ffe36aabe0f37a9"></a>
## `pcg_unique_32_rxs_m_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_32_rxs_m_16_random_r`](../random.lm2#L2037):**

```lm2
random.pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_668eda75048321f9"></a>
## `pcg_unique_32_rxs_m_xs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1127):**

```lm2
random.pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [LMX adapter: random.lm2:1114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1114)

Источник: [pcg_variants.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [LMX adapter: random.lm2:1114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1114)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_200e15fa28cc0978"></a>
## `pcg_unique_32_rxs_m_xs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_32_rxs_m_xs_32_random_r`](../random.lm2#L2061):**

```lm2
random.pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [LMX adapter: random.lm2:2051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2051)

Источник: [pcg_variants.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [LMX adapter: random.lm2:2051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2051)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2f9e73c4eb0ba821"></a>
## `pcg_unique_32_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint32_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_unique_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_32_srandom_r`](../random.lm2#L1171):**

```lm2
random.pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [LMX adapter: random.lm2:1153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1153)

Источник: [pcg_variants.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [LMX adapter: random.lm2:1153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1153)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f3043c8df4332114"></a>
## `pcg_unique_32_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_unique_32_step_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_32_step_r`](../random.lm2#L2079):**

```lm2
random.pcg_c\pcg_unique_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [LMX adapter: random.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2065)

Источник: [pcg_variants.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [LMX adapter: random.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2065)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_d41b02514baf51e7"></a>
## `pcg_unique_32_xsh_rr_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1103):**

```lm2
random.pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_c754f0c1421617b6"></a>
## `pcg_unique_32_xsh_rr_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rr_16_random_r`](../random.lm2#L2042):**

```lm2
random.pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_81d93aa7abd3d269"></a>
## `pcg_unique_32_xsh_rs_16_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint16_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1109):**

```lm2
random.pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

Источник: [pcg_variants.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [LMX adapter: random.lm2:1054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1054)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_0003c362653ff32c"></a>
## `pcg_unique_32_xsh_rs_16_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`pcg_unique_32_xsh_rs_16_random_r`](../random.lm2#L2047):**

```lm2
random.pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

Источник: [pcg_variants.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [LMX adapter: random.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2002)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_39209439ad62d786"></a>
## `pcg_unique_64_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint64_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_unique_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_64_advance_r`](../random.lm2#L1301):**

```lm2
random.pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [LMX adapter: random.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1283)

Источник: [pcg_variants.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [LMX adapter: random.lm2:1283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1283)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_181149d1bb34a207"></a>
## `pcg_unique_64_rxs_m_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_rxs_m_32_boundedrand_r`](../random.lm2#L1231):**

```lm2
random.pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_a0e836d96266bb17"></a>
## `pcg_unique_64_rxs_m_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_rxs_m_32_random_r`](../random.lm2#L2130):**

```lm2
random.pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:1887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_bccbdb40d991011f"></a>
## `pcg_unique_64_rxs_m_xs_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1273):**

```lm2
random.pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

Источник: [pcg_variants.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2ed62443c2af5792"></a>
## `pcg_unique_64_rxs_m_xs_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_64_rxs_m_xs_64_random_r`](../random.lm2#L2165):**

```lm2
random.pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

Источник: [pcg_variants.h:1631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_2701047ef2719977"></a>
## `pcg_unique_64_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint64_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_unique_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_64_srandom_r`](../random.lm2#L1323):**

```lm2
random.pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [LMX adapter: random.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1305)

Источник: [pcg_variants.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [LMX adapter: random.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1305)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_231b7725c74f1aaf"></a>
## `pcg_unique_64_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_unique_64_step_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_64_step_r`](../random.lm2#L2188):**

```lm2
random.pcg_c\pcg_unique_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [LMX adapter: random.lm2:2174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2174)

Источник: [pcg_variants.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [LMX adapter: random.lm2:2174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2174)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_20bf3fc909614362"></a>
## `pcg_unique_64_xsh_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1237):**

```lm2
random.pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_f6085746025dfd64"></a>
## `pcg_unique_64_xsh_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rr_32_random_r`](../random.lm2#L2135):**

```lm2
random.pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_eab368e6577f7a93"></a>
## `pcg_unique_64_xsh_rs_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1243):**

```lm2
random.pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_dfb0c29775d6ec81"></a>
## `pcg_unique_64_xsh_rs_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsh_rs_32_random_r`](../random.lm2#L2140):**

```lm2
random.pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_daea004da0a17b21"></a>
## `pcg_unique_64_xsl_rr_32_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint32_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1249):**

```lm2
random.pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

Источник: [pcg_variants.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [LMX adapter: random.lm2:1176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1176)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_492c61ae407faf76"></a>
## `pcg_unique_64_xsl_rr_32_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_32_random_r`](../random.lm2#L2145):**

```lm2
random.pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

Источник: [pcg_variants.h:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [LMX adapter: random.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2084)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_21511586ac55e9c2"></a>
## `pcg_unique_64_xsl_rr_rr_64_boundedrand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `bound` | `uint64_t` | Верхняя граница диапазона псевдослучайного результата. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1279):**

```lm2
random.pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

Источник: [pcg_variants.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [LMX adapter: random.lm2:1254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1254)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_3e9c4cccb29354b5"></a>
## `pcg_unique_64_xsl_rr_rr_64_random_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

**Тип результата LMX:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg_unique_64_xsl_rr_rr_64_random_r`](../random.lm2#L2170):**

```lm2
random.pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

Источник: [pcg_variants.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [LMX adapter: random.lm2:2149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2149)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_e2a529dfc44bc698"></a>
## `pcg_unique_8_advance_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `delta` | `uint8_t` | Число шагов, на которое сдвигается состояние генератора PCG. † |

```c
inline void pcg_unique_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_8_advance_r`](../random.lm2#L1357):**

```lm2
random.pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [LMX adapter: random.lm2:1339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1339)

Источник: [pcg_variants.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [LMX adapter: random.lm2:1339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1339)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_64d9de1ae5a3d874"></a>
## `pcg_unique_8_srandom_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |
| `initstate` | `uint8_t` | Начальное значение состояния генератора PCG. † |

```c
inline void pcg_unique_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_8_srandom_r`](../random.lm2#L1381):**

```lm2
random.pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [LMX adapter: random.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1361)

Источник: [pcg_variants.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [LMX adapter: random.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1361)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)


<a id="method-capi_582a1125e29160ce"></a>
## `pcg_unique_8_step_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | Состояние выбранного генератора псевдослучайных чисел PCG. † |

```c
inline void pcg_unique_8_step_r ( struct pcg_state_8 * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`pcg_unique_8_step_r`](../random.lm2#L2220):**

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

**Реализация в заголовке:** [pcg_variants.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [LMX adapter: random.lm2:2204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2204)

Источник: [pcg_variants.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [LMX adapter: random.lm2:2204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2204)

[По теме: Как PRNG и low-discrepancy sequences исследуют множество вариантов](../../../../html/read.html?doc=html/reading/random-sampling.ru.md&lang=ru)
