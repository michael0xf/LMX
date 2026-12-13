# numeric_extra:pcg-c — справка по методам

Закреплённая версия исходников: `snapshot 83252d9c23df`. Лицензия: Apache-2.0 OR MIT.

<a id="example"></a>
## Пример на LMX · `pcg_output_rxs_m_xs_32_32`

Преобразуем 32-битное состояние генератора PCG со значением 42 в выходное число.

```lm2
OutputWord:
    return: uint32_t
    run:
        uint32_t: state := 42
        return: random\pcg_c\pcg_output_rxs_m_xs_32_32(state)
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

**Форма вызова [`pcg32_advance`](../random.lm2#L2684):**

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

**Реализация C:** [pcg-global-32.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-50)

Источник: [pcg_variants.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2497) · [Адаптер LMX: random.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2680)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2497 (pcg-c: pcg32_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2497) · [Адаптер LMX: random.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2680)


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

**Форма вызова [`pcg32_boundedrand`](../random.lm2#L2625):**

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

**Реализация C:** [pcg-global-32.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-40)

Источник: [pcg_variants.h:2495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2495) · [Адаптер LMX: random.lm2:2620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2620)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2495 (pcg-c: pcg32_boundedrand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2495) · [Адаптер LMX: random.lm2:2620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2620)


<a id="method-capi_6cacf3f78955b313"></a>
## `pcg32_random`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t pcg32_random ( void )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcg32_random`](../random.lm2#L1761):**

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

**Реализация C:** [pcg-global-32.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-35)

Источник: [pcg_variants.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2494) · [Адаптер LMX: random.lm2:1756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1756)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2494 (pcg-c: pcg32_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2494) · [Адаптер LMX: random.lm2:1756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1756)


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

**Форма вызова [`pcg32_srandom`](../random.lm2#L2693):**

```lm2
random\pcg_c\pcg32_srandom(input_seed input_seq)
```

**Реализация C:** [pcg-global-32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=ru#line-45)

Источник: [pcg_variants.h:2496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2496) · [Адаптер LMX: random.lm2:2688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2688)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2496 (pcg-c: pcg32_srandom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2496) · [Адаптер LMX: random.lm2:2688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2688)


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

**Форма вызова [`pcg64_advance`](../random.lm2#L1790):**

```lm2
random\pcg_c\pcg64_advance(input_delta)
```

Источник: [pcg_variants.h:2503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2503) · [Адаптер LMX: random.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2503 (pcg-c: pcg64_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2503) · [Адаптер LMX: random.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1786)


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

**Форма вызова [`pcg64_boundedrand`](../random.lm2#L2676):**

```lm2
random\pcg_c\pcg64_boundedrand(input_bound)
```

Источник: [pcg_variants.h:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2501) · [Адаптер LMX: random.lm2:2671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2671)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2501 (pcg-c: pcg64_boundedrand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2501) · [Адаптер LMX: random.lm2:2671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2671)


<a id="method-capi_8a8c907238750d0e"></a>
## `pcg64_random`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint64_t`.

```c
extern uint64_t pcg64_random ( void )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`pcg64_random`](../random.lm2#L1769):**

```lm2
random\pcg_c\pcg64_random()
```

Источник: [pcg_variants.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2500) · [Адаптер LMX: random.lm2:1764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1764)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2500 (pcg-c: pcg64_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2500) · [Адаптер LMX: random.lm2:1764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1764)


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

**Форма вызова [`pcg64_srandom`](../random.lm2#L1799):**

```lm2
random\pcg_c\pcg64_srandom(input_seed input_seq)
```

Источник: [pcg_variants.h:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2502) · [Адаптер LMX: random.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1794)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2502 (pcg-c: pcg64_srandom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2502) · [Адаптер LMX: random.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1794)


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

**Форма вызова [`pcg_advance_lcg_128`](../random.lm2#L1825):**

```lm2
random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
```

Источник: [pcg_variants.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-400) · [Адаптер LMX: random.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1817)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:400 (pcg-c: pcg_advance_lcg_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-400) · [Адаптер LMX: random.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1817)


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

**Форма вызова [`pcg_advance_lcg_16`](../random.lm2#L2593):**

```lm2
random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-44)

Источник: [pcg-advance-16.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=ru#line-33) · [pcg_variants.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-392) · [Адаптер LMX: random.lm2:2584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2584)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:392 (pcg-c: pcg_advance_lcg_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-392) · [Адаптер LMX: random.lm2:2584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2584)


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

**Форма вызова [`pcg_advance_lcg_32`](../random.lm2#L2647):**

```lm2
random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-44)

Источник: [pcg-advance-32.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=ru#line-33) · [pcg_variants.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-394) · [Адаптер LMX: random.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2638)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:394 (pcg-c: pcg_advance_lcg_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-394) · [Адаптер LMX: random.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2638)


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

**Форма вызова [`pcg_advance_lcg_64`](../random.lm2#L2721):**

```lm2
random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-44)

Источник: [pcg-advance-64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=ru#line-33) · [pcg_variants.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-396) · [Адаптер LMX: random.lm2:2712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2712)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:396 (pcg-c: pcg_advance_lcg_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-396) · [Адаптер LMX: random.lm2:2712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2712)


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

**Форма вызова [`pcg_advance_lcg_8`](../random.lm2#L2770):**

```lm2
random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Многоступенчатые function продвижения (переход вперед, возврат назад)

Используемый здесь method основан на книге Брауна «Генерация случайных чисел с произвольным stride», Труды Американского ядерного общества (ноябрь 1994).  Алгоритм очень похож на быстрое возведение в степень.

Несмотря на то, что дельта — это integer без знака, мы можем передать integer со знаком, чтобы вернуться назад, оно будет просто "the long way round".

</details>

**Реализация C:** [pcg-advance-8.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-44)

Источник: [pcg-advance-8.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=ru#line-33) · [pcg_variants.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-388) · [Адаптер LMX: random.lm2:2761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2761) · [pcg_variants.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-390) · [Адаптер LMX: random.lm2:2761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2761)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:390 (pcg-c: pcg_advance_lcg_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-390) · [Адаптер LMX: random.lm2:2761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2761)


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

**Форма вызова [`pcg_mcg_128_advance_r`](../random.lm2#L847):**

```lm2
random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

Источник: [pcg_variants.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:625 (pcg-c: pcg_mcg_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-625) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)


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

**Форма вызова [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../random.lm2#L893):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2069 (pcg-c: pcg_mcg_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2069) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_mcg_128_rxs_m_64_random_r`](../random.lm2#L1883):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2061 (pcg-c: pcg_mcg_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2061) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_mcg_128_srandom_r`](../random.lm2#L869):**

```lm2
random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

Источник: [pcg_variants.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:812 (pcg-c: pcg_mcg_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-812) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)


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

**Форма вызова [`pcg_mcg_128_step_r`](../random.lm2#L1946):**

```lm2
random\pcg_c\pcg_mcg_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

Источник: [pcg_variants.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:618 (pcg-c: pcg_mcg_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-618) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)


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

**Форма вызова [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../random.lm2#L899):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1480 (pcg-c: pcg_mcg_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1480) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_mcg_128_xsh_rr_64_random_r`](../random.lm2#L1888):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1472 (pcg-c: pcg_mcg_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1472) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../random.lm2#L905):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1169 (pcg-c: pcg_mcg_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1169) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_mcg_128_xsh_rs_64_random_r`](../random.lm2#L1893):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1161 (pcg-c: pcg_mcg_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1161) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../random.lm2#L911):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2233 (pcg-c: pcg_mcg_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2233) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_mcg_128_xsl_rr_64_random_r`](../random.lm2#L1898):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2225 (pcg-c: pcg_mcg_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2225) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_mcg_16_advance_r`](../random.lm2#L987):**

```lm2
random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

Источник: [pcg_variants.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:473 (pcg-c: pcg_mcg_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-473) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)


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

**Форма вызова [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../random.lm2#L1033):**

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

**Реализация в заголовке:** [pcg_variants.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2013 (pcg-c: pcg_mcg_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2013) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_mcg_16_rxs_m_8_random_r`](../random.lm2#L1980):**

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

**Реализация в заголовке:** [pcg_variants.h:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2006 (pcg-c: pcg_mcg_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2006) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_mcg_16_srandom_r`](../random.lm2#L1009):**

```lm2
random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

Источник: [pcg_variants.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:710 (pcg-c: pcg_mcg_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-710) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)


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

**Форма вызова [`pcg_mcg_16_step_r`](../random.lm2#L2031):**

```lm2
random\pcg_c\pcg_mcg_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

Источник: [pcg_variants.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:468 (pcg-c: pcg_mcg_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-468) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)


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

**Форма вызова [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1039):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1424 (pcg-c: pcg_mcg_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1424) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_mcg_16_xsh_rr_8_random_r`](../random.lm2#L1985):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1417 (pcg-c: pcg_mcg_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1417) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1045):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1113 (pcg-c: pcg_mcg_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1113) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_mcg_16_xsh_rs_8_random_r`](../random.lm2#L1990):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1106 (pcg-c: pcg_mcg_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1106) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_mcg_32_advance_r`](../random.lm2#L1169):**

```lm2
random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

Источник: [pcg_variants.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:521 (pcg-c: pcg_mcg_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-521) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)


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

**Форма вызова [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../random.lm2#L1093):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2031 (pcg-c: pcg_mcg_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2031) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_mcg_32_rxs_m_16_random_r`](../random.lm2#L2051):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2024 (pcg-c: pcg_mcg_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2024) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_mcg_32_srandom_r`](../random.lm2#L1191):**

```lm2
random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

Источник: [pcg_variants.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:743 (pcg-c: pcg_mcg_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-743) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)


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

**Форма вызова [`pcg_mcg_32_step_r`](../random.lm2#L2113):**

```lm2
random\pcg_c\pcg_mcg_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

Источник: [pcg_variants.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:516 (pcg-c: pcg_mcg_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-516) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)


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

**Форма вызова [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1099):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1442 (pcg-c: pcg_mcg_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1442) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_mcg_32_xsh_rr_16_random_r`](../random.lm2#L2056):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1435 (pcg-c: pcg_mcg_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1435) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1105):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1131 (pcg-c: pcg_mcg_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1131) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_mcg_32_xsh_rs_16_random_r`](../random.lm2#L2061):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1124 (pcg-c: pcg_mcg_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1124) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_mcg_64_advance_r`](../random.lm2#L1321):**

```lm2
random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

Источник: [pcg_variants.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:569 (pcg-c: pcg_mcg_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-569) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)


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

**Форма вызова [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../random.lm2#L1215):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2049 (pcg-c: pcg_mcg_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2049) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_mcg_64_rxs_m_32_random_r`](../random.lm2#L2133):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2042 (pcg-c: pcg_mcg_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2042) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_mcg_64_srandom_r`](../random.lm2#L1343):**

```lm2
random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

Источник: [pcg_variants.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:776 (pcg-c: pcg_mcg_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-776) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)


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

**Форма вызова [`pcg_mcg_64_step_r`](../random.lm2#L2222):**

```lm2
random\pcg_c\pcg_mcg_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

Источник: [pcg_variants.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:564 (pcg-c: pcg_mcg_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-564) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)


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

**Форма вызова [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1221):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1460 (pcg-c: pcg_mcg_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1460) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_mcg_64_xsh_rr_32_random_r`](../random.lm2#L2138):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1453 (pcg-c: pcg_mcg_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1453) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1227):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1149 (pcg-c: pcg_mcg_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1149) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_mcg_64_xsh_rs_32_random_r`](../random.lm2#L2143):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1142 (pcg-c: pcg_mcg_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1142) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1233):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2213 (pcg-c: pcg_mcg_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2213) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_mcg_64_xsl_rr_32_random_r`](../random.lm2#L2148):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2206 (pcg-c: pcg_mcg_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2206) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_mcg_8_advance_r`](../random.lm2#L1377):**

```lm2
random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

Источник: [pcg_variants.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:426 (pcg-c: pcg_mcg_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-426) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)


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

**Форма вызова [`pcg_mcg_8_srandom_r`](../random.lm2#L1399):**

```lm2
random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

Источник: [pcg_variants.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:678 (pcg-c: pcg_mcg_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-678) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)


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

**Форма вызова [`pcg_mcg_8_step_r`](../random.lm2#L2252):**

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

**Реализация в заголовке:** [pcg_variants.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

Источник: [pcg_variants.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:421 (pcg-c: pcg_mcg_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-421) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)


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

**Форма вызова [`pcg_oneseq_128_advance_r`](../random.lm2#L853):**

```lm2
random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

Источник: [pcg_variants.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:609 (pcg-c: pcg_oneseq_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-609) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)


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

**Форма вызова [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L917):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1839 (pcg-c: pcg_oneseq_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1839) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_oneseq_128_rxs_m_64_random_r`](../random.lm2#L1903):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1831 (pcg-c: pcg_oneseq_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1831) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L819):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

Источник: [pcg_variants.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1581 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1581) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)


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

**Форма вызова [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../random.lm2#L1859):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

Источник: [pcg_variants.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1572 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1572) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)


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

**Форма вызова [`pcg_oneseq_128_srandom_r`](../random.lm2#L875):**

```lm2
random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

Источник: [pcg_variants.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:801 (pcg-c: pcg_oneseq_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-801) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)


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

**Форма вызова [`pcg_oneseq_128_step_r`](../random.lm2#L1951):**

```lm2
random\pcg_c\pcg_oneseq_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

Источник: [pcg_variants.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:601 (pcg-c: pcg_oneseq_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-601) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)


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

**Форма вызова [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L923):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1247 (pcg-c: pcg_oneseq_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1247) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_oneseq_128_xsh_rr_64_random_r`](../random.lm2#L1908):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1238 (pcg-c: pcg_oneseq_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1238) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L929):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:936 (pcg-c: pcg_oneseq_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-936) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_oneseq_128_xsh_rs_64_random_r`](../random.lm2#L1913):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:927 (pcg-c: pcg_oneseq_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-927) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L935):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2111 (pcg-c: pcg_oneseq_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2111) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_oneseq_128_xsl_rr_64_random_r`](../random.lm2#L1918):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2102 (pcg-c: pcg_oneseq_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2102) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L825):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

Источник: [pcg_variants.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2276 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2276) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)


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

**Форма вызова [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L1864):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

Источник: [pcg_variants.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2267 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2267) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)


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

**Форма вызова [`pcg_oneseq_16_advance_r`](../random.lm2#L993):**

```lm2
random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

Источник: [pcg_variants.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:462 (pcg-c: pcg_oneseq_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-462) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)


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

**Форма вызова [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1051):**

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

**Реализация в заголовке:** [pcg_variants.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1783 (pcg-c: pcg_oneseq_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1783) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_oneseq_16_rxs_m_8_random_r`](../random.lm2#L1996):**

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

**Реализация в заголовке:** [pcg_variants.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:1774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1774) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975) · [pcg_variants.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1776 (pcg-c: pcg_oneseq_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1776) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L971):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [Адаптер LMX: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

Источник: [pcg_variants.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [Адаптер LMX: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1522 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1522) · [Адаптер LMX: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)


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

**Форма вызова [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../random.lm2#L1966):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [Адаптер LMX: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

Источник: [pcg_variants.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [Адаптер LMX: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1514 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1514) · [Адаптер LMX: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)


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

**Форма вызова [`pcg_oneseq_16_srandom_r`](../random.lm2#L1015):**

```lm2
random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

Источник: [pcg_variants.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:701 (pcg-c: pcg_oneseq_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-701) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)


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

**Форма вызова [`pcg_oneseq_16_step_r`](../random.lm2#L2036):**

```lm2
random\pcg_c\pcg_oneseq_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

Источник: [pcg_variants.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:456 (pcg-c: pcg_oneseq_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-456) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)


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

**Форма вызова [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1057):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1190 (pcg-c: pcg_oneseq_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1190) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_oneseq_16_xsh_rr_8_random_r`](../random.lm2#L2002):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1181) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975) · [pcg_variants.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1183 (pcg-c: pcg_oneseq_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1183) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1063):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:879 (pcg-c: pcg_oneseq_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-879) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_oneseq_16_xsh_rs_8_random_r`](../random.lm2#L2008):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-870) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975) · [pcg_variants.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:872 (pcg-c: pcg_oneseq_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-872) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_oneseq_32_advance_r`](../random.lm2#L1175):**

```lm2
random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

Источник: [pcg_variants.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:510 (pcg-c: pcg_oneseq_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-510) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)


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

**Форма вызова [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1111):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1801 (pcg-c: pcg_oneseq_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1801) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_oneseq_32_rxs_m_16_random_r`](../random.lm2#L2066):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1794 (pcg-c: pcg_oneseq_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1794) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1153):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [Адаптер LMX: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

Источник: [pcg_variants.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [Адаптер LMX: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1541 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1541) · [Адаптер LMX: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)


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

**Форма вызова [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2100):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [Адаптер LMX: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

Источник: [pcg_variants.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [Адаптер LMX: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1533 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1533) · [Адаптер LMX: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)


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

**Форма вызова [`pcg_oneseq_32_srandom_r`](../random.lm2#L1197):**

```lm2
random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

Источник: [pcg_variants.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:734 (pcg-c: pcg_oneseq_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-734) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)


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

**Форма вызова [`pcg_oneseq_32_step_r`](../random.lm2#L2118):**

```lm2
random\pcg_c\pcg_oneseq_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

Источник: [pcg_variants.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:504 (pcg-c: pcg_oneseq_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-504) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)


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

**Форма вызова [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1117):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1208 (pcg-c: pcg_oneseq_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1208) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_oneseq_32_xsh_rr_16_random_r`](../random.lm2#L2071):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1201 (pcg-c: pcg_oneseq_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1201) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1123):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:897 (pcg-c: pcg_oneseq_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-897) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_oneseq_32_xsh_rs_16_random_r`](../random.lm2#L2076):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:890 (pcg-c: pcg_oneseq_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-890) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_oneseq_64_advance_r`](../random.lm2#L1327):**

```lm2
random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

Источник: [pcg_variants.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:558 (pcg-c: pcg_oneseq_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-558) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)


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

**Форма вызова [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1239):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1819 (pcg-c: pcg_oneseq_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1819) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_oneseq_64_rxs_m_32_random_r`](../random.lm2#L2153):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1812 (pcg-c: pcg_oneseq_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1812) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1293):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

Источник: [pcg_variants.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1560 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1560) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)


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

**Форма вызова [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2198):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

Источник: [pcg_variants.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1552 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1552) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)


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

**Форма вызова [`pcg_oneseq_64_srandom_r`](../random.lm2#L1349):**

```lm2
random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

Источник: [pcg_variants.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:767 (pcg-c: pcg_oneseq_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-767) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)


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

**Форма вызова [`pcg_oneseq_64_step_r`](../random.lm2#L2227):**

```lm2
random\pcg_c\pcg_oneseq_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

Источник: [pcg_variants.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:552 (pcg-c: pcg_oneseq_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-552) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)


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

**Форма вызова [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1245):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1226 (pcg-c: pcg_oneseq_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1226) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_oneseq_64_xsh_rr_32_random_r`](../random.lm2#L2158):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1219 (pcg-c: pcg_oneseq_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1219) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1251):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:915 (pcg-c: pcg_oneseq_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-915) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_oneseq_64_xsh_rs_32_random_r`](../random.lm2#L2163):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:908 (pcg-c: pcg_oneseq_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-908) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1257):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2090 (pcg-c: pcg_oneseq_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2090) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_oneseq_64_xsl_rr_32_random_r`](../random.lm2#L2169):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:2081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2081) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128) · [pcg_variants.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2083 (pcg-c: pcg_oneseq_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2083) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1299):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

Источник: [pcg_variants.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2255 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2255) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)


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

**Форма вызова [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2204):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

Источник: [pcg_variants.h:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2245) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193) · [pcg_variants.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2247 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2247) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)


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

**Форма вызова [`pcg_oneseq_8_advance_r`](../random.lm2#L1383):**

```lm2
random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

Источник: [pcg_variants.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:415 (pcg-c: pcg_oneseq_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-415) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)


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

**Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1367):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [Адаптер LMX: random.lm2:1360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1360)

Источник: [pcg_variants.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [Адаптер LMX: random.lm2:1360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1360)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1503 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1503) · [Адаптер LMX: random.lm2:1360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1360)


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

**Форма вызова [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2244):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [Адаптер LMX: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237)

Источник: [pcg_variants.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1492) · [Адаптер LMX: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237) · [pcg_variants.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [Адаптер LMX: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1496 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1496) · [Адаптер LMX: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2237)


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

**Форма вызова [`pcg_oneseq_8_srandom_r`](../random.lm2#L1407):**

```lm2
random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

Источник: [pcg_variants.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-665) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393) · [pcg_variants.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:670 (pcg-c: pcg_oneseq_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-670) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)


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

**Форма вызова [`pcg_oneseq_8_step_r`](../random.lm2#L2259):**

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

**Реализация в заголовке:** [pcg_variants.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

Источник: [pcg_variants.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-404) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248) · [pcg_variants.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:409 (pcg-c: pcg_oneseq_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-409) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)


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

**Форма вызова [`pcg_output_rxs_m_128_64`](../random.lm2#L1834):**

```lm2
random\pcg_c\pcg_output_rxs_m_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

Источник: [pcg_variants.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:225 (pcg-c: pcg_output_rxs_m_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-225) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)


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

**Форма вызова [`pcg_output_rxs_m_16_8`](../random.lm2#L2603):**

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

**Реализация в заголовке:** [pcg_variants.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

Источник: [pcg_variants.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-206) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597) · [pcg_variants.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:208 (pcg-c: pcg_output_rxs_m_16_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-208) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)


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

**Форма вызова [`pcg_output_rxs_m_32_16`](../random.lm2#L2656):**

```lm2
random\pcg_c\pcg_output_rxs_m_32_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

Источник: [pcg_variants.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:213 (pcg-c: pcg_output_rxs_m_32_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-213) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)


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

**Форма вызова [`pcg_output_rxs_m_64_32`](../random.lm2#L2730):**

```lm2
random\pcg_c\pcg_output_rxs_m_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

Источник: [pcg_variants.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:218 (pcg-c: pcg_output_rxs_m_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-218) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)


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

**Форма вызова [`pcg_output_rxs_m_xs_128_128`](../random.lm2#L1808):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [Адаптер LMX: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

Источник: [pcg_variants.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [Адаптер LMX: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:196 (pcg-c: pcg_output_rxs_m_xs_128_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-196) · [Адаптер LMX: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)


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

**Форма вызова [`pcg_output_rxs_m_xs_16_16`](../random.lm2#L2580):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [Адаптер LMX: random.lm2:2575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2575)

Источник: [pcg_variants.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [Адаптер LMX: random.lm2:2575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2575)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:176 (pcg-c: pcg_output_rxs_m_xs_16_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-176) · [Адаптер LMX: random.lm2:2575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2575)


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

**Форма вызова [`pcg_output_rxs_m_xs_32_32`](../random.lm2#L2634):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [Адаптер LMX: random.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2629)

Источник: [pcg_variants.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [Адаптер LMX: random.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2629)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:182 (pcg-c: pcg_output_rxs_m_xs_32_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-182) · [Адаптер LMX: random.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2629)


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

**Форма вызова [`pcg_output_rxs_m_xs_64_64`](../random.lm2#L2702):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [Адаптер LMX: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

Источник: [pcg_variants.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [Адаптер LMX: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:188 (pcg-c: pcg_output_rxs_m_xs_64_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-188) · [Адаптер LMX: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)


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

**Форма вызова [`pcg_output_rxs_m_xs_8_8`](../random.lm2#L2757):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [Адаптер LMX: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751)

Источник: [pcg_variants.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-168) · [Адаптер LMX: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751) · [pcg_variants.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [Адаптер LMX: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:170 (pcg-c: pcg_output_rxs_m_xs_8_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-170) · [Адаптер LMX: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2751)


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

**Форма вызова [`pcg_output_xsh_rr_128_64`](../random.lm2#L1839):**

```lm2
random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

Источник: [pcg_variants.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:162 (pcg-c: pcg_output_xsh_rr_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-162) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)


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

**Форма вызова [`pcg_output_xsh_rr_16_8`](../random.lm2#L2609):**

```lm2
random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

Источник: [pcg_variants.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-144) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597) · [pcg_variants.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:146 (pcg-c: pcg_output_xsh_rr_16_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-146) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)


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

**Форма вызова [`pcg_output_xsh_rr_32_16`](../random.lm2#L2661):**

```lm2
random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

Источник: [pcg_variants.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:151 (pcg-c: pcg_output_xsh_rr_32_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-151) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)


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

**Форма вызова [`pcg_output_xsh_rr_64_32`](../random.lm2#L2735):**

```lm2
random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

Источник: [pcg_variants.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:156 (pcg-c: pcg_output_xsh_rr_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-156) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)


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

**Форма вызова [`pcg_output_xsh_rs_128_64`](../random.lm2#L1844):**

```lm2
random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

Источник: [pcg_variants.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:138 (pcg-c: pcg_output_xsh_rs_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-138) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)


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

**Форма вызова [`pcg_output_xsh_rs_16_8`](../random.lm2#L2615):**

```lm2
random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

Источник: [pcg_variants.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-119) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597) · [pcg_variants.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:121 (pcg-c: pcg_output_xsh_rs_16_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-121) · [Адаптер LMX: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2597)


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

**Форма вызова [`pcg_output_xsh_rs_32_16`](../random.lm2#L2666):**

```lm2
random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

Источник: [pcg_variants.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:126 (pcg-c: pcg_output_xsh_rs_32_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-126) · [Адаптер LMX: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2651)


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

**Форма вызова [`pcg_output_xsh_rs_64_32`](../random.lm2#L2740):**

```lm2
random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

Источник: [pcg_variants.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:131 (pcg-c: pcg_output_xsh_rs_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-131) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)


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

**Форма вызова [`pcg_output_xsl_rr_128_64`](../random.lm2#L1849):**

```lm2
random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

Источник: [pcg_variants.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:243 (pcg-c: pcg_output_xsl_rr_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-243) · [Адаптер LMX: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1829)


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

**Форма вызова [`pcg_output_xsl_rr_64_32`](../random.lm2#L2746):**

```lm2
random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

Источник: [pcg_variants.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-234) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725) · [pcg_variants.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:236 (pcg-c: pcg_output_xsl_rr_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-236) · [Адаптер LMX: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2725)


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

**Форма вызова [`pcg_output_xsl_rr_rr_128_128`](../random.lm2#L1813):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [Адаптер LMX: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

Источник: [pcg_variants.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [Адаптер LMX: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:264 (pcg-c: pcg_output_xsl_rr_rr_128_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-264) · [Адаптер LMX: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1803)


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

**Форма вызова [`pcg_output_xsl_rr_rr_64_64`](../random.lm2#L2708):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
```

**Реализация в заголовке:** [pcg_variants.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [Адаптер LMX: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

Источник: [pcg_variants.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-250) · [Адаптер LMX: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697) · [pcg_variants.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [Адаптер LMX: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:252 (pcg-c: pcg_output_xsl_rr_rr_64_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-252) · [Адаптер LMX: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2697)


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

**Форма вызова [`pcg_rotr_128`](../random.lm2#L807):**

```lm2
random\pcg_c\pcg_rotr_128(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [Адаптер LMX: random.lm2:800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-800)

Источник: [pcg_variants.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [Адаптер LMX: random.lm2:800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-800)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:109 (pcg-c: pcg_rotr_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-109) · [Адаптер LMX: random.lm2:800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-800)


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

**Форма вызова [`pcg_rotr_16`](../random.lm2#L1715):**

```lm2
random\pcg_c\pcg_rotr_16(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1708)

Источник: [pcg_variants.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1708)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:76 (pcg-c: pcg_rotr_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1708)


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

**Форма вызова [`pcg_rotr_32`](../random.lm2#L1727):**

```lm2
random\pcg_c\pcg_rotr_32(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [Адаптер LMX: random.lm2:1720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1720)

Источник: [pcg_variants.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [Адаптер LMX: random.lm2:1720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1720)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:86 (pcg-c: pcg_rotr_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-86) · [Адаптер LMX: random.lm2:1720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1720)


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

**Форма вызова [`pcg_rotr_64`](../random.lm2#L1739):**

```lm2
random\pcg_c\pcg_rotr_64(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [Адаптер LMX: random.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1732)

Источник: [pcg_variants.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [Адаптер LMX: random.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1732)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:96 (pcg-c: pcg_rotr_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-96) · [Адаптер LMX: random.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1732)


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

**Форма вызова [`pcg_rotr_8`](../random.lm2#L1752):**

```lm2
random\pcg_c\pcg_rotr_8(input_value input_rot)
```

**Реализация в заголовке:** [pcg_variants.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744)

Источник: [pcg_variants.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-58) · [Адаптер LMX: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744) · [pcg_variants.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:62 (pcg-c: pcg_rotr_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1744)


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

**Форма вызова [`pcg_setseq_128_advance_r`](../random.lm2#L1441):**

```lm2
random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [Адаптер LMX: random.lm2:1435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1435)

Источник: [pcg_variants.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [Адаптер LMX: random.lm2:1435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1435)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:657 (pcg-c: pcg_setseq_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-657) · [Адаптер LMX: random.lm2:1435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1435)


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

**Форма вызова [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L1465):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

Источник: [pcg_variants.h:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1994 (pcg-c: pcg_setseq_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1994) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)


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

**Форма вызова [`pcg_setseq_128_rxs_m_64_random_r`](../random.lm2#L2288):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

Источник: [pcg_variants.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1985 (pcg-c: pcg_setseq_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1985) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)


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

**Форма вызова [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L1425):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [Адаптер LMX: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

Источник: [pcg_variants.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [Адаптер LMX: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1762 (pcg-c: pcg_setseq_128_rxs_m_xs_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1762) · [Адаптер LMX: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)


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

**Форма вызова [`pcg_setseq_128_rxs_m_xs_128_random_r`](../random.lm2#L2274):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [Адаптер LMX: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

Источник: [pcg_variants.h:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [Адаптер LMX: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1753 (pcg-c: pcg_setseq_128_rxs_m_xs_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1753) · [Адаптер LMX: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)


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

**Форма вызова [`pcg_setseq_128_srandom_r`](../random.lm2#L1453):**

```lm2
random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [Адаптер LMX: random.lm2:1446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1446)

Источник: [pcg_variants.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [Адаптер LMX: random.lm2:1446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1446)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:830 (pcg-c: pcg_setseq_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-830) · [Адаптер LMX: random.lm2:1446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1446)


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

**Форма вызова [`pcg_setseq_128_step_r`](../random.lm2#L2311):**

```lm2
random\pcg_c\pcg_setseq_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [Адаптер LMX: random.lm2:2307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2307)

Источник: [pcg_variants.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [Адаптер LMX: random.lm2:2307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2307)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:650 (pcg-c: pcg_setseq_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-650) · [Адаптер LMX: random.lm2:2307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2307)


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

**Форма вызова [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L1471):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

Источник: [pcg_variants.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1405 (pcg-c: pcg_setseq_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1405) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)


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

**Форма вызова [`pcg_setseq_128_xsh_rr_64_random_r`](../random.lm2#L2293):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

Источник: [pcg_variants.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1396 (pcg-c: pcg_setseq_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1396) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)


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

**Форма вызова [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L1477):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

Источник: [pcg_variants.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1094 (pcg-c: pcg_setseq_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1094) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)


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

**Форма вызова [`pcg_setseq_128_xsh_rs_64_random_r`](../random.lm2#L2298):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

Источник: [pcg_variants.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1085 (pcg-c: pcg_setseq_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1085) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)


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

**Форма вызова [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L1483):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

Источник: [pcg_variants.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2194 (pcg-c: pcg_setseq_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2194) · [Адаптер LMX: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1458)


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

**Форма вызова [`pcg_setseq_128_xsl_rr_64_random_r`](../random.lm2#L2303):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

Источник: [pcg_variants.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2185 (pcg-c: pcg_setseq_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2185) · [Адаптер LMX: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2283)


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

**Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L1431):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [Адаптер LMX: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

Источник: [pcg_variants.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [Адаптер LMX: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2360 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2360) · [Адаптер LMX: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1418)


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

**Форма вызова [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L2279):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [Адаптер LMX: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

Источник: [pcg_variants.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [Адаптер LMX: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2351 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2351) · [Адаптер LMX: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2269)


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

**Форма вызова [`pcg_setseq_16_advance_r`](../random.lm2#L1505):**

```lm2
random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [Адаптер LMX: random.lm2:1499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1499)

Источник: [pcg_variants.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [Адаптер LMX: random.lm2:1499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1499)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:497 (pcg-c: pcg_setseq_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-497) · [Адаптер LMX: random.lm2:1499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1499)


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

**Форма вызова [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1529):**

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

**Реализация в заголовке:** [pcg_variants.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

Источник: [pcg_variants.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1934 (pcg-c: pcg_setseq_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1934) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)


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

**Форма вызова [`pcg_setseq_16_rxs_m_8_random_r`](../random.lm2#L2330):**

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

**Реализация в заголовке:** [pcg_variants.h:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

Источник: [pcg_variants.h:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1926 (pcg-c: pcg_setseq_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1926) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)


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

**Форма вызова [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L1495):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [Адаптер LMX: random.lm2:1488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1488)

Источник: [pcg_variants.h:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [Адаптер LMX: random.lm2:1488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1488)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1700 (pcg-c: pcg_setseq_16_rxs_m_xs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1700) · [Адаптер LMX: random.lm2:1488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1488)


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

**Форма вызова [`pcg_setseq_16_rxs_m_xs_16_random_r`](../random.lm2#L2321):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [Адаптер LMX: random.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2316)

Источник: [pcg_variants.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [Адаптер LMX: random.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1692 (pcg-c: pcg_setseq_16_rxs_m_xs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1692) · [Адаптер LMX: random.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2316)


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

**Форма вызова [`pcg_setseq_16_srandom_r`](../random.lm2#L1517):**

```lm2
random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [Адаптер LMX: random.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1510)

Источник: [pcg_variants.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [Адаптер LMX: random.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1510)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:724 (pcg-c: pcg_setseq_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-724) · [Адаптер LMX: random.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1510)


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

**Форма вызова [`pcg_setseq_16_step_r`](../random.lm2#L2348):**

```lm2
random\pcg_c\pcg_setseq_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [Адаптер LMX: random.lm2:2344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2344)

Источник: [pcg_variants.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [Адаптер LMX: random.lm2:2344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2344)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:492 (pcg-c: pcg_setseq_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-492) · [Адаптер LMX: random.lm2:2344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2344)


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

**Форма вызова [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1535):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

Источник: [pcg_variants.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1343 (pcg-c: pcg_setseq_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1343) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)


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

**Форма вызова [`pcg_setseq_16_xsh_rr_8_random_r`](../random.lm2#L2335):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

Источник: [pcg_variants.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1335 (pcg-c: pcg_setseq_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1335) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)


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

**Форма вызова [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1541):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

Источник: [pcg_variants.h:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1032 (pcg-c: pcg_setseq_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1032) · [Адаптер LMX: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1522)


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

**Форма вызова [`pcg_setseq_16_xsh_rs_8_random_r`](../random.lm2#L2340):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

Источник: [pcg_variants.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1024 (pcg-c: pcg_setseq_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1024) · [Адаптер LMX: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2325)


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

**Форма вызова [`pcg_setseq_32_advance_r`](../random.lm2#L1587):**

```lm2
random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [Адаптер LMX: random.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1581)

Источник: [pcg_variants.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [Адаптер LMX: random.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1581)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:545 (pcg-c: pcg_setseq_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-545) · [Адаптер LMX: random.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1581)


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

**Форма вызова [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1553):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

Источник: [pcg_variants.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1953 (pcg-c: pcg_setseq_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1953) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)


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

**Форма вызова [`pcg_setseq_32_rxs_m_16_random_r`](../random.lm2#L2358):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

Источник: [pcg_variants.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1945 (pcg-c: pcg_setseq_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1945) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)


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

**Форма вызова [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1577):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [Адаптер LMX: random.lm2:1570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1570)

Источник: [pcg_variants.h:1720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [Адаптер LMX: random.lm2:1570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1570)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1720 (pcg-c: pcg_setseq_32_rxs_m_xs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1720) · [Адаптер LMX: random.lm2:1570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1570)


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

**Форма вызова [`pcg_setseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2377):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [Адаптер LMX: random.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2372)

Источник: [pcg_variants.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [Адаптер LMX: random.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2372)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1712 (pcg-c: pcg_setseq_32_rxs_m_xs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1712) · [Адаптер LMX: random.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2372)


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

**Форма вызова [`pcg_setseq_32_srandom_r`](../random.lm2#L1599):**

```lm2
random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [Адаптер LMX: random.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1592)

Источник: [pcg_variants.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [Адаптер LMX: random.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1592)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:757 (pcg-c: pcg_setseq_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-757) · [Адаптер LMX: random.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1592)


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

**Форма вызова [`pcg_setseq_32_step_r`](../random.lm2#L2385):**

```lm2
random\pcg_c\pcg_setseq_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [Адаптер LMX: random.lm2:2381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2381)

Источник: [pcg_variants.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [Адаптер LMX: random.lm2:2381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2381)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:540 (pcg-c: pcg_setseq_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-540) · [Адаптер LMX: random.lm2:2381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2381)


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

**Форма вызова [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1559):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

Источник: [pcg_variants.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1363 (pcg-c: pcg_setseq_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1363) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)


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

**Форма вызова [`pcg_setseq_32_xsh_rr_16_random_r`](../random.lm2#L2363):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

Источник: [pcg_variants.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1355 (pcg-c: pcg_setseq_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1355) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)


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

**Форма вызова [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1565):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

Источник: [pcg_variants.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1052 (pcg-c: pcg_setseq_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1052) · [Адаптер LMX: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1546)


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

**Форма вызова [`pcg_setseq_32_xsh_rs_16_random_r`](../random.lm2#L2368):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

Источник: [pcg_variants.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1044 (pcg-c: pcg_setseq_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1044) · [Адаптер LMX: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2353)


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

**Форма вызова [`pcg_setseq_64_advance_r`](../random.lm2#L1657):**

```lm2
random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [Адаптер LMX: random.lm2:1651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1651)

Источник: [pcg_variants.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [Адаптер LMX: random.lm2:1651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1651)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:593 (pcg-c: pcg_setseq_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-593) · [Адаптер LMX: random.lm2:1651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1651)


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

**Форма вызова [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1611):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

Источник: [pcg_variants.h:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1972 (pcg-c: pcg_setseq_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1972) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)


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

**Форма вызова [`pcg_setseq_64_rxs_m_32_random_r`](../random.lm2#L2395):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

Источник: [pcg_variants.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1964 (pcg-c: pcg_setseq_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1964) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)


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

**Форма вызова [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1641):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [Адаптер LMX: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

Источник: [pcg_variants.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [Адаптер LMX: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1740 (pcg-c: pcg_setseq_64_rxs_m_xs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1740) · [Адаптер LMX: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)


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

**Форма вызова [`pcg_setseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2419):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [Адаптер LMX: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

Источник: [pcg_variants.h:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [Адаптер LMX: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1732 (pcg-c: pcg_setseq_64_rxs_m_xs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1732) · [Адаптер LMX: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)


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

**Форма вызова [`pcg_setseq_64_srandom_r`](../random.lm2#L1669):**

```lm2
random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [Адаптер LMX: random.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1662)

Источник: [pcg_variants.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [Адаптер LMX: random.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1662)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:790 (pcg-c: pcg_setseq_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-790) · [Адаптер LMX: random.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1662)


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

**Форма вызова [`pcg_setseq_64_step_r`](../random.lm2#L2432):**

```lm2
random\pcg_c\pcg_setseq_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [Адаптер LMX: random.lm2:2428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2428)

Источник: [pcg_variants.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [Адаптер LMX: random.lm2:2428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2428)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:588 (pcg-c: pcg_setseq_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-588) · [Адаптер LMX: random.lm2:2428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2428)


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

**Форма вызова [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1617):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

Источник: [pcg_variants.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1383 (pcg-c: pcg_setseq_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1383) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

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

**Форма вызова [`pcg_setseq_64_xsh_rr_32_random_r`](../random.lm2#L2400):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

Источник: [pcg_variants.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1375 (pcg-c: pcg_setseq_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1375) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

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

**Форма вызова [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1623):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

Источник: [pcg_variants.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1072 (pcg-c: pcg_setseq_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1072) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)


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

**Форма вызова [`pcg_setseq_64_xsh_rs_32_random_r`](../random.lm2#L2405):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

Источник: [pcg_variants.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1064 (pcg-c: pcg_setseq_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1064) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)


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

**Форма вызова [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1629):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

Источник: [pcg_variants.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2172 (pcg-c: pcg_setseq_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2172) · [Адаптер LMX: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1604)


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

**Форма вызова [`pcg_setseq_64_xsl_rr_32_random_r`](../random.lm2#L2410):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

Источник: [pcg_variants.h:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2164 (pcg-c: pcg_setseq_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2164) · [Адаптер LMX: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2390)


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

**Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1647):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [Адаптер LMX: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

Источник: [pcg_variants.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [Адаптер LMX: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2338 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2338) · [Адаптер LMX: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1634)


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

**Форма вызова [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2424):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [Адаптер LMX: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

Источник: [pcg_variants.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [Адаптер LMX: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2330 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2330) · [Адаптер LMX: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2414)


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

**Форма вызова [`pcg_setseq_8_advance_r`](../random.lm2#L1691):**

```lm2
random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [Адаптер LMX: random.lm2:1685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1685)

Источник: [pcg_variants.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [Адаптер LMX: random.lm2:1685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1685)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:449 (pcg-c: pcg_setseq_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-449) · [Адаптер LMX: random.lm2:1685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1685)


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

**Форма вызова [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1681):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [Адаптер LMX: random.lm2:1674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1674)

Источник: [pcg_variants.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [Адаптер LMX: random.lm2:1674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1674)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1680 (pcg-c: pcg_setseq_8_rxs_m_xs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1680) · [Адаптер LMX: random.lm2:1674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1674)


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

**Форма вызова [`pcg_setseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2442):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [Адаптер LMX: random.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2437)

Источник: [pcg_variants.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [Адаптер LMX: random.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2437)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1672 (pcg-c: pcg_setseq_8_rxs_m_xs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1672) · [Адаптер LMX: random.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2437)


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

**Форма вызова [`pcg_setseq_8_srandom_r`](../random.lm2#L1703):**

```lm2
random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
```

**Реализация в заголовке:** [pcg_variants.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [Адаптер LMX: random.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1696)

Источник: [pcg_variants.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [Адаптер LMX: random.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1696)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:691 (pcg-c: pcg_setseq_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-691) · [Адаптер LMX: random.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1696)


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

**Форма вызова [`pcg_setseq_8_step_r`](../random.lm2#L2450):**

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

**Реализация в заголовке:** [pcg_variants.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [Адаптер LMX: random.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2446)

Источник: [pcg_variants.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [Адаптер LMX: random.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2446)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:444 (pcg-c: pcg_setseq_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-444) · [Адаптер LMX: random.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2446)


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

**Форма вызова [`pcg_unique_128_advance_r`](../random.lm2#L859):**

```lm2
random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

Источник: [pcg_variants.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:641 (pcg-c: pcg_unique_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-641) · [Адаптер LMX: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-841)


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

**Форма вызова [`pcg_unique_128_rxs_m_64_boundedrand_r`](../random.lm2#L941):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1914 (pcg-c: pcg_unique_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1914) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_unique_128_rxs_m_64_random_r`](../random.lm2#L1923):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1906 (pcg-c: pcg_unique_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1906) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L831):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

Источник: [pcg_variants.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1660 (pcg-c: pcg_unique_128_rxs_m_xs_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1660) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)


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

**Форма вызова [`pcg_unique_128_rxs_m_xs_128_random_r`](../random.lm2#L1869):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

Источник: [pcg_variants.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1651 (pcg-c: pcg_unique_128_rxs_m_xs_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1651) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)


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

**Форма вызова [`pcg_unique_128_srandom_r`](../random.lm2#L881):**

```lm2
random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

Источник: [pcg_variants.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:819 (pcg-c: pcg_unique_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-819) · [Адаптер LMX: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-863)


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

**Форма вызова [`pcg_unique_128_step_r`](../random.lm2#L1956):**

```lm2
random\pcg_c\pcg_unique_128_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

Источник: [pcg_variants.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:633 (pcg-c: pcg_unique_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-633) · [Адаптер LMX: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1942)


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

**Форма вызова [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../random.lm2#L947):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1323 (pcg-c: pcg_unique_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1323) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_unique_128_xsh_rr_64_random_r`](../random.lm2#L1928):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1314 (pcg-c: pcg_unique_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1314) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../random.lm2#L953):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1012 (pcg-c: pcg_unique_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1012) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_unique_128_xsh_rs_64_random_r`](../random.lm2#L1933):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1003 (pcg-c: pcg_unique_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1003) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../random.lm2#L959):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

Источник: [pcg_variants.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2151 (pcg-c: pcg_unique_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2151) · [Адаптер LMX: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-886)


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

**Форма вызова [`pcg_unique_128_xsl_rr_64_random_r`](../random.lm2#L1938):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

Источник: [pcg_variants.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2142 (pcg-c: pcg_unique_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1878)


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

**Форма вызова [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L837):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

Источник: [pcg_variants.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2317 (pcg-c: pcg_unique_128_xsl_rr_rr_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2317) · [Адаптер LMX: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-812)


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

**Форма вызова [`pcg_unique_128_xsl_rr_rr_128_random_r`](../random.lm2#L1874):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

Источник: [pcg_variants.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2308 (pcg-c: pcg_unique_128_xsl_rr_rr_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2308) · [Адаптер LMX: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1854)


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

**Форма вызова [`pcg_unique_16_advance_r`](../random.lm2#L999):**

```lm2
random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

Источник: [pcg_variants.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:485 (pcg-c: pcg_unique_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-485) · [Адаптер LMX: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-981)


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

**Форма вызова [`pcg_unique_16_rxs_m_8_boundedrand_r`](../random.lm2#L1069):**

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

**Реализация в заголовке:** [pcg_variants.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1858 (pcg-c: pcg_unique_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1858) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_unique_16_rxs_m_8_random_r`](../random.lm2#L2013):**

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

**Реализация в заголовке:** [pcg_variants.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1851 (pcg-c: pcg_unique_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1851) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L977):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [Адаптер LMX: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

Источник: [pcg_variants.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [Адаптер LMX: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1601 (pcg-c: pcg_unique_16_rxs_m_xs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1601) · [Адаптер LMX: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-964)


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

**Форма вызова [`pcg_unique_16_rxs_m_xs_16_random_r`](../random.lm2#L1971):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [Адаптер LMX: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

Источник: [pcg_variants.h:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [Адаптер LMX: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1593 (pcg-c: pcg_unique_16_rxs_m_xs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1593) · [Адаптер LMX: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1961)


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

**Форма вызова [`pcg_unique_16_srandom_r`](../random.lm2#L1021):**

```lm2
random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

Источник: [pcg_variants.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:715 (pcg-c: pcg_unique_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-715) · [Адаптер LMX: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1003)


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

**Форма вызова [`pcg_unique_16_step_r`](../random.lm2#L2041):**

```lm2
random\pcg_c\pcg_unique_16_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

Источник: [pcg_variants.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:479 (pcg-c: pcg_unique_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-479) · [Адаптер LMX: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2027)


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

**Форма вызова [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1075):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1266 (pcg-c: pcg_unique_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1266) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_unique_16_xsh_rr_8_random_r`](../random.lm2#L2018):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1259 (pcg-c: pcg_unique_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1259) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1081):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

Источник: [pcg_variants.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:955 (pcg-c: pcg_unique_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-955) · [Адаптер LMX: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1026)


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

**Форма вызова [`pcg_unique_16_xsh_rs_8_random_r`](../random.lm2#L2023):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

Источник: [pcg_variants.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:948 (pcg-c: pcg_unique_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-948) · [Адаптер LMX: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1975)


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

**Форма вызова [`pcg_unique_32_advance_r`](../random.lm2#L1181):**

```lm2
random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

Источник: [pcg_variants.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:533 (pcg-c: pcg_unique_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-533) · [Адаптер LMX: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1163)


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

**Форма вызова [`pcg_unique_32_rxs_m_16_boundedrand_r`](../random.lm2#L1129):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1876 (pcg-c: pcg_unique_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1876) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_unique_32_rxs_m_16_random_r`](../random.lm2#L2081):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1869 (pcg-c: pcg_unique_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1869) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1159):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [Адаптер LMX: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

Источник: [pcg_variants.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [Адаптер LMX: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1620 (pcg-c: pcg_unique_32_rxs_m_xs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1620) · [Адаптер LMX: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1146)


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

**Форма вызова [`pcg_unique_32_rxs_m_xs_32_random_r`](../random.lm2#L2105):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [Адаптер LMX: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

Источник: [pcg_variants.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [Адаптер LMX: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1612 (pcg-c: pcg_unique_32_rxs_m_xs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1612) · [Адаптер LMX: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2095)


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

**Форма вызова [`pcg_unique_32_srandom_r`](../random.lm2#L1203):**

```lm2
random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

Источник: [pcg_variants.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:748 (pcg-c: pcg_unique_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-748) · [Адаптер LMX: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1185)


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

**Форма вызова [`pcg_unique_32_step_r`](../random.lm2#L2123):**

```lm2
random\pcg_c\pcg_unique_32_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

Источник: [pcg_variants.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:527 (pcg-c: pcg_unique_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-527) · [Адаптер LMX: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2109)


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

**Форма вызова [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1135):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1284 (pcg-c: pcg_unique_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1284) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_unique_32_xsh_rr_16_random_r`](../random.lm2#L2086):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1277 (pcg-c: pcg_unique_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1277) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1141):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

Источник: [pcg_variants.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:973 (pcg-c: pcg_unique_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-973) · [Адаптер LMX: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1086)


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

**Форма вызова [`pcg_unique_32_xsh_rs_16_random_r`](../random.lm2#L2091):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

Источник: [pcg_variants.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:966 (pcg-c: pcg_unique_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-966) · [Адаптер LMX: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2046)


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

**Форма вызова [`pcg_unique_64_advance_r`](../random.lm2#L1333):**

```lm2
random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

Источник: [pcg_variants.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:581 (pcg-c: pcg_unique_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-581) · [Адаптер LMX: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1315)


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

**Форма вызова [`pcg_unique_64_rxs_m_32_boundedrand_r`](../random.lm2#L1263):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1894 (pcg-c: pcg_unique_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1894) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_unique_64_rxs_m_32_random_r`](../random.lm2#L2174):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:1887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1887 (pcg-c: pcg_unique_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1887) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1305):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

Источник: [pcg_variants.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1639 (pcg-c: pcg_unique_64_rxs_m_xs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1639) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)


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

**Форма вызова [`pcg_unique_64_rxs_m_xs_64_random_r`](../random.lm2#L2209):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

Источник: [pcg_variants.h:1631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1631 (pcg-c: pcg_unique_64_rxs_m_xs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1631) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)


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

**Форма вызова [`pcg_unique_64_srandom_r`](../random.lm2#L1355):**

```lm2
random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

Источник: [pcg_variants.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:781 (pcg-c: pcg_unique_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-781) · [Адаптер LMX: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1337)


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

**Форма вызова [`pcg_unique_64_step_r`](../random.lm2#L2232):**

```lm2
random\pcg_c\pcg_unique_64_step_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

Источник: [pcg_variants.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:575 (pcg-c: pcg_unique_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-575) · [Адаптер LMX: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2218)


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

**Форма вызова [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1269):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1302 (pcg-c: pcg_unique_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1302) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_unique_64_xsh_rr_32_random_r`](../random.lm2#L2179):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:1295 (pcg-c: pcg_unique_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-1295) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1275):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:991 (pcg-c: pcg_unique_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-991) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_unique_64_xsh_rs_32_random_r`](../random.lm2#L2184):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:984 (pcg-c: pcg_unique_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-984) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1281):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

Источник: [pcg_variants.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2130 (pcg-c: pcg_unique_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2130) · [Адаптер LMX: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1208)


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

**Форма вызова [`pcg_unique_64_xsl_rr_32_random_r`](../random.lm2#L2189):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

Источник: [pcg_variants.h:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2123 (pcg-c: pcg_unique_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2123) · [Адаптер LMX: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2128)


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

**Форма вызова [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1311):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Реализация в заголовке:** [pcg_variants.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

Источник: [pcg_variants.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2296 (pcg-c: pcg_unique_64_xsl_rr_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2296) · [Адаптер LMX: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1286)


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

**Форма вызова [`pcg_unique_64_xsl_rr_rr_64_random_r`](../random.lm2#L2214):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
```

**Реализация в заголовке:** [pcg_variants.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

Источник: [pcg_variants.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:2288 (pcg-c: pcg_unique_64_xsl_rr_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-2288) · [Адаптер LMX: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2193)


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

**Форма вызова [`pcg_unique_8_advance_r`](../random.lm2#L1389):**

```lm2
random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
```

**Реализация в заголовке:** [pcg_variants.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

Источник: [pcg_variants.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:438 (pcg-c: pcg_unique_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-438) · [Адаптер LMX: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1371)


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

**Форма вызова [`pcg_unique_8_srandom_r`](../random.lm2#L1413):**

```lm2
random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
```

**Реализация в заголовке:** [pcg_variants.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

Источник: [pcg_variants.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:683 (pcg-c: pcg_unique_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-683) · [Адаптер LMX: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-1393)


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

**Форма вызова [`pcg_unique_8_step_r`](../random.lm2#L2264):**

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

**Реализация в заголовке:** [pcg_variants.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

Источник: [pcg_variants.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Permuted congruential generator (англ.)](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Википедия: Генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Исходник C: pcg_variants.h:432 (pcg-c: pcg_unique_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=ru#line-432) · [Адаптер LMX: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-2248)
